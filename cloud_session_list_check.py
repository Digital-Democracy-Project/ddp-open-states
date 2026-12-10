#!/usr/bin/env python3
"""
Cloud session-list pre-flight check -- OPEN-1475.

A READ-ONLY look, ahead of the weekly scrape, at the one guard that fails a state's whole weekly run in 3 seconds: openstates-core's
`check_session_list()` refuses a run when the state's site lists a session that neither `legislative_sessions` nor
`ignored_scraped_sessions` of our scraper knows (Mississippi, 2026-12-06, OPEN-1331). This runs that same function, for each
requested state, and writes the answer per state to S3. ddp-sync launches it on Fargate (the scrapes run there too), reads the
result and sends the alert. It does not scrape, import, take a lock or touch the memory store's state, and needs no database login.

Usage:
    python3 cloud_session_list_check.py <run-id> <state>[,<state>...]      (a source id as os-update takes it: "fl", "usa", ...)

Environment:
    MEMORY_BUCKET, MEMORY_PREFIX   the S3 memory store (as the other runners); only the result object is written
    WORKING_TIER_PREFIX            prefix for the result (default "working-tier")
    SESSION_LIST_TIMEOUT_S         seconds one state may take (default 60)

Result object: `<WORKING_TIER_PREFIX>/session-list-check/<run-id>/session-list-check.json`, written after every state was tried:
{"run_id", "states": {"<state>": {"status": "clean"|"mismatch"|"unreadable", "message"?}}}. `mismatch` is what core refuses (an
unlisted session, an empty list, no active session): `message` is core's own text, which names the scraper and the sessions.
`unreadable` is anything else going wrong (the site or the module): `message` is the exception type only. Exit 0 every state ok,
1 some state is not ok (the result is still there), 2 nothing could be tried (usage, no bucket, S3: no result is written).
"""

import json
import os
import re
import signal
import sys
import tempfile
import time

import boto3

from cloud_collector import S3Memory

RESULT_NAME = "session-list-check.json"
RESULT_SOURCE = "session-list-check"
STATE_RE = re.compile(r"^[a-z]{2,3}$")
DEFAULT_TIMEOUT_S = 60  # states run one after another: 60 s each keeps ~60 states inside ddp-sync's 3,600 s hard stop


def emit_completion_record(*, status, run_id, states=None, duration_s=None):
    record = {"source": RESULT_SOURCE, "run_id": run_id, "status": status, "phase": "session_list_check"}
    if states is not None:
        record["states"] = states
    if duration_s is not None:
        record["duration_s"] = duration_s
    print(json.dumps(record))


class _Timeout(Exception):
    pass


def _on_alarm(signum, frame):
    raise _Timeout()


def check_state(state, timeout_s, load=None, check=None):
    """One state's entry. `load` and `check` default to core's `get_jurisdiction` and `check_session_list`: the guard itself,
    called as `os-update` calls it, so its rules are never copied here."""
    if load is None or check is None:
        from openstates.cli.update import check_session_list, get_jurisdiction
        load, check = load or get_jurisdiction, check or check_session_list
    from openstates.cli.update import CommandError

    signal.signal(signal.SIGALRM, _on_alarm)
    signal.alarm(timeout_s)
    try:
        juris, _module = load(state)
        check(juris)
    except CommandError as e:
        return {"status": "mismatch", "message": str(e)}
    except _Timeout:
        return {"status": "unreadable", "message": f"no answer in {timeout_s} s"}
    except Exception as e:  # noqa: BLE001 -- the state's site or module failed: that state is unreadable, the rest still run
        return {"status": "unreadable", "message": type(e).__name__}
    finally:
        signal.alarm(0)
    return {"status": "clean"}


def main(argv, s3_client=None, load=None, check=None):
    if len(argv) != 2:
        print("usage: cloud_session_list_check.py <run-id> <state>[,<state>...]", file=sys.stderr)
        return 2
    run_id = argv[0]
    states = [s.strip().lower() for s in argv[1].split(",") if s.strip()]
    started = time.time()

    def fail(message):
        print(f"ERROR: {message}", file=sys.stderr)
        emit_completion_record(status="failed", run_id=run_id)
        return 2

    if not states or not all(STATE_RE.match(s) for s in states):
        return fail("states must be a comma list of state codes")
    bucket = os.environ.get("MEMORY_BUCKET")
    if not bucket:
        return fail("MEMORY_BUCKET is required")
    try:
        memory = S3Memory(s3_client or boto3.client("s3"), bucket, os.environ.get("MEMORY_PREFIX", ""))
        timeout_s = int(os.environ.get("SESSION_LIST_TIMEOUT_S", DEFAULT_TIMEOUT_S))
    except ValueError as e:
        return fail(str(e))

    results = {}
    for state in states:
        print(f"==== check_session_list {state} ====", file=sys.stderr)
        results[state] = check_state(state, timeout_s, load, check)
        print(f"{state}: {results[state]['status']} {results[state].get('message', '')}", file=sys.stderr)

    key = f"{os.environ.get('WORKING_TIER_PREFIX', 'working-tier')}/{RESULT_SOURCE}/{run_id}/{RESULT_NAME}"
    with tempfile.TemporaryDirectory(prefix="cloud-session-list-check-") as staging:
        path = os.path.join(staging, RESULT_NAME)
        with open(path, "w") as f:
            json.dump({"run_id": run_id, "states": results}, f)
        try:
            memory.store(path, key)
        except Exception as e:  # noqa: BLE001
            return fail(f"could not write {key}: {type(e).__name__}")

    bad = sorted(s for s, r in results.items() if r["status"] != "clean")
    emit_completion_record(status="failed" if bad else "ok", run_id=run_id,
                           states={s: r["status"] for s, r in results.items()}, duration_s=int(time.time() - started))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
