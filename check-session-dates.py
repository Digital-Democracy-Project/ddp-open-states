#!/usr/bin/env python3
"""
check-session-dates.py -- does upstream openstates agree with our fork on each state's current and upcoming
regular-session dates? (OPEN-1265)

Why: a Voatz poll closes at the end of its session's last day, taken from our own session list, which is hand-kept
per state in our openstates-scrapers fork (`legislative_sessions` in scrapers/<st>/__init__.py); the broker copies it
every 30 minutes. Nothing noticed when the public openstates project changed a session's dates, and nothing looked
anywhere else when a date is missing. This is READ-ONLY: it fetches two files per state over public https, compares
them and writes a status file. It never writes the session list, the broker or Voatz, and it has no state-specific
rule (one comparison for every state in jurisdictions.yaml that is not paused).

What "changed" means. For every CURRENT or UPCOMING regular session (classification not "special"; its end date is
missing, or within 30 days of today or later, or its start is in the future, or it is active), compare our fork's main
with upstream's main:
  * `end_date_differs` / `start_date_differs`: both sides have the session and a date differs (with upstream's last
    commit on that file, looked up only for a state that differs; best effort);
  * `missing_in_fork`: upstream has a current/upcoming session our fork lacks;
  * `missing_upstream` (informational, never alerted): our fork has one upstream lacks, our own addition.
`needs_candidate`: a session whose end date is missing or empty on either side, or where the two sides disagree. A
real source has to decide those: a person or agent session searches the legislature's own calendar and records a
CANDIDATE with `--record-candidate` (state, session, end date, source URL and the date it was read are all required);
the next run attaches it to its item and marks one older than 90 days stale. A candidate is a note for a human, never
a write to the list: the fix to a date is a scrapers-fork pull request, as before. This script does no web search.

A failure to read or parse either side of any state is reported as a failure (exit 3, `status: failed` for that state),
never as "no change". Exit 0: every state was read (differences are in the status file); 2: bad arguments.

Usage:
  check-session-dates.py [--out logs/session-date-status.json] [--candidates logs/session-date-candidates.json]
                         [--manifest jurisdictions.yaml] [--state oh] [--delay 1.0]
  check-session-dates.py --record-candidate oh 135 2026-12-31 --source https://... --read-on 2026-12-03
"""

from __future__ import annotations

import argparse
import ast
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Callable

FORK_REPO = "Digital-Democracy-Project/openstates-scrapers"
UPSTREAM_REPO = "openstates/openstates-scrapers"
BRANCH = "main"
RAW = "https://raw.githubusercontent.com/{repo}/{branch}/scrapers/{module}/__init__.py"
COMMITS = "https://api.github.com/repos/{repo}/commits?path=scrapers/{module}/__init__.py&sha={branch}&per_page=1"
RECENT_DAYS = 30  # a session that ended within this many days is still "current"
CANDIDATE_STALE_DAYS = 90
USER_AGENT = "ddp-session-date-check (read-only; OPEN-1265)"
ALERT_KINDS = ("end_date_differs", "start_date_differs", "missing_in_fork")
MIN_REAL_YEAR = 1990

Fetch = Callable[[str], str]


class ReadError(Exception):
    """A source could not be fetched or parsed (never to be read as 'no change')."""


# --- fetching ---------------------------------------------------------------------------------------------------------

def http_get(url: str, timeout: float = 30.0) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8")
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise ReadError(f"{url}: {type(e).__name__}: {e}") from e


# --- parsing the session list ------------------------------------------------------------------------------------------

def _module_constants(tree: ast.Module) -> dict[str, Any]:
    """Module-level `NAME = "literal"` assignments (the fork writes GA154_START that way)."""
    out: dict[str, Any] = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, SyntaxError):
                pass
    return out


_UNREADABLE = object()


def _value(node: ast.AST, consts: dict[str, Any]) -> Any:
    if isinstance(node, ast.Name):
        return consts.get(node.id, _UNREADABLE)
    try:
        return ast.literal_eval(node)
    except (ValueError, SyntaxError):
        return _UNREADABLE


