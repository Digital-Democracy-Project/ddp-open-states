#!/usr/bin/env python3
"""
Cloud archive runner -- OPEN-192 (Phase 3 of the scraper-execution migration).

A from-scratch runner for `os-text-extract archive`, built to run inside the same disposable
container `cloud_collector.py` (OPEN-201) already runs in, reading bill rows from RDS with
ordinary credentials rather than from this Mac's own Postgres. It does only what archiving
needs: acquire exclusion, hydrate Michigan's WAF cookie if the state being archived is Michigan,
invoke `os-text-extract archive` with `ARCHIVE_S3_MODE=direct` so uploads go straight to S3
instead of through the sudo-gated Mac wrapper, parse its own summary line for counts, and emit
a completion record. **Corrected 2026-08-31 (OPEN-238):** there is no separate working-tier
bucket to configure any more -- `_upload_and_verify_direct()` writes one object to
`ddp-bill-archive` itself, the same bucket the Deep Archive vault already lives in. This file has
no bucket decision left to make or pass through. **Corrected 2026-09-09:** that one write is now
at `GLACIER_IR`, not `STANDARD_IA` -- the historical Deep Archive backlog was bulk-migrated to
`GLACIER_IR` (cheaper storage for a mostly-cold archive), and new documents now land at the same
tier from the start instead of needing a future re-tier of their own.

Deliberately reuses rather than reimplements what cloud_collector.py (OPEN-201) already built
and proved, per this repo's own stated rule for this rebuild (PLAN-scraper-execution-
migration.md rule 1: a judgement call lives in one place, sourced, not copied twice where it
can drift): `S3Memory` and `SourceLock` (S3-conditional-write cross-machine exclusion),
Michigan's WAF-cookie freshness check, `touch_do_not_retry`/`EXIT_DO_NOT_RETRY`. All imported
directly from `cloud_collector`, not duplicated.

What is genuinely NEW here, not reused, because collection and archiving are different shapes
of work:
  * `SourceLock` is acquired with `suffix="_archive_lock"` -- a third lock, alongside the
    existing `_lock` (collection, OPEN-187) and `_import_lock` (load, OPEN-203). It excludes
    only same-type overlap: two cloud archive runs of the same jurisdiction can never race each
    other. It deliberately does NOT exclude a concurrent *collection* run of the same
    jurisdiction -- `test_main_archive_lock_and_collection_lock_are_independent_keys` (this
    file's own test module) proves the opposite of exclusion: that archiving and collecting the
    same state run independently, on independent keys, same as collection and the loader
    already do via `_lock` vs `_import_lock`. That's an intentional carry-over of this
    project's existing per-operation-type locking model, not a new safety property introduced
    here -- and this file changes nothing about either operation's own source-site pacing
    (each still respects its own rate limits independently).
    **Corrected 2026-08-31 (Ramon): there is no on-prem production archiver for this lock to
    matter to.** An earlier version of this note reserved `_archive_lock` as the key an on-prem
    archiver would eventually need to acquire for cross-machine exclusion. That framing assumed
    the Mac would keep running archiving as a production fallback; it doesn't -- production
    archiving is cloud-only, full stop (see `PLAN-scraper-execution-migration.md`'s fleet-wide
    policy note). The Mac still runs `archive_bill_versions()` occasionally for development
    (testing a new jurisdiction, debugging extraction against DDP-HOT), never as a scheduled or
    production process, so there's no standing on-prem run this lock needs to coordinate with.
  * No baseline/watermark hydration at all. `os-text-extract archive` has no `start=` cutoff
    argument (unlike `os-update --scrape`) -- `archive_bill_versions()` is naturally idempotent
    per document via its own natural-key skip-check (version_note, version_date, source_url),
    so there is no external watermark for this runner to read or write.
  * No completion-record shape borrowed from `cloud_collector.emit_completion_record()` --
    that function's own docstring is explicit about being scrape-shaped ("mode" full/
    incremental, "found" meaning objects scraped). Archiving has neither concept, and
    contorting one operation's record shape onto a structurally different one would be a worse
    fit than writing five honest fields of its own.

Deploy ordering: this file sets ARCHIVE_S3_MODE=direct in the subprocess environment it hands
to `os-text-extract archive`, but does not itself carry the code that understands that mode --
that's openstates-core PR #34 (ARCHIVE_S3_MODE dispatch in `_upload_and_verify`) plus its OPEN-238
follow-up (the single-write `STANDARD_IA` collapse this file's own env-building assumes). The
openstates-core change must be deployed to whatever image/checkout this file's OS_TEXT_EXTRACT
points at BEFORE this file is deployed or enabled. Running this file against a pre-#34
openstates-core would set an env var that old code doesn't read at all, so archiving would
fall through to the sudo-gated Mac wrapper -- absent in a cloud container -- and fail loudly at
the first document (not silently: `_upload_and_verify_via_wrapper`'s `subprocess.run` on a
nonexistent binary raises `OSError`, which is not swallowed anywhere in that path).

Rollback follows the same ordering in reverse: if this file's own image needs to roll back to a
pre-OPEN-238 version (one that still builds `WORKING_TIER_S3_BUCKET` into the subprocess
environment), the openstates-core image it points at must be rolled back to the matching
pre-OPEN-238 revision at the same time -- a post-OPEN-238 core silently ignores that env var
(nothing reads it any more), which is harmless on its own, but pairing a rolled-back runner with
a not-rolled-back core would mean the runner passes through a bucket name that no longer does
anything, silently losing exactly the signal a real rollback needs to be trustworthy.

Usage:
    python3 cloud_archiver.py <state> [session=<session>] [n=<count>]
    python3 cloud_archiver.py fl session=2026E
    python3 cloud_archiver.py mi

Environment:
    MEMORY_BUCKET          S3 bucket for the memory store (required) -- same store
                           cloud_collector.py uses, reused here only for Michigan's cookie
    MEMORY_PREFIX          Object-key namespace (required, no default -- OPEN-159/172)
    OS_TEXT_EXTRACT        The os-text-extract binary to invoke (default "os-text-extract",
                           overridable for tests, matching cloud_collector.py's OS_UPDATE
                           convention)
    RUN_ID                 Supplied by the caller, or generated here
    DO_NOT_RETRY_FLAG      Path to touch when this run should not be retried

DATABASE_URL / DATABASE_URL_OVERRIDE are read by `os-text-extract` itself (Django), not by this
file -- whatever the container's own environment already points at (RDS, in production) is what
gets archived from. This file never touches the database directly. OPEN-633: when the task
definition carries the RDS secret (RDS_USERNAME/RDS_PASSWORD plus RDS_HOST/RDS_PORT/RDS_DBNAME),
main() builds DATABASE_URL from it when the launcher passed none (cloud_collector.apply_rds_task_secret).

Credentials come from boto3's default chain -- an env-var access key here, an ECS task role in
the cloud, matching cloud_collector.py's own "role-based" framing exactly.
"""

import json
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path

import boto3

from cloud_collector import (
    EXIT_DO_NOT_RETRY,
    S3Memory,
    SourceLock,
    LockUnavailable,
    MemoryUnavailable,
    _MI_WAF_COOKIE_MIN_FRESHNESS_SECONDS,
    _manifest_code_and_entry,
    _mi_waf_cookies_are_fresh,
    apply_rds_task_secret,
    touch_do_not_retry,
)

# The summary line `archive()` (openstates-core, text_extract.py) prints on every run, win or
# lose: "<state>: <N> bills checked | fetched=X skipped=Y archived=Z fetch_errors=A blocked=B
# extract_errors=C conflicts=D concurrent_writes=E s3_verified=F s3_unverified=G
# persist_errors=H" (OPEN-263 added persist_errors at the end, 2026-09-10). Parsed rather than
# re-derived, per this repo's own "one place, sourced" rule -- the counts this runner reports
# are exactly what the archiver itself already computed, not a second count of the same thing
# arrived at a different way.
#
# OPEN-263 (review round 1): persist_errors is its own optional trailing group, not a required
# part of the line, specifically so this parser can still read a summary line from an
# openstates-core build that predates it -- these two repos deploy as separate images on their
# own schedules, so a version skew window where ddp-open-states has this change and
# openstates-core doesn't (or vice versa) is a real, expected case, not a hypothetical.
_SUMMARY_LINE_RE = re.compile(
    r"(?P<state>\S+): (?P<checked>\d+) bills checked \| "
    r"fetched=(?P<fetched>\d+) skipped=(?P<skipped>\d+) "
    r"archived=(?P<archived>\d+) fetch_errors=(?P<fetch_errors>\d+) "
    r"blocked=(?P<blocked>\d+) extract_errors=(?P<extract_errors>\d+) "
    r"conflicts=(?P<conflicts>\d+) concurrent_writes=(?P<concurrent_writes>\d+) "
    r"s3_verified=(?P<s3_verified>\d+) s3_unverified=(?P<s3_unverified>\d+)"
    r"(?: persist_errors=(?P<persist_errors>\d+))?"
)