def parse_sessions(source: str) -> list[dict[str, Any]]:
    """The `legislative_sessions` list of a scrapers/<st>/__init__.py, one dict per session with the keys this check
    needs (identifier, classification, start_date, end_date, active). A field that cannot be read statically is
    absent from its dict and named in `_unreadable`, so the caller reports it instead of guessing. Raises ReadError
    when the file does not parse or has no list."""
    try:
        tree = ast.parse(source)
    except SyntaxError as e:
        raise ReadError(f"does not parse: {e}") from e
    consts = _module_constants(tree)
    found = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "legislative_sessions" for t in node.targets):
            found = node.value
            break
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "legislative_sessions":
            found = node.value
            break
    if not isinstance(found, ast.List):
        raise ReadError("no legislative_sessions list found")
    sessions = []
    for elt in found.elts:
        if not isinstance(elt, ast.Dict):
            raise ReadError("a legislative_sessions entry is not a dict literal")
        raw: dict[str, Any] = {}
        unreadable = []
        for k, v in zip(elt.keys, elt.values):
            key = _value(k, consts) if k is not None else _UNREADABLE
            if not isinstance(key, str):
                continue
            val = _value(v, consts)
            if val is _UNREADABLE:
                unreadable.append(key)
            else:
                raw[key] = val
        sess = {k: raw.get(k) for k in ("identifier", "classification", "start_date", "end_date", "active", "name") if k in raw}
        if "identifier" not in sess:
            raise ReadError("a legislative_sessions entry has no readable identifier")
        sess["identifier"] = str(sess["identifier"])
        if unreadable:
            sess["_unreadable"] = sorted(set(unreadable) & {"start_date", "end_date", "classification", "active"})
        sessions.append(sess)
    return sessions


def _iso(value: Any) -> dt.date | None:
    if isinstance(value, dt.date):
        return value
    try:
        return dt.date.fromisoformat(str(value))
    except (TypeError, ValueError):
        return None


def is_current_or_upcoming(sess: dict[str, Any], today: dt.date) -> bool:
    if (sess.get("classification") or "primary") == "special":
        return False
    end, start = _iso(sess.get("end_date")), _iso(sess.get("start_date"))
    if end is None:  # a missing or unusable end date: still current until someone gives it one
        return start is None or start >= today - dt.timedelta(days=366)
    if end >= today - dt.timedelta(days=RECENT_DAYS):
        return True
    return bool(start and start > today) or sess.get("active") is True


# --- comparing ---------------------------------------------------------------------------------------------------------

def _end_unusable(value: Any) -> bool:
    d = _iso(value)
    return d is None or d.year < MIN_REAL_YEAR


def compare(fork: list[dict], upstream: list[dict], today: dt.date) -> tuple[list[dict], list[dict]]:
    """(differences, needs_candidate) for one state."""
    f = {s["identifier"]: s for s in fork}
    u = {s["identifier"]: s for s in upstream}
    diffs: list[dict] = []
    needs: list[dict] = []
    for ident in sorted(set(f) | set(u)):
        fs, us = f.get(ident), u.get(ident)
        live = [s for s in (fs, us) if s is not None and is_current_or_upcoming(s, today)]
        if not live:
            continue
        if fs is None:
            diffs.append({"kind": "missing_in_fork", "session": ident, "upstream": _dates(us)})
            continue
        if us is None:
            diffs.append({"kind": "missing_upstream", "session": ident, "fork": _dates(fs)})
            continue
        for field, kind in (("end_date", "end_date_differs"), ("start_date", "start_date_differs")):
            a, b = fs.get(field), us.get(field)
            if str(a) != str(b) and not (a is None and b is None):
                diffs.append({"kind": kind, "session": ident, "fork": a, "upstream": b})
        reasons = []
        if _end_unusable(fs.get("end_date")):
            reasons.append("our fork has no usable end date")
        if _end_unusable(us.get("end_date")):
            reasons.append("upstream has no usable end date")
        if str(fs.get("end_date")) != str(us.get("end_date")) and not reasons:
            reasons.append("our fork and upstream disagree on the end date")
        # `active` is often computed from today's date (Delaware's GA154_STARTED); it does not decide an end date, so an
        # unreadable `active` alone is not a reason to ask for a source.
        unreadable = sorted((set(fs.get("_unreadable", [])) | set(us.get("_unreadable", []))) - {"active"})
        if unreadable:
            reasons.append(f"could not read statically: {', '.join(unreadable)}")
        if reasons:
            needs.append({"session": ident, "reasons": reasons, "fork_end_date": fs.get("end_date"), "upstream_end_date": us.get("end_date")})
    return diffs, needs


def _dates(s: dict | None) -> dict:
    return {"start_date": (s or {}).get("start_date"), "end_date": (s or {}).get("end_date")}


def diff_key(state: str, d: dict) -> str:
    """Stable identity of a difference, so a caller can tell a NEW one from one it has already reported."""
    return "|".join(str(x) for x in (state, d["session"], d["kind"], d.get("fork"), d.get("upstream")))


# --- candidates --------------------------------------------------------------------------------------------------------

def validate_candidate(rec: dict, today: dt.date) -> list[str]:
    """Reasons a candidate record is not acceptable (empty when it is)."""
    problems = []
    for field in ("state", "session", "end_date", "source_url", "read_on"):
        if not str(rec.get(field) or "").strip():
            problems.append(f"{field} is required")
    if rec.get("end_date") and _iso(rec["end_date"]) is None:
        problems.append("end_date is not an ISO date (YYYY-MM-DD)")
    if rec.get("source_url") and not str(rec["source_url"]).lower().startswith("https://"):
        problems.append("source_url must be an https:// link to the legislature's own page")
    read_on = _iso(rec.get("read_on"))
    if rec.get("read_on") and read_on is None:
        problems.append("read_on is not an ISO date")
    elif read_on and read_on > today:
        problems.append("read_on is in the future")
    return problems


def load_candidates(path: str | None) -> list[dict]:
    if not path or not os.path.exists(path):
        return []
    with open(path) as fh:
        data = json.load(fh)
    if not isinstance(data, list):
        raise ReadError(f"{path} is not a JSON list")
    return data