def parse_summary_line(output: str):
    """Returns the last matching summary line's counts as a dict of ints, or None if the
    archiver's output never produced one -- e.g. it crashed before printing anything, or
    printed only the WAF-abort line (`click.secho(f"{state}: aborted -- {e}", ...)`), which
    has a different shape and is deliberately not matched here.

    persist_errors defaults to 0 when parsing a summary line from a pre-OPEN-263
    openstates-core build that never printed the field at all -- absence there means "this
    archiver version couldn't have reported the failure," not "zero failures happened," but 0
    is still the least-wrong value this runner can report rather than surfacing None into
    every downstream consumer that expects an int."""
    match = None
    for line in output.splitlines():
        m = _SUMMARY_LINE_RE.search(line)
        if m:
            match = m
    if match is None:
        return None
    groups = match.groupdict()
    if groups["persist_errors"] is None:
        groups["persist_errors"] = "0"
    return {k: (v if k == "state" else int(v)) for k, v in groups.items()}


def emit_completion_record(*, status, source, run_id, session=None, counts=None,
                            duration_s=None):
    """This runner's own completion record -- deliberately not `cloud_collector`'s
    `emit_completion_record()`. See the module docstring's "What is genuinely NEW" section for
    why: that function's `mode`/`found` fields are scrape-shaped and neither applies here."""
    record = {"source": source, "run_id": run_id, "status": status}
    if session:
        record["session"] = session
    if counts is not None:
        record.update(counts)
    if duration_s is not None:
        record["duration_s"] = duration_s
    print(json.dumps(record))


def parse_kv_args(argv):
    """`key=value` pairs after the state, order-independent -- same contract as
    cloud_collector.py's own `parse_kv_args`, duplicated rather than imported because this
    file's caller only ever needs `session`/`n`, and importing a second module's argument
    parser for two lines of logic is not a saving worth the coupling."""
    params = {}
    for arg in argv:
        if "=" not in arg:
            raise ValueError(f"expected key=value, got {arg!r}")
        k, v = arg.split("=", 1)
        params[k] = v
    return params


def main(argv, s3_client=None):
    if len(argv) < 1:
        print("usage: cloud_archiver.py <state> [session=<session>] [n=<count>]",
              file=sys.stderr)
        return 1
    state, kv_argv = argv[0], argv[1:]
    started = time.time()
    run_id = os.environ.get("RUN_ID") or f"{state}-archive-{uuid.uuid4().hex[:12]}"

    try:
        params = parse_kv_args(kv_argv)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id)
        return 1

    session = params.get("session")

    # OPEN-1682: `n` caps the run at that many bills (os-text-extract's -n, "for testing"); refused before anything runs
    # when it is not a positive whole number, never passed on to fail inside the subprocess.
    if "n" in params and not (params["n"].isascii() and params["n"].isdigit() and int(params["n"]) > 0):
        print(f"ERROR: n must be a positive whole number, got {params['n']!r}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        return 1

    # OPEN-633 (D2): when ddp-sync passes no DATABASE_URL, the database login comes from the task definition's secret;
    # os-text-extract (Django) reads the DATABASE_URL this sets (archive_env copies
    # os.environ).
    try:
        apply_rds_task_secret()
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        return 1

    try:
        bucket = os.environ["MEMORY_BUCKET"]
    except KeyError:
        print("ERROR: MEMORY_BUCKET is required", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        return 1

    client = s3_client or boto3.client("s3")
    prefix = os.environ.get("MEMORY_PREFIX", "")
    try:
        memory = S3Memory(client, bucket, prefix)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        return 1

    # A third lock alongside collection's `_lock` (OPEN-187) and the loader's `_import_lock`
    # (OPEN-203) -- same SourceLock class, same S3-conditional-write mechanism, a new suffix so
    # none of the three ever collide with each other's key. Keyed on the bare state, matching
    # both siblings: archiving one jurisdiction from two places at once is the same class of
    # hazard collection already named this class to prevent.
    lock = SourceLock(client, bucket, prefix, holder=run_id, suffix="_archive_lock")
    try:
        acquired = lock.acquire(state)
    except LockUnavailable as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        touch_do_not_retry()
        return EXIT_DO_NOT_RETRY
    if not acquired:
        print(f"ERROR: another archive run of {state} already holds the lock -- refusing to "
              f"start a second one", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session)
        touch_do_not_retry()
        return EXIT_DO_NOT_RETRY

    try:
        try:
            return _archive(state, session, params, run_id, started, memory)
        except Exception:
            print(f"ERROR: unhandled exception during {state} archive", file=sys.stderr)
            emit_completion_record(status="failed", source=state, run_id=run_id,
                                    session=session)
            raise
    finally:
        lock.release(state)


def _archive_needs_published_cookie(state, manifest_path=None):
    """OPEN-1568: whether this state's archive must run with the published WAF cookie, read from
    its manifest entry: waf.profile is cookie_provider AND waf.fargate_safe is false. A state with
    no manifest entry (a brand-new candidate) is not gated. A manifest that does not load or
    validate raises, as for cloud_collector's other manifest readers -- never guess."""
    entry = _manifest_code_and_entry(state, manifest_path)[1]
    if entry is None:
        return False
    waf = entry["waf"]
    return waf["profile"] == "cookie_provider" and waf["fargate_safe"] is False


def _archive(state, session, params, run_id, started, memory):
    import tempfile

    archive_env = dict(os.environ, ARCHIVE_S3_MODE="direct")

    # A state whose documents sit behind a WAF that the cloud cannot pass on its own (manifest
    # waf.profile cookie_provider with fargate_safe false -- Michigan today) is fetched with the
    # cookie the Mac publishes to the memory store: the same handoff cloud_collector.py built for
    # OPEN-188/189, not a second implementation of it. Every other state skips this entirely.
    if _archive_needs_published_cookie(state):
        cookie_file = f"{state}_waf_cookies.json"
        label = state.upper()
        with tempfile.TemporaryDirectory() as cache_dir:
            try:
                cookie_fetched = memory.hydrate_cache(state, cache_dir, cookie_file)
            except MemoryUnavailable as e:
                print(f"ERROR: {e} -- refusing to attempt {label}'s archive without being "
                      f"able to check for a published cookie", file=sys.stderr)
                emit_completion_record(status="failed", source=state, run_id=run_id,
                                        session=session)
                return 1
            if not cookie_fetched or not _mi_waf_cookies_are_fresh(
                cache_dir, cookie_file, time.time(),
                _MI_WAF_COOKIE_MIN_FRESHNESS_SECONDS,
            ):
                print(
                    f"ERROR: no fresh published {label} WAF cookie in the memory store -- "
                    "refusing to attempt a bare archive run (same rule OPEN-188 applies to "
                    "collection)",
                    file=sys.stderr,
                )
                emit_completion_record(status="failed", source=state, run_id=run_id,
                                        session=session)
                # Retryable, not EXIT_DO_NOT_RETRY -- expected to self-heal at the Mac's next
                # scheduled publish tick, exactly as cloud_collector.py's identical check does.
                return 1
            archive_env["CACHE_DIR"] = cache_dir
            return _run_archive_command(state, session, params, run_id, started, archive_env)

    return _run_archive_command(state, session, params, run_id, started, archive_env)


def _run_archive_command(state, session, params, run_id, started, archive_env):
    cmd = [os.environ.get("OS_TEXT_EXTRACT", "os-text-extract"), "archive", state]
    # OPEN-1682: core's `archive` takes click OPTIONS (--session, -n); bare words `session X` / `n N` were refused with exit 2
    if session:
        cmd += ["--session", session]
    if "n" in params:
        cmd += ["-n", params["n"]]

    # Streamed to stderr as it's produced, not buffered -- same reasoning as
    # cloud_collector.py's identical choice: a task killed mid-run (`ecs stop-task`) has no
    # SIGTERM handler here, so anything only written after the process exits is lost with the
    # container. Streaming means CloudWatch has already seen it.
    output_lines = []
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             env=archive_env, text=True, bufsize=1)
    for line in proc.stdout:
        output_lines.append(line)
        print(line, end="", file=sys.stderr)
    proc.wait()
    output = "".join(output_lines)

    duration_s = int(time.time() - started)
    counts = parse_summary_line(output)

    if proc.returncode != 0:
        print(f"ERROR: {state} archive failed, exit {proc.returncode}", file=sys.stderr)
        emit_completion_record(status="failed", source=state, run_id=run_id, session=session,
                                counts=counts, duration_s=duration_s)
        return 1

    if counts is None:
        # A zero exit with no recognizable summary line is a run whose outcome cannot be
        # confirmed -- the shape a deploy-ordering mistake or an output-format drift would
        # take. An unparseable outcome is treated as a failure, not a soft "ok" with a
        # different label: cron/orchestration typically acts on exit code, not on inspecting a
        # completion record's status string, so a 0 here would still read as success to
        # anything watching only the exit code, defeating the point of flagging it at all.
        print(f"ERROR: {state} archive exited 0 but produced no parseable summary line -- "
              f"cannot confirm counts", file=sys.stderr)
        emit_completion_record(status="unparsed", source=state, run_id=run_id,
                                session=session, counts=counts, duration_s=duration_s)
        return 1

    emit_completion_record(status="ok", source=state, run_id=run_id, session=session,
                            counts=counts, duration_s=duration_s)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