def record_candidate(path: str, rec: dict, today: dt.date) -> None:
    problems = validate_candidate(rec, today)
    if problems:
        raise ValueError("; ".join(problems))
    existing = [r for r in load_candidates(path) if not (r.get("state") == rec["state"] and str(r.get("session")) == str(rec["session"]))]
    existing.append({**rec, "session": str(rec["session"]), "recorded_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(existing, fh, indent=1, sort_keys=True)
    os.replace(tmp, path)


def attach_candidates(state: str, needs: list[dict], candidates: list[dict], today: dt.date) -> None:
    for item in needs:
        for rec in candidates:
            if rec.get("state") == state and str(rec.get("session")) == item["session"]:
                read_on = _iso(rec.get("read_on"))
                stale = bool(read_on and (today - read_on).days > CANDIDATE_STALE_DAYS)
                item["candidate"] = {k: rec.get(k) for k in ("end_date", "source_url", "read_on")} | {"stale": stale}
                item["candidate"]["problems"] = validate_candidate(rec, today)


# --- the run ------------------------------------------------------------------------------------------------------------

def manifest_states(path: str) -> list[dict]:
    import yaml

    with open(path) as fh:
        data = yaml.safe_load(fh)
    out = []
    for code, entry in sorted(data.items()):
        if not isinstance(entry, dict) or entry.get("status") == "paused":
            continue
        hosts = ((entry.get("scrape") or {}).get("probe_urls")) or []
        out.append({"code": code, "module": entry.get("scraper_module") or code, "site": hosts[0] if hosts else None})
    return out


def _upstream_commit(module: str, get: Fetch, upstream_repo: str = UPSTREAM_REPO) -> dict | None:
    try:
        data = json.loads(get(COMMITS.format(repo=upstream_repo, branch=BRANCH, module=module)))
        c = data[0]
        return {"sha": c["sha"][:10], "date": c["commit"]["committer"]["date"], "title": c["commit"]["message"].splitlines()[0][:120]}
    except Exception:  # noqa: BLE001 -- best effort: an unknown commit never hides the difference
        return None


def run(states: list[dict], get: Fetch, today: dt.date, candidates: list[dict], delay: float = 0.0,
        sleep: Callable[[float], None] = time.sleep, fork_repo: str = FORK_REPO, upstream_repo: str = UPSTREAM_REPO) -> dict:
    result: dict[str, Any] = {}
    for st in states:
        entry: dict[str, Any] = {"module": st["module"], "site": st["site"]}
        try:
            fork = parse_sessions(get(RAW.format(repo=fork_repo, branch=BRANCH, module=st["module"])))
            sleep(delay)
            up = parse_sessions(get(RAW.format(repo=upstream_repo, branch=BRANCH, module=st["module"])))
            sleep(delay)
        except ReadError as e:
            entry.update(status="failed", error=str(e)[:300])
            result[st["code"]] = entry
            continue
        diffs, needs = compare(fork, up, today)
        for d in diffs:
            d["key"] = diff_key(st["code"], d)
        if any(d["kind"] in ALERT_KINDS for d in diffs):
            entry["upstream_commit"] = _upstream_commit(st["module"], get, upstream_repo)
            sleep(delay)
        attach_candidates(st["code"], needs, candidates, today)
        entry.update(status="ok", differences=diffs, needs_candidate=needs)
        result[st["code"]] = entry
    return result


def summarize(states: dict[str, dict]) -> dict:
    return {
        "states_read": sum(1 for e in states.values() if e["status"] == "ok"),
        "states_failed": sorted(c for c, e in states.items() if e["status"] == "failed"),
        "alertable_differences": sum(1 for e in states.values() for d in e.get("differences", []) if d["kind"] in ALERT_KINDS),
        "needs_candidate": sum(len(e.get("needs_candidate", [])) for e in states.values()),
    }


def main(argv: list[str] | None = None, get: Fetch | None = None) -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--manifest", default=os.path.join(here, "jurisdictions.yaml"))
    ap.add_argument("--out", default=os.path.join(here, "logs", "session-date-status.json"))
    ap.add_argument("--candidates", default=os.path.join(here, "logs", "session-date-candidates.json"))
    ap.add_argument("--state", action="append", help="only this state code (repeatable)")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests (default 1)")
    ap.add_argument("--today", help="override today's date (YYYY-MM-DD), for tests")
    ap.add_argument("--fork-repo", default=FORK_REPO, help="GitHub owner/name of our fork (ddp-sync passes the one its fork-upstream check uses)")
    ap.add_argument("--upstream-repo", default=UPSTREAM_REPO, help="GitHub owner/name of the public upstream")
    ap.add_argument("--record-candidate", nargs=3, metavar=("STATE", "SESSION", "END_DATE"))
    ap.add_argument("--source")
    ap.add_argument("--read-on")
    args = ap.parse_args(argv)
    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()

    if args.record_candidate:
        state, session, end = args.record_candidate
        rec = {"state": state, "session": session, "end_date": end, "source_url": args.source, "read_on": args.read_on}
        try:
            record_candidate(args.candidates, rec, today)
        except ValueError as e:
            print(f"candidate not recorded: {e}", file=sys.stderr)
            return 2
        print(f"recorded candidate {state} {session} end {end} (source {args.source}, read {args.read_on}) in {args.candidates}; nothing else was changed")
        return 0

    states = manifest_states(args.manifest)
    if args.state:
        states = [s for s in states if s["code"] in set(args.state)]
        if not states:
            print("no such state in the manifest", file=sys.stderr)
            return 2
    candidates = load_candidates(args.candidates)
    result = run(states, get or http_get, today, candidates, delay=args.delay, fork_repo=args.fork_repo, upstream_repo=args.upstream_repo)
    record = {"checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "today": today.isoformat(),
              "summary": summarize(result), "states": result}
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    tmp = args.out + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(record, fh, indent=1, sort_keys=True)
    os.replace(tmp, args.out)
    s = record["summary"]
    print(f"read {s['states_read']} state(s), failed {len(s['states_failed'])} {s['states_failed']}; "
          f"{s['alertable_differences']} difference(s) to look at; {s['needs_candidate']} session(s) need a real source; status in {args.out}")
    return 3 if s["states_failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
