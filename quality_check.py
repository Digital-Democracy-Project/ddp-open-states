#!/usr/bin/env python3
"""
Data quality check: samples bills and people from the local openstates DB,
fetches the same records from both local api-v3 (localhost:8002) and the live
v3.openstates.org API, and diffs the key fields.

Designed to stay well within the 250 req/day API rate limit by default.

--coverage (OPEN-289): full Tier 1+2 sweep of every bill in a jurisdiction/session,
sourced from that jurisdiction's govbot-data git clone (https://github.com/chihacknight/
govbot) rather than the live API -- no per-request rate limit, so it isn't capped to a
sample. Falls back automatically to the live-API methodology only when govbot doesn't
have that jurisdiction/session locally synced.

Usage:
    OPENSTATES_API_KEY=<key> python3 quality_check.py
    OPENSTATES_API_KEY=<key> python3 quality_check.py --bills 10 --people 5
    OPENSTATES_API_KEY=<key> python3 quality_check.py --jurisdiction fl
    OPENSTATES_API_KEY=<key> python3 quality_check.py --coverage fl 2026
    python3 quality_check.py --structural ky --api-url \\
        --openstates-core-root <core checkout> --core-commit <40-hex: the core api-v3 runs>

--api-url (OPEN-958): the same --structural gates and the govbot --coverage check, with OUR side read
through api-v3 (HTTP GETs only, no database login) instead of the database. The database modes are
unchanged. See PRIMITIVES.md for what it needs and what it cannot do.

Environment:
    OPENSTATES_API_KEY   Real API key for v3.openstates.org (required)
    DATABASE_URL         Local openstates DB (default: openstates:openstates_dev@localhost/openstates)
    RESOLVE_RDS_LIVE     Set to "true" to resolve DATABASE_URL from Secrets Manager instead
                         (OPEN-260) -- for pointing this at RDS without relying on a cached
                         RDS_DATABASE_URL, which goes stale every time RDS's own automatic
                         7-day credential rotation fires. Requires RDS_CREDENTIALS_SECRET_ARN
                         to also be set.
    QUALITY_CHECK_API_KEY  --api-url only: the api-v3 key (default: the documented local dev key)
    GOVBOT_DATA_DIR      Where --coverage clones/updates govbot-data repos (OPEN-289); each run
                         does `git pull --ff-only` there first and prints the commit it read.
                         Default: ~/.govbot-data
"""

import os
import re
import datetime
import sys
import json
import difflib
import time
import random
import argparse
import textwrap
import subprocess
import shutil
import psycopg2
import requests
from collections import defaultdict

# ── Config ────────────────────────────────────────────────────────────────────

LOCAL_API  = "http://localhost:8002"
LIVE_API   = "https://v3.openstates.org"
LOCAL_KEY  = "00000000-0000-0000-0000-000000000001"
LIVE_KEY   = os.environ.get("OPENSTATES_API_KEY", "")


def _resolve_db_url() -> str:
    """Returns the DATABASE_URL this script should use.

    OPEN-260: mirrors openstates-core's own init_django()/_resolve_database_url() -- see that
    docstring for the full incident this fixes. RESOLVE_RDS_LIVE=true opts into resolving the
    current RDS credential from Secrets Manager instead of trusting whatever DATABASE_URL is
    set in this process's environment; off by default, so pointing this script at a local
    Postgres is unaffected.

    pm-review: matches this project's own `os.getenv(X, "false").lower() == "true"` boolean
    convention rather than a bare truthiness check -- RESOLVE_RDS_LIVE=0 or =false must NOT
    enable this, which a plain `if os.environ.get(...)` would have gotten wrong.
    """
    if os.environ.get("RESOLVE_RDS_LIVE", "false").lower() == "true":
        from openstates.utils.rds_credentials import resolve_rds_database_url

        url, error = resolve_rds_database_url()
        if error:
            raise RuntimeError(f"RESOLVE_RDS_LIVE set but could not resolve an RDS credential: {error}")
        return url

    return os.environ.get(
        "DATABASE_URL",
        "postgresql://openstates:openstates_dev@localhost:5433/openstates",
    )


DB_URL = _resolve_db_url()

# OPEN-327: both tables below are derived from jurisdictions.yaml, not typed here. JURISDICTIONS is the QA
# sweep list (enrollment.qa_sweep; us is handled separately via US_JURISDICTION and is not on it);
# OCD_TO_CODE covers every manifest jurisdiction. A manifest that is missing or fails
# validation stops the tool with the validator's messages instead of sweeping a guessed list.
from validate_jurisdictions import load_and_validate

# OPEN-445: shared with verify-jurisdiction's Stage 0 gates -- the one implementation of each rule.
from qa_primitives import (
    ocd_jurisdiction_id as _ocd_id,
    count_people_loaded,
    count_db_votes_with_dedupe_key,
    find_db_vote_key_collisions,
    attribution_resolution_rates,
    unlabelled_failed_votes_summary,
    unlabelled_failed_votes_lines,
)


def _load_manifest():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jurisdictions.yaml")
    data, errors = load_and_validate(path)
    if errors:
        raise SystemExit("quality_check.py: jurisdictions.yaml is not usable:\n  " + "\n  ".join(errors))
    return data


_MANIFEST = _load_manifest()
JURISDICTIONS = [c for c, e in _MANIFEST.items() if e["enrollment"]["qa_sweep"]]
US_JURISDICTION = "us"

# OCD jurisdiction → short code (inverse of what api-v3 stores)
OCD_TO_CODE = {_ocd_id(c): c for c in _MANIFEST}

# Jurisdictions where a bill has two permanent, separate upstream identifiers over
# its life (a docket number assigned at filing, a bill number assigned once read
# in) and our own scraper deliberately keeps only one -- see
# PLAN-coverage-completeness-check.md §10 (MA: HD/SD docket numbers vs. H/S bill
# numbers). A naive Tier 1 identifier-set diff overstates the real gap for any
# jurisdiction with this shape by counting live's permanent docket-stage record as
# "missing" even though the bill is fully present locally under its bill number.
# Absent here == unaffected: run_coverage_check()'s behavior is unchanged for any
# jurisdiction not in this map.
DOCKET_PREFIX_MAP = {
    "ma": {"docket_prefixes": ("HD", "SD")},
    # FL: a Senate/House bill is filed under a temporary SPB/HPB docket number,
    # then replaced in place by a permanent SB/HB (or CS/SB, CS/HB) number once
    # formally read in -- confirmed live (OPEN-63): flsenate.gov/Session/Bill/2026/7000
    # (an SPB 7000 list entry's own URL) now renders as "CS/SB 7000", no trace of
    # the old identifier. Live's API keeps the frozen SPB/HPB record permanently
    # as its own entity even though the site itself has moved on -- same shape as
    # MA's HD/SD above.
    "fl": {"docket_prefixes": ("SPB", "HPB")},
}


def split_missing_by_docket_prefix(missing, jurisdiction):
    """Split a Tier 1 `missing` set into "real" (bills genuinely absent locally)
    and "docket_duplicate" (live's permanent docket-stage record of a bill we
    already have under its bill number -- not a real gap, see DOCKET_PREFIX_MAP
    above). Jurisdictions absent from DOCKET_PREFIX_MAP get `missing` back
    unchanged as "real" with an empty docket_duplicate set."""
    config = DOCKET_PREFIX_MAP.get(jurisdiction)
    if not config:
        return {"real": set(missing), "docket_duplicate": set()}

    docket_prefixes = tuple(config["docket_prefixes"])
    real, docket_duplicate = set(), set()
    for identifier in missing:
        if identifier.startswith(docket_prefixes):
            docket_duplicate.add(identifier)
        else:
            real.add(identifier)
    return {"real": real, "docket_duplicate": docket_duplicate}


def breakdown_by_prefix(identifiers):
    """Count identifiers by their leading alphabetic prefix, e.g. {'H': 61, 'S':
    101, 'HD': 4765, 'SD': 2656} -- informational only, generalizes the by-hand
    prefix table PLAN-coverage-completeness-check.md §10 built for MA to any
    jurisdiction's Tier 1 output."""
    counts = defaultdict(int)
    for identifier in identifiers:
        match = re.match(r"^[A-Za-z]+", identifier)
        counts[match.group(0) if match else identifier] += 1
    return dict(counts)


def motion_text_chamber_mismatch(vote):
    """OPEN-67 reproduction, as a single-vote invariant check (not a local-vs-live
    diff): does this vote's own motion_text ("House/ passed 3rd reading", "Senate/
    failed", ...) agree with the chamber it's actually recorded under? Mirrors
    ddp-broker-py's own check exactly -- text starting "house" implies chamber
    "lower", "senate" implies "upper". Returns None for a vote whose motion_text
    doesn't start with either word (not applicable -- not a mismatch, just out of
    scope for this check, e.g. "Governor signed"). Returns True if they agree,
    False if they don't."""
    motion = normalize(vote.get("motion_text"))
    if motion.startswith("house"):
        expected = "lower"
    elif motion.startswith("senate"):
        expected = "upper"
    else:
        return None
    actual = (vote.get("organization") or {}).get("classification")
    return expected == actual


def parse_bill_ids(raw):
    """Split --bill-ids' comma-separated identifier list into a clean, ordered,
    deduplicated list -- e.g. "HB392, HB392,SB189" -> ["HB392", "SB189"]. Blank
    entries (trailing/repeated commas) are dropped rather than becoming a spurious
    empty-string lookup."""
    seen = set()
    result = []
    for part in raw.split(","):
        identifier = part.strip()
        if identifier and identifier not in seen:
            seen.add(identifier)
            result.append(identifier)
    return result

# ── Output helpers ─────────────────────────────────────────────────────────────

PASS  = "✓"
FAIL  = "✗"
WARN  = "~"
SKIP  = "-"
NOT_RUN = "?"   # OPEN-1081: the check could not run on this data, so the state is NOT verified by it (not a pass, not a skip)


class Tee:
    """Write to multiple streams at once (console + log file)."""
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()


class Report:
    def __init__(self):
        self.checks = []

    def record(self, symbol, label, detail=""):
        self.checks.append((symbol, label, detail))
        icon = {"✓": "\033[32m✓\033[0m", "✗": "\033[31m✗\033[0m",
                "~": "\033[33m~\033[0m", "-": "\033[90m-\033[0m",
                "?": "\033[33m?\033[0m"}.get(symbol, symbol)
        line = f"  {icon}  {label}"
        if detail:
            line += f"  [{detail}]"
        print(line)

    def summary(self):
        total  = len(self.checks)
        passed = sum(1 for s, _, _ in self.checks if s == PASS)
        warned = sum(1 for s, _, _ in self.checks if s == WARN)
        failed = sum(1 for s, _, _ in self.checks if s == FAIL)
        skipped = sum(1 for s, _, _ in self.checks if s == SKIP)
        not_run = [label for s, label, _ in self.checks if s == NOT_RUN]
        print()
        print("─" * 60)
        line = f"  {passed}/{total} passed  |  {warned} warnings  |  {failed} failures  |  {skipped} skipped"
        if not_run:
            line += f"  |  {len(not_run)} NOT RUN"
        print(line)
        for label in not_run:
            print(f"  NOT VERIFIED (a pass above does not cover it): {label}")
        print("─" * 60)
        return failed == 0

# ── Sampling from local DB ────────────────────────────────────────────────────

def _jurisdiction_like_patterns(jurisdiction_code):
    """OCD-id LIKE patterns for one jurisdiction code, for `j.id LIKE ANY(%s)`. A state is
    `.../state:<code>/...`; D.C. is `.../district:dc/...` (OPEN-1588), so both are accepted and
    nothing else (a `place:` or `school_district:` id with the same code must not match)."""
    return [f"%/state:{jurisdiction_code}/%", f"%/district:{jurisdiction_code}/%"]

def sample_bills(conn, jurisdiction_code, n):
    """Return n random (identifier, session, jurisdiction_ocd_id) tuples."""
    cur = conn.cursor()
    cur.execute("""
        SELECT b.identifier, ls.identifier AS session, j.id AS jid
        FROM opencivicdata_bill b
        JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
        JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
        WHERE j.id LIKE ANY(%s)
        ORDER BY RANDOM()
        LIMIT %s
    """, (_jurisdiction_like_patterns(jurisdiction_code), n))
    return cur.fetchall()


def sample_bills_us(conn, n):
    """Sample from US federal bills specifically."""
    cur = conn.cursor()
    cur.execute("""
        SELECT b.identifier, ls.identifier AS session, j.id AS jid
        FROM opencivicdata_bill b
        JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
        JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
        WHERE j.id = 'ocd-jurisdiction/country:us/government'
        ORDER BY RANDOM()
        LIMIT %s
    """, (n,))
    return cur.fetchall()


def fetch_all_local_identifiers(conn, jurisdiction_code, session):
    """Every bill identifier we have locally for a jurisdiction + session.
    US federal has no `state:` component in its OCD id (unlike every state
    jurisdiction), so it needs an exact match instead of the LIKE pattern below --
    same split sample_bills()/sample_bills_us() already use for the same reason."""
    cur = conn.cursor()
    if jurisdiction_code == "us":
        cur.execute("""
            SELECT b.identifier FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            WHERE j.id = 'ocd-jurisdiction/country:us/government' AND ls.identifier = %s
        """, (session,))
    else:
        cur.execute("""
            SELECT b.identifier FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            WHERE j.id LIKE ANY(%s) AND ls.identifier = %s
        """, (_jurisdiction_like_patterns(jurisdiction_code), session))
    return {row[0] for row in cur.fetchall()}


def sample_local_bills_for_session(conn, jurisdiction_code, session, limit=None, random_order=False):
    """Identifiers for a jurisdiction + session, sampled entirely from the local DB --
    no live API pagination needed. This is what lets Tier 2 run standalone: it doesn't
    need Tier 1's public/local diff, just a starting set of bills to check individually
    against live. Same us/state: split as fetch_all_local_identifiers, for the same
    reason (US federal's OCD id has no state: component)."""
    cur = conn.cursor()
    order_clause = "ORDER BY RANDOM()" if random_order else "ORDER BY b.identifier"
    limit_clause = "LIMIT %s" if limit else ""
    if jurisdiction_code == "us":
        params = (session, limit) if limit else (session,)
        cur.execute(f"""
            SELECT b.identifier FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            WHERE j.id = 'ocd-jurisdiction/country:us/government' AND ls.identifier = %s
            {order_clause} {limit_clause}
        """, params)
    else:
        like_pattern = _jurisdiction_like_patterns(jurisdiction_code)
        params = (like_pattern, session, limit) if limit else (like_pattern, session)
        cur.execute(f"""
            SELECT b.identifier FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            WHERE j.id LIKE ANY(%s) AND ls.identifier = %s
            {order_clause} {limit_clause}
        """, params)
    return [row[0] for row in cur.fetchall()]


def fetch_all_public_identifiers(jurisdiction, session, api_key):
    """Every bill identifier the live API has for a jurisdiction + session (paginated).
    Sleeps between pages to stay under the licensed tier's 2 req/sec limit (§6 of the plan).
    Retries a page a few times on transient network errors before giving up -- a single
    flaky request out of ~900+ pages shouldn't kill the whole run."""
    identifiers = set()
    page = 1
    while True:
        for attempt in range(4):
            try:
                r = requests.get(f"{LIVE_API}/bills", params={
                    "jurisdiction": jurisdiction, "session": session,
                    "page": page, "per_page": 20, "apikey": api_key,
                }, timeout=30)
                r.raise_for_status()
                data = r.json()
                break
            except (requests.exceptions.RequestException,) as e:
                if attempt == 3:
                    raise
                wait = 2 ** attempt
                print(f"    ...page {page} failed ({e.__class__.__name__}), "
                      f"retry {attempt + 1}/3 in {wait}s")
                time.sleep(wait)
        identifiers.update(b["identifier"] for b in data["results"])
        max_page = data["pagination"]["max_page"]
        if page % 50 == 0:
            print(f"    ...page {page}/{max_page}, {len(identifiers)} identifiers so far")
        if page >= max_page:
            break
        page += 1
        time.sleep(0.5)
    return identifiers


def sample_people(conn, jurisdiction_code, n):
    """Return n random (person_id, name) tuples."""
    cur = conn.cursor()
    # DISTINCT + ORDER BY RANDOM() needs a subquery in PostgreSQL
    cur.execute("""
        SELECT id, name FROM (
            SELECT DISTINCT p.id, p.name
            FROM opencivicdata_person p
            JOIN opencivicdata_membership m ON m.person_id = p.id
            JOIN opencivicdata_organization o ON m.organization_id = o.id
            JOIN opencivicdata_jurisdiction j ON o.jurisdiction_id = j.id
            WHERE j.id LIKE ANY(%s)
              AND o.classification IN ('upper', 'lower')
        ) sub
        ORDER BY RANDOM()
        LIMIT %s
    """, (_jurisdiction_like_patterns(jurisdiction_code), n))
    return cur.fetchall()

# ── API helpers ───────────────────────────────────────────────────────────────

# requests builds its exception message from the full request URL, and the API key
# travels as a query parameter -- so every recorded error wrote the live key in
# cleartext into the log. 21 files under logs/quality-check/ already carry it.
# Scrub at the single point where an exception becomes recorded text.
_APIKEY_RE = re.compile(r"(apikey=)[^&\s\]]+", re.I)


def _redact(text):
    """Strip the API key out of anything derived from a request URL."""
    return _APIKEY_RE.sub(r"\1<redacted>", text)


# OPEN-169: transient throttling used to be indistinguishable from a data defect.
# fetch_bill() had no retry, so one HTTP 429 or read timeout became a permanent
# "live API error" FAIL for that bill -- and the bill was never actually compared.
# A full MA 194th run on 2026-08-25 reported 205 failures of which 181 were this,
# i.e. 88% of the "failures" were our own client giving up, while the bills behind
# them went unchecked and were silently counted as neither pass nor fail.
_TRANSIENT_STATUS = frozenset({429, 500, 502, 503, 504})


def _is_transient(exc):
    """True for errors worth retrying: throttling, 5xx, timeouts, connection drops."""
    if isinstance(exc, (requests.exceptions.Timeout,
                        requests.exceptions.ConnectionError)):
        return True
    resp = getattr(exc, "response", None)
    return resp is not None and resp.status_code in _TRANSIENT_STATUS


def _get_with_retry(url, params, timeout=15, attempts=4):
    """GET with exponential backoff on transient failures.

    The wait is `max(exponential_backoff, min(Retry-After, 60))` -- so a Retry-After
    only ever *lengthens* the wait, never shortens it below our own backoff, and one
    oversized header cannot stall a whole run. A Retry-After expressed as an HTTP-date
    is ignored in favour of plain backoff; the live API has only ever sent numeric
    values. Non-transient errors (a 404, a malformed request) raise immediately rather
    than burning three retries on a result that will not change.
    """
    if attempts < 1:
        raise ValueError(f"attempts must be >= 1, got {attempts}")
    for attempt in range(attempts):
        try:
            r = requests.get(url, params=params, timeout=timeout)
            r.raise_for_status()
            return r
        except Exception as e:
            if attempt == attempts - 1 or not _is_transient(e):
                raise
            wait = 2 ** attempt
            resp = getattr(e, "response", None)
            if resp is not None:
                try:
                    wait = max(wait, min(float(resp.headers.get("Retry-After", 0)), 60))
                except (TypeError, ValueError):
                    pass
            time.sleep(wait)


def fetch_bill(base_url, api_key, jurisdiction, session, identifier):
    """Fetch a bill with votes + sponsorships from an api-v3 endpoint."""
    params = {
        "jurisdiction": jurisdiction,
        "session":      session,
        "identifier":   identifier,
        "include":      ["votes", "sponsorships", "actions"],
        "apikey":       api_key,
    }
    try:
        r = _get_with_retry(f"{base_url}/bills", params)
        results = r.json().get("results", [])
        return results[0] if results else None
    except Exception as e:
        return {"_error": _redact(str(e))}


def fetch_person(base_url, api_key, person_id):
    """Fetch a person record."""
    params = {"id": person_id, "apikey": api_key}
    try:
        r = _get_with_retry(f"{base_url}/people", params)
        results = r.json().get("results", [])
        return results[0] if results else None
    except Exception as e:
        return {"_error": _redact(str(e))}

# ── Govbot-backed comparison (OPEN-289) ────────────────────────────────────────
#
# govbot (https://github.com/chihacknight/govbot) publishes one git repo per
# jurisdiction (govbot-data/<slug>-legislation) built by running the real upstream
# openstates/scrapers image on its own CI schedule -- no API, no rate limit, just a
# `git clone`. Verified directly against a real bill (FL SR 1402, 2026) before this
# was built: title, latest action/date, sponsor, and full action sequence all matched
# the live v3.openstates.org API exactly. Because govbot and the live API both run
# essentially the same *unforked* upstream scraper logic (unlike DDP's own fork,
# which carries jurisdiction-specific patches), they track each other closely --
# govbot is a credible, verified-in-practice proxy for "what would the live API say,"
# not just a theoretical one.
#
# Ramon's decision (OPEN-289): govbot is the PRIMARY comparison source for
# --coverage, not a parallel/alongside check. The live-API methodology above
# (fetch_all_public_identifiers/fetch_bill) becomes the fallback, used only when a
# jurisdiction's govbot repo can't be cloned/updated, or doesn't have the requested
# session yet -- never as a standing second check run alongside govbot.

GOVBOT_DATA_DIR = os.environ.get("GOVBOT_DATA_DIR", os.path.expanduser("~/.govbot-data"))

# govbot's federal repo is govbot-data/usa-legislation, not govbot-data/us-legislation --
# confirmed directly (git ls-remote) before writing this, since an earlier investigation
# had assumed "us" and gotten a 404. Every other jurisdiction code in this file maps to
# an identically-named govbot repo, so this map only needs the one exception.
GOVBOT_REPO_SLUG = {"us": "usa"}

# OPEN-847: where govbot keeps one session folder for what we split into several
# sessions, list ours here (govbot folder -> our sessions). Maine: govbot's `132` is
# our 132R1+132S1+132R2 (2,450 bills both sides; specials are separate here, OPEN-747).
# Maryland: govbot files the 2026 special-session bills under `2026`, we under 2026s1.
# Oklahoma (OPEN-1227): govbot's `2026` is the whole 2025-2026 biennium (6,006 bills); we keep the
# 3,252 bills filed in 2025 under session 2025 (OPEN-758) and 2,754 under 2026, none in both.
# Absent here == govbot's folder and our session have the same name (every other state).
GOVBOT_SESSION_GROUPS = {
    ("me", "132"): ("132R1", "132S1", "132R2"),
    ("md", "2026"): ("2026", "2026s1"),
    ("ok", "2026"): ("2025", "2026"),
}


def _govbot_session_group(jurisdiction_code, session):
    """(govbot session folder, [our sessions]) for a --coverage session argument.
    Accepts either side's name, so `--coverage me 132` and `--coverage me 132R2` both
    compare govbot's whole `132` against all three of ours."""
    key = (jurisdiction_code, session)
    if key in GOVBOT_SESSION_GROUPS:
        return session, list(GOVBOT_SESSION_GROUPS[key])
    for (code, govbot_session), ours in GOVBOT_SESSION_GROUPS.items():
        if code == jurisdiction_code and session in ours:
            return govbot_session, list(ours)
    return session, [session]


def _govbot_slug(jurisdiction_code):
    return GOVBOT_REPO_SLUG.get(jurisdiction_code, jurisdiction_code)


def _govbot_repo_path(jurisdiction_code):
    return os.path.join(GOVBOT_DATA_DIR, f"{_govbot_slug(jurisdiction_code)}-legislation")


def _run_git(args, cwd=None, timeout=300):
    """subprocess.run wrapper for the git calls below -- never raises, always returns
    a (ok, stdout_or_stderr) pair, so a clone/fetch failure becomes a normal fallback
    decision rather than an uncaught exception aborting the whole coverage check."""
    try:
        result = subprocess.run(
            ["git", *args], cwd=cwd, timeout=timeout,
            capture_output=True, text=True,
        )
        if result.returncode != 0:
            return False, (result.stderr or result.stdout).strip()[:300]
        return True, result.stdout.strip()
    except (subprocess.TimeoutExpired, OSError) as e:
        return False, f"{e.__class__.__name__}: {e}"


GOVBOT_NOT_UPDATED = "NOT UPDATED"  # in _ensure_govbot_repo's detail when the pull failed and the old copy was used


def _ensure_govbot_repo(jurisdiction_code):
    """Clone this jurisdiction's govbot-data repo if we don't have it locally yet, or
    pull it (`git pull --ff-only origin main`) if we do, so a comparison never runs on a
    copy that is behind govbot (Ramon: pull before comparing, in case upstream data has not
    merged in). Never raises -- every failure mode (repo doesn't exist upstream, network
    error, clone timeout) comes back as (False, None, <reason>) so the caller can fall back
    to the live API cleanly, matching every other never-raise contract in this file.

    The pull is never destructive: a clone with local changes is left alone, and a pull that
    cannot fast-forward (or has no network) is NOT an error: the existing copy is used and
    the detail says GOVBOT_NOT_UPDATED and why, so the output never claims a current copy it
    does not have. (The update used to be fetch --depth 1 + reset --hard, which threw away
    whatever the clone held and failed the whole check on a network error.)

    Returns (ok, repo_path_or_None, detail) -- detail is a short human-readable string
    for the "which source was used" signal OPEN-289 requires either way: on success, which
    govbot commit (short sha and commit date) the comparison read; on failure, why.
    """
    repo_path = _govbot_repo_path(jurisdiction_code)
    repo_url = f"https://github.com/govbot-data/{_govbot_slug(jurisdiction_code)}-legislation.git"
    not_updated = ""

    if not os.path.isdir(os.path.join(repo_path, ".git")):
        try:
            os.makedirs(GOVBOT_DATA_DIR, exist_ok=True)
        except OSError as e:
            return False, None, f"could not create {GOVBOT_DATA_DIR!r}: {e}"
        ok, detail = _run_git(["clone", "--depth", "1", repo_url, repo_path])
        if not ok:
            # pm-review: an interrupted/partial clone leaves a directory behind
            # with no usable .git -- left alone, every future run would see
            # "not a fresh clone" (no .git dir yet, so this same branch), retry
            # the clone into a non-empty directory, and fail again forever.
            # Clearing it here is what makes the next run's clone attempt a
            # real retry instead of a permanent, self-inflicted failure.
            shutil.rmtree(repo_path, ignore_errors=True)
            return False, None, f"clone failed: {detail}"
    else:
        ok, dirty = _run_git(["status", "--porcelain"], cwd=repo_path)
        if ok and dirty:
            not_updated = "the clone has local changes, left untouched"
        elif not ok:
            not_updated = f"git status failed: {dirty}"
        else:
            ok, detail = _run_git(["pull", "--ff-only", "origin", "main"], cwd=repo_path)
            if not ok:
                not_updated = f"pull --ff-only failed: {detail}"
            else:
                # pm-review: a pull that says "up to date" on a clone whose HEAD is AHEAD of origin/main (a local
                # commit, another branch) succeeds too; the copy read must be govbot's main, not that
                ok_head, head_sha = _run_git(["rev-parse", "HEAD"], cwd=repo_path)
                ok_tip, tip_sha = _run_git(["rev-parse", "origin/main"], cwd=repo_path)
                if not (ok_head and ok_tip) or head_sha != tip_sha:
                    not_updated = "the clone's HEAD is not govbot's origin/main (a local commit or another branch)"

    ok, head = _run_git(["log", "-1", "--format=%h %cs"], cwd=repo_path)
    if not ok:
        return False, None, f"update failed: {not_updated or head}"
    sha, _, commit_date = head.partition(" ")
    which = f"main @ {sha}, commit date {commit_date}"
    if not_updated:
        return True, repo_path, f"{GOVBOT_NOT_UPDATED} ({not_updated}); using the existing copy, {which}"
    return True, repo_path, f"pulled {which}"


def _govbot_session_dir(jurisdiction_code, session, repo_path):
    return os.path.join(repo_path, "country:us", f"state:{_govbot_slug(jurisdiction_code)}",
                        "sessions", session)


def _parse_govbot_ref(raw):
    """govbot encodes entity references (a vote_event's own `organization` field,
    `organization_id`, `person_id`, `from_organization`) as a string prefixed with
    `~` followed by a JSON object -- e.g. `'~{"classification": "upper"}'` -- rather
    than the nested dict api-v3 returns for the same information. Returns {} for
    None/non-string/malformed input instead of raising; this file only ever reads
    `.get("classification")` off the result, which degrades to None either way."""
    if not isinstance(raw, str) or not raw.startswith("~"):
        return {}
    try:
        parsed = json.loads(raw[1:])
    except (json.JSONDecodeError, ValueError):
        return {}
    # pm-review: valid JSON that isn't itself an object (e.g. "~[]", "~\"x\"", "~null")
    # would otherwise pass through as-is and break every caller's .get(...) -- every
    # real govbot reference is an object, so anything else is treated the same as
    # malformed input.
    return parsed if isinstance(parsed, dict) else {}


def _govbot_latest_action_description(actions):
    """The live API's own `latest_action_description` is a precomputed field;
    govbot's metadata.json only has the full `actions` list. Sorts by date rather
    than trusting array order -- govbot's own actions do appear chronological in
    practice, but nothing in the schema guarantees it, and getting this wrong would
    silently corrupt the one field compare_bills() diffs most often.
    Among actions on the same date the file's own direction decides. OPEN-1339: Alaska's
    files are chronological within a day, so the LAST of equal dates is the latest (plain
    max() returns the FIRST, which made ~700 of Alaska's 856 bills show a false "latest_action
    differs"). OPEN-1726: Nebraska's files are newest first, so there the FIRST of equal
    dates is the latest (the last-wins rule made 570 of 1,847 NE bills differ). Direction is
    read from the file: dates only ever going down => newest first; otherwise (ascending, mixed, or
    only one date, nothing to read) => the OPEN-1339 last-wins rule."""
    if not actions:
        return ""
    dates = [a.get("date") or "" for a in actions]
    newest_first = any(b < a for a, b in zip(dates, dates[1:])) and not any(
        b > a for a, b in zip(dates, dates[1:])
    )
    sign = -1 if newest_first else 1
    _, latest = max(enumerate(actions), key=lambda ia: (ia[1].get("date") or "", sign * ia[0]))
    return latest.get("description") or ""


def _govbot_vote_event_shape(raw, first_seen=None):
    """One govbot vote event (a vote_event object, or an old per-file log) reshaped into
    the {start_date, motion_text, organization: {classification}, counts, votes} shape
    compare_bills() expects from a live api-v3 bill's own votes[].

    `_batch` / `_first_seen` (OPEN-1340) say which govbot scrape wrote the event: the
    vote_event's own `bill` id changes each time govbot rescrapes the bill, and the jsonl
    line's `first_seen` is when it wrote it. compare_bills() ignores both;
    collapse_superseded_govbot_votes() reads them."""
    return {
        "_batch": raw.get("bill") or "",
        "_first_seen": first_seen or "",
        "start_date": raw.get("start_date") or "",
        "motion_text": raw.get("motion_text") or "",
        "organization": _parse_govbot_ref(raw.get("organization")),
        "counts": raw.get("counts") or [],
        "votes": [
            {"voter_name": v.get("voter_name"), "option": v.get("option")}
            for v in (raw.get("votes") or [])
        ],
    }


def _load_govbot_vote_events(bill_dir):
    """Read one bill's vote events from govbot, reshaped by _govbot_vote_event_shape().

    OPEN-1093: govbot's current layout keeps them in the bill folder's
    `vote_event_logs.jsonl`, one JSON object per line with the event under its
    `vote_event` key. The reader used to look only for a `logs/` folder of
    `*.vote_event.*.json` files that govbot no longer writes, so every bill came back with
    no votes and the vote comparison never ran. The old `logs/` layout is kept as a
    fallback, used only when the .jsonl file is absent (never both, so no event is
    counted twice). Most bills never get a roll call: no events is an empty list, not an
    error."""
    events = []
    jsonl_path = os.path.join(bill_dir, "vote_event_logs.jsonl")
    if os.path.isfile(jsonl_path):
        try:
            with open(jsonl_path) as f:
                lines = f.read().splitlines()
        except OSError:
            # a permissions error or a file that disappears mid-run (concurrent govbot
            # update) degrades to "no votes found for this bill", not a crash
            return events
        for line in lines:
            if not line.strip():
                continue
            try:
                parsed = json.loads(line)
                raw = parsed.get("vote_event")
                line_first_seen = parsed.get("first_seen")
            except (json.JSONDecodeError, AttributeError):
                continue
            if isinstance(raw, dict):
                events.append(_govbot_vote_event_shape(raw, first_seen=line_first_seen))
        return events
    logs_dir = os.path.join(bill_dir, "logs")
    if not os.path.isdir(logs_dir):
        return events
    try:
        fnames = os.listdir(logs_dir)
    except OSError:
        # pm-review: a permissions error or a directory that disappears mid-run
        # (concurrent govbot update) must degrade to "no votes found for this
        # bill," the same as no logs/ dir at all -- not crash the whole check.
        return events
    for fname in fnames:
        if ".vote_event." not in fname:
            continue
        try:
            with open(os.path.join(logs_dir, fname)) as f:
                raw = json.load(f)
        except (OSError, json.JSONDecodeError):
            continue
        events.append(_govbot_vote_event_shape(raw))
    return events


def _load_govbot_bill(bill_dir):
    """Read one govbot bill directory (metadata.json + its vote events, see
    _load_govbot_vote_events) into the same shape compare_bills() expects from a live api-v3 bill response --
    identifier, title, latest_action_description, votes[], sponsorships[]. govbot's
    own sponsorships already carry the same name/classification/entity_type/primary
    fields api-v3 does, so no reshaping is needed there. Returns None if
    metadata.json is missing or unreadable, matching fetch_bill()'s own
    None-on-not-found contract."""
    try:
        with open(os.path.join(bill_dir, "metadata.json")) as f:
            meta = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    return {
        "identifier": meta.get("identifier"),
        "title": meta.get("title") or "",
        "latest_action_description": _govbot_latest_action_description(meta.get("actions")),
        "votes": _load_govbot_vote_events(bill_dir),
        "sponsorships": meta.get("sponsorships") or [],
    }


def _normalize_bill_identifier(identifier):
    """govbot's metadata.json `identifier` field zero-pads the bill number for some
    jurisdictions (e.g. MI: "SB 0001"), while DDP's local DB/api-v3 use OpenStates'
    own unpadded convention ("SB 1") -- confirmed 2026-09-14 against MI, where this
    alone accounted for 1503 of 1590 "missing" Tier 1 bills (every one of them
    actually present locally, just under the unpadded key). Strip the padding so
    both sides compare on the same format. Anything that doesn't match a simple
    PREFIX-space-digits shape is returned unchanged rather than risk mangling an
    identifier format we don't recognize."""
    # A trailing letter suffix (NE "LB1001A", "LR317CA": appropriation bills and constitutional
    # amendments, which govbot writes with no space) is kept, OPEN-1126.
    match = re.match(r"^([A-Z]+)\s*0*(\d+)([A-Z]*)$", identifier)
    if match:
        return f"{match.group(1)} {match.group(2)}{match.group(3)}"
    # D.C. (OPEN-1588): govbot writes "B26-0001", "PR26-0844", "CER26-0001"; we store "B 26-0001". The
    # council period and the serial are kept as they are (the leading zeros are part of the number).
    match = re.match(r"^([A-Z]+)\s*(\d+)-(\d+)$", identifier)
    if match:
        return f"{match.group(1)} {match.group(2)}-{match.group(3)}"
    return identifier


def build_govbot_bill_index(jurisdiction_code, session, repo_path):
    """One pass over a govbot session's bills/ directory, keyed by each bill's own
    metadata.json `identifier` field -- NOT the directory name, which strips spaces
    (a real bill directory is "SB60", but its own identifier field is "SB 60") and
    can't be trusted to reconstruct that format for every jurisdiction. The key is
    run through _normalize_bill_identifier() first since govbot's own identifier
    field isn't always DDP's local format either (see that function's docstring).
    Shared by both the Tier 1 identifier-set diff and Tier 2's per-bill lookups
    below, so a govbot-backed coverage check reads each bill's files exactly once
    regardless of how many times it's referenced."""
    bills_dir = os.path.join(_govbot_session_dir(jurisdiction_code, session, repo_path), "bills")
    index = {}
    if not os.path.isdir(bills_dir):
        return index
    try:
        names = os.listdir(bills_dir)
    except OSError:
        # pm-review: same reasoning as _load_govbot_vote_events -- an unreadable
        # bills/ dir must degrade to "no bills found," which
        # run_coverage_check_with_fallback() already treats as "govbot isn't
        # usable here, fall back to the live API," not a crash.
        return index
    for name in names:
        bill_dir = os.path.join(bills_dir, name)
        if not os.path.isdir(bill_dir):
            continue
        bill = _load_govbot_bill(bill_dir)
        if bill and bill.get("identifier"):
            index[_normalize_bill_identifier(bill["identifier"])] = bill
    return index


# OPEN-1340: states whose govbot vote_event_logs.jsonl is known to keep superseded copies of
# votes the legislature later edited (Alaska 34: 20 of 856 bills, 11 of them checked
# against the legislature's own page, see PRIMITIVES.md). A state is added here only after
# its own copies are shown to be superseded ones, never by assumption.
# OPEN-1364: Florida added (197 of its 198 "missing votes" bills were such copies).
# OPEN-1366: South Carolina added (govbot stores each roll call 2 or 3 times, one line per rescrape).
# OPEN-1727: Pennsylvania added (581 "missing votes" bills; govbot keeps the old copy next to a
# re-scraped one that gained an amendment number or an "other" count, see GOVBOT_ADDED_DETAIL_COPY_STATES).
GOVBOT_SUPERSEDED_COPY_STATES = {"ak", "fl", "sc", "pa"}

# States whose re-published copy may ALSO carry more than the old one: an amendment number in the
# text ("Adopt Amendment" -> "Adopt Amendment A01141") and a larger "other" count (49-0-0 -> 49-0-1).
# Only these states get the looser twin test; Alaska, Florida and South Carolina keep the exact one.
GOVBOT_ADDED_DETAIL_COPY_STATES = {"pa"}

# States where a re-published copy may carry a different date (Alaska HB 193 AM NO 8, seven
# weeks off), so identical wording alone makes a twin. NOT Florida: its Senate committees
# record two real votes with identical wording and tally on different days (SB 436 and SB 892:
# "Favorable" 8-0 on two dates), and identical wording across days would drop one of them.
GOVBOT_DATE_MOVED_COPY_STATES = {"ak"}

# Two govbot copies of one vote differ only by wording: "(ADOPTING)" -> "(ADOPTED)",
# "CC RPT" -> "CC REPORT", "FOR" -> "TO". Measured on Alaska 34 the genuine twins score
# 0.857 to 1.0 on this ratio; unrelated votes with equal tallies and equal numbers score
# under 0.7 ("AM NO 4 FAILED" vs "RESCIND ACTION AM 4 FAILED" is 0.68).
SUPERSEDED_COPY_MIN_TEXT_RATIO = 0.85


def _vote_text_core(motion_text):
    """The motion text without its journal page ("#2179"), upper-cased, letters and digits only."""
    text = re.sub(r"#\s*\d+\s*$", "", motion_text or "").upper()
    return re.sub(r"[^A-Z0-9]", "", text)


def _vote_text_numbers(motion_text):
    """Amendment / bill numbers in a motion text (not the Y/N/E/A tally, not the page)."""
    text = re.sub(r"#\s*\d+\s*$", "", motion_text or "").upper()
    return re.findall(r"\d+", re.sub(r"\b[YNEA]\d+\b", "", text))


def _vote_tally(vote):
    return sorted((c.get("option"), c.get("value")) for c in (vote.get("counts") or []))


def _tally_with_added_other(older, newer):
    """OPEN-1727: yes, no and every other option equal; only `other` may be larger in `newer`."""
    def split(vote):
        counts = {c.get("option"): c.get("value") or 0 for c in (vote.get("counts") or [])}
        other = counts.pop("other", 0)
        return sorted(counts.items()), other
    (old_rest, old_other), (new_rest, new_other) = split(older), split(newer)
    return old_rest == new_rest and new_other >= old_other


_NUMBER_TOKEN = re.compile(r"\b[A-Z]?\d+\b", re.I)


def _number_tokens(motion_text):
    """Every number token of a motion text, amendment letter included ("A01141", "2"), upper-cased (OPEN-1727).
    _vote_text_numbers() drops "A01141" as if it were an abstain count ("A1"), so it cannot tell two PA amendments apart."""
    return _NUMBER_TOKEN.findall((motion_text or "").upper())


def _is_subsequence(small, big):
    """True when every item of `small` is in `big`, in the same order, extra items of `big` allowed."""
    rest = iter(big)
    return all(item in rest for item in small)


def _is_superseded_twin(older, newer, date_may_move=True, added_detail=False):
    """True when `newer` is govbot's re-published copy of the vote `older` holds.

    Same chamber and tally, the same amendment/bill numbers, wording within
    SUPERSEDED_COPY_MIN_TEXT_RATIO, and the same day or (only when date_may_move) the identical
    text (HB 193's re-published AM NO 8 carries a date seven weeks off). The journal page is NOT used:
    the stale copy's page was 1, 2 and 7 pages off in Alaska (HB 25, SB 200, HB 302).

    added_detail=True (Pennsylvania, OPEN-1727) lets the newer copy hold more: an "other" count
    above the older's (yes and no still equal) and amendment numbers the older text lacked (the older text's numbers must
    all still be in the newer one, in order, extra ones allowed); the wording must then be identical once the numbers are taken out."""
    if older.get("organization") != newer.get("organization"):
        return False
    a, b = older.get("motion_text"), newer.get("motion_text")
    if added_detail:
        if not _tally_with_added_other(older, newer):
            return False
        if not _is_subsequence(_number_tokens(a), _number_tokens(b)):
            return False
        a, b = _NUMBER_TOKEN.sub("", a or ""), _NUMBER_TOKEN.sub("", b or "")
    else:
        if _vote_tally(older) != _vote_tally(newer):
            return False
        if _vote_text_numbers(a) != _vote_text_numbers(b):
            return False
    same_day = (older.get("start_date") or "")[:10] == (newer.get("start_date") or "")[:10]
    same_text = " ".join((a or "").split()) == " ".join((b or "").split())
    if not (same_day or (date_may_move and same_text)):
        return False
    if added_detail:
        # the wording is the same once the numbers are out: a ratio would let a long committee prefix
        # carry two different motions ("Report Bill As Amended" / "Adopt Amendment", HB 1924) over it
        return _vote_text_core(a) == _vote_text_core(b)
    return difflib.SequenceMatcher(None, _vote_text_core(a), _vote_text_core(b)).ratio() \
        >= SUPERSEDED_COPY_MIN_TEXT_RATIO


def _vote_tally_nonzero(vote):
    """The vote's counts as sorted (option, value) pairs, a count of 0 left out (OPEN-1447: a missing
    count and a count of 0 are the same count, so an extra `other: 0` is no difference)."""
    return sorted((c.get("option"), c.get("value")) for c in (vote.get("counts") or []) if c.get("value"))


def _days_apart(a, b):
    """Calendar days between two vote dates (first 10 characters, YYYY-MM-DD); None when either is unreadable."""
    try:
        return abs((datetime.date.fromisoformat((a or "")[:10]) - datetime.date.fromisoformat((b or "")[:10])).days)
    except ValueError:
        return None


ADDED_DETAIL_OPTIONS = {"other", "excused", "not voting"}  # the counts Michigan's later govbot scrape adds (OPEN-1447)
RESCRAPED_COUNT_OPTIONS = {"other", "excused"}  # the counts a govbot re-scrape may change on one vote (NH other; NY excused)


def _same_tally_or_detail_added(older, newer):
    """OPEN-1447: the two votes carry the same non-empty tally (a zero count is no count), OR the same yes and no
    counts where `newer` only ADDS detail: every excused / not-voting count `older` holds is still there with the same
    value, and `newer` may hold more of ADDED_DETAIL_OPTIONS only. Michigan's later govbot scrapes add the excused / not-voting counts
    to a vote an earlier scrape listed with yes and no only (SB 616, HB 6262: 689 groups); the yes/no pair must be real
    (a vote with neither is compared on its whole tally only), so a changed yes or no is never "added detail".

    The `other` count (New Hampshire's absent / excused total) and the `excused` count (New York: A 1260 Assembly Vote,
    excused 7, then 11, same yes, same day: 130 bills) are the counts that may also CHANGE (RESCRAPED_COUNT_OPTIONS):
    govbot re-publishes the vote with a different one, so with the same real yes/no pair they do not identify a vote.
    The limit: two real votes of one chamber, one day, one yes/no split and a different `other` or `excused` count are
    taken for one (they are listed when a copy was dated a day off, and the
    NH-style repeats come from different scrapes only: see collapse_superseded_govbot_votes)."""
    a, b = dict(_vote_tally_nonzero(older)), dict(_vote_tally_nonzero(newer))
    if not a or not b:
        return False
    if a == b:
        return True
    if a.get("yes", 0) != b.get("yes", 0) or a.get("no", 0) != b.get("no", 0) or not (a.get("yes", 0) or a.get("no", 0)):
        return False
    if not set(b) - set(a) <= ADDED_DETAIL_OPTIONS:
        return False          # a new "present" / "absent" count is not the detail Michigan's later scrape adds
    return all(b.get(option) == value for option, value in a.items()
               if option not in ("yes", "no") and option not in RESCRAPED_COUNT_OPTIONS)


def _is_same_tally_twin(older, newer):
    """OPEN-1447: `newer` is govbot's re-published copy of the vote `older` holds when both are the same chamber's, carry the
    same non-empty tally (a zero count is no count; `newer` may add excused / not-voting detail to the same yes and no)
    and are dated within one day: whatever the wording became. Two copies are only ever compared across different
    scrapes (see collapse_superseded_govbot_votes)."""
    if older.get("organization") != newer.get("organization"):
        return False
    if not _same_tally_or_detail_added(older, newer):
        return False
    days = _days_apart(older.get("start_date"), newer.get("start_date"))
    return days is not None and days <= 1


def collapse_exact_duplicate_govbot_votes(events):
    """OPEN-1447 (Hawaii): govbot's repeated rows of ONE vote, written by different govbot runs, collapsed to the newest run's.

    Hawaii's vote_event `bill` id is the same for every scrape, so every event of a bill looks like one batch and
    collapse_superseded_govbot_votes() (which never merges events of one batch) leaves 480 identical rows standing.
    Rows identical in chamber, date-time, wording and the whole tally are one vote when their `first_seen` (the govbot
    run that wrote the line) differs: the rows of the OLDER runs are dropped, the newest run's stay. Rows that share
    a `first_seen` are never merged (Alaska's genuine same-day, same-tally votes one page apart come from one run), and
    neither are rows without a `first_seen`. The voter lists are not compared: a re-published Hawaii row holds an
    empty or partial list while its twin holds the names. The limit: a second REAL vote identical in all four fields,
    first written by a LATER govbot run than the first, would be taken for a copy."""
    def key(e):
        return ((e.get("organization") or {}).get("classification") or "", e.get("start_date") or "",
                " ".join((e.get("motion_text") or "").split()), tuple(_vote_tally_nonzero(e)))

    newest = {}
    for e in events:
        if e.get("_first_seen"):
            newest[key(e)] = max(newest.get(key(e), ""), e["_first_seen"])
    return [e for e in events if not e.get("_first_seen") or e["_first_seen"] == newest[key(e)]]


TWELVE_HOUR_COPY_TOLERANCE = datetime.timedelta(minutes=1)


def _vote_clock(vote):
    """The vote's start as a datetime, None when unreadable (a trailing Z is read as UTC)."""
    try:
        return datetime.datetime.fromisoformat(((vote or {}).get("start_date") or "").replace("Z", "+00:00"))
    except ValueError:
        return None


def _naive_utc(moment):
    return moment.astimezone(datetime.timezone.utc).replace(tzinfo=None) if moment.tzinfo else moment


def collapse_twelve_hour_govbot_copies(events, dropped_log=None):
    """OPEN-1447 (US Senate): govbot's re-scrape of 2026-11-27 wrote a SECOND copy of each Senate vote with its clock time exactly
    12 hours later (HR 5371 cloture 60-40: 2025-11-09 13:27 UTC = our time, copy 2025-11-10 01:27). Across midnight UTC the
    copy is another calendar day, the day our own votes already hold other votes, so it was reported as a missing vote
    (7 bills). Two events of one chamber with the same wording and the same whole non-empty tally, 12 h (+/- a
    minute) apart in absolute time (the written dates are not compared), are one vote: the LATER one (the re-stamped copy) is dropped, the
    earlier one (our stored time) stays. The pairs that stay on one day are in scope too: govbot writes both copies in one scrape, which
    the batch-based rules never merge, and measured on the US Senate they are 9 of HR 5371's 12 re-stamped pairs, so leaving
    them kept the bill failing. dropped_log gets (kept, dropped) pairs.
    Two readable times that are both offset-aware (Z or +hh:mm) or both naive are compared; one of each is not (left alone).
    The limit: two real votes with one wording and one tally exactly 12 hours apart would be taken for a copy; a chamber
    cannot usually hold two identical roll calls half a day apart, and the run prints the count and EVERY bill it applies to."""
    def key(e):
        return ((e.get("organization") or {}).get("classification") or "",
                " ".join((e.get("motion_text") or "").split()), tuple(_vote_tally_nonzero(e)))

    dropped = set()
    groups = {}
    for i, e in enumerate(events):
        if _vote_tally_nonzero(e) and _vote_clock(e):
            groups.setdefault(key(e), []).append(i)
    for indexes in groups.values():
        indexes.sort(key=lambda i: _naive_utc(_vote_clock(events[i])))
        for later in indexes:
            if later in dropped:
                continue
            for earlier in indexes:
                if earlier == later or earlier in dropped:
                    continue
                a, b = _vote_clock(events[earlier]), _vote_clock(events[later])
                if (a.tzinfo is None) != (b.tzinfo is None) or b <= a:
                    continue
                if abs((b - a) - datetime.timedelta(hours=12)) <= TWELVE_HOUR_COPY_TOLERANCE:
                    dropped.add(later)
                    if dropped_log is not None:
                        dropped_log.append((events[earlier], events[later]))
                    break
    return [e for k, e in enumerate(events) if k not in dropped]


def collapse_superseded_govbot_votes(events, date_may_move=True, added_detail=False, by_tally=False, dropped_log=None):
    """govbot's vote events for one bill with the superseded copies removed (OPEN-1340).

    When the legislature edits a journal entry, govbot rescrapes the bill and writes the
    edited vote as a new event next to the old one: the old copy is never removed. A
    scrape marks its events with the same `_batch`. An event from a NEWER batch that is
    a wording / page / date variant of an unused event from an OLDER batch (see
    _is_superseded_twin) is that vote's re-published copy, and one of the two is dropped:
    the older, so the newer (the legislature's current wording, which is what our own
    copy holds and what compare_bills() pairs on) is kept. The exception is a copy whose
    date moved: the date is then wrong on one side, and the older one's matched the
    legislature's page (HB 193 AM NO 8, 2026-05-16 vs 2026-07-22), so the newer is dropped.
    Each older event is used by at most one newer one, a newer event takes at most one twin per
    older scrape, and events of the same batch are never merged: Alaska records genuine same-day, same-tally votes one page apart in a
    single scrape (HB 289 #1911 / #1912), and only the batch tells those from a
    re-published copy. Events without batch information (the old logs/ layout) are
    returned unchanged. date_may_move=False (Florida, OPEN-1364) lets only a same-day event be a twin;
    added_detail=True (Pennsylvania, OPEN-1727) see _is_superseded_twin.
    by_tally=True (OPEN-1447, every state): the twin test is _is_same_tally_twin (same chamber, same tally, within one
    day, any wording), and the NEWER copy always stays: Wyoming's and Ohio's re-published copies re-word or shift the
    date by a day, and our own copy carries govbot's newer snapshot. dropped_log (a list) gets one (kept, dropped)
    pair per event the tally rule drops, so a caller can show which copies were dated a day apart: the one case where
    two genuinely different votes (same chamber and tally, neighbouring days, the first only in an older scrape) would
    be taken for one."""
    if not any(e.get("_batch") for e in events):
        return list(events)
    first_seen = {}
    for e in events:
        first_seen[e.get("_batch")] = min(first_seen.get(e.get("_batch"), "~"), e.get("_first_seen") or "")
    dropped = set()
    claimed = set()  # older events already paired with a newer copy
    order = sorted(range(len(events)), key=lambda i: first_seen[events[i].get("_batch")], reverse=True)
    for i in order:
        newer = events[i]
        if i in dropped or not newer.get("_batch"):
            continue
        day = (newer.get("start_date") or "")[:10]
        # one twin per older scrape (a vote kept through three scrapes has three copies); within a
        # scrape the same-day candidate wins, then the closest wording, so a persisted old copy
        # is matched before a lookalike on another day
        best = {}  # older batch -> (same_day, ratio, index)
        for j, older in enumerate(events):
            if (j in claimed or j in dropped or j == i or not older.get("_batch")
                    or first_seen[older["_batch"]] >= first_seen[newer["_batch"]]
                    or not (_is_same_tally_twin(older, newer) if by_tally
                            else _is_superseded_twin(older, newer, date_may_move, added_detail))):
                continue
            ratio = difflib.SequenceMatcher(None, _vote_text_core(older["motion_text"]),
                                            _vote_text_core(newer["motion_text"])).ratio()
            rank = ((older.get("start_date") or "")[:10] == day, ratio, -j)
            if older["_batch"] not in best or rank > best[older["_batch"]][0]:
                best[older["_batch"]] = (rank, j)
        for rank, j in best.values():
            claimed.add(j)
            if by_tally and dropped_log is not None:
                dropped_log.append((newer, events[j]))
            if rank[0] or by_tally:
                dropped.add(j)
            else:
                dropped.add(i)
    return [e for k, e in enumerate(events) if k not in dropped]


# OPEN-1375: states whose govbot 0-0 / no-voter events are shown to be bill actions, not votes
# (Virginia 2026S1: 731 of 762 events, none with a real result, none in our DB). Measured
# 2026-12-07 on every govbot clone: Arizona (1,782 of 3,446), Delaware (370 of 2,064, "SM" voice
# votes) and Nebraska (2) also have such events, but our own DB holds the same kind of event for
# them (AZ 96, DE 369, NE 2), so they are real recorded votes with no tally: leaving them out would
# hide them. Add a state only after the same check.
# Tennessee (OPEN-1447, measured 2026-12-16): 1,539 of 35,942 govbot events (1,341 bills) are 0-0 / no-voter
# "HOUSE CALENDAR & RULES COMMITTEE: H. Placed on Regular/Consent Calendar for <date>" lines (no roll call: a
# calendar action); the replica holds 50 such events (41 of that calendar wording, 9 committee entries with no tally)
# among 15,287 for session 114: the same bills now read as a WARN "local has MORE votes" (govbot's twin is left out), not a FAIL;
# the 1,270 bills whose only unmatched govbot line was one of these are not gaps. The limit: a no-tally committee
# entry we lost would not be seen either.
GOVBOT_PLACEHOLDER_VOTE_STATES = {"va", "tn"}


def is_govbot_placeholder_vote(event):
    """True for a govbot vote event that records no roll call (OPEN-1375): every count is
    zero (or there are no counts) and no voter is named. govbot writes one of these for
    bill actions that only mention a vote ("Laid on Clerk's Desk", "Prefiled and laid on
    Speaker's table"). Virginia 2026S1: 731 of 762 events. An event with a real count, or
    with named voters, is never a placeholder, so a voice vote that has a result and a count
    is kept."""
    if event.get("votes"):
        return False
    return all(not (c.get("value") or 0) for c in (event.get("counts") or []))


def drop_govbot_placeholder_votes(events):
    """(events without govbot's placeholder vote events, how many were left out)."""
    kept = [e for e in events if not is_govbot_placeholder_vote(e)]
    return kept, len(events) - len(kept)


def run_govbot_coverage_check(report, conn, jurisdiction, session, govbot_index, tier2_limit=None,
                               tier2_random=False, blast_radius_cache=None, local_sessions=None,
                               api_bills=None):
    """govbot-backed equivalent of run_coverage_check() below -- same Tier 1 (full
    identifier-set diff) + Tier 2 (compare_bills() over every shared identifier)
    shape and the same return-dict keys, but sourcing "live" data from a local
    govbot-data clone's files instead of paginating the live API. No per-request
    sleep: reading local files has no rate limit to respect, which is the whole
    point of OPEN-289 -- a full sweep of every bill, not a capped sample, and
    faster in wall-clock time too.

    Takes an already-built govbot_index (pm-review, OPEN-289) rather than a
    repo_path -- run_coverage_check_with_fallback() below has to build the index
    first anyway, to tell a real (if small) session apart from an empty/unreadable
    one before deciding whether govbot is even usable. Building it twice would
    silently double the disk I/O for no benefit.

    local_sessions (OPEN-847): our sessions that together make up govbot's `session`
    (see GOVBOT_SESSION_GROUPS); default is just `session`. Tier 1 diffs against their
    union; Tier 2 reads each bill from the one of ours that holds it.

    api_bills (OPEN-958): an ApiBills crawl. When given, `conn` is unused (pass None): our
    identifiers, our bills and the same-date blast radius all come from that one crawl.
    """
    if blast_radius_cache is None:
        blast_radius_cache = {}
    local_sessions = local_sessions or [session]
    if local_sessions != [session]:
        session_label = f"{session} (ours: {'+'.join(local_sessions)})"
    else:
        session_label = session
    print(f"\n{'═'*60}")
    print(f"  COVERAGE CHECK: {jurisdiction.upper()} {session_label}  (source: govbot)")
    print(f"{'═'*60}")

    public_ids = set(govbot_index)
    own_session = {}  # identifier -> the one of our sessions that holds it
    in_two = set()
    for ours in local_sessions:
        ours_ids = (api_bills.identifiers(ours) if api_bills is not None
                    else fetch_all_local_identifiers(conn, jurisdiction, ours))
        for identifier in ours_ids:
            if identifier in own_session:
                in_two.add(identifier)
            else:
                own_session[identifier] = ours
    local_ids = set(own_session)
    session = session_label  # the Tier 1 report lines below name the whole group

    missing = public_ids - local_ids
    extra = local_ids - public_ids
    both = public_ids & local_ids

    split = split_missing_by_docket_prefix(missing, jurisdiction)
    real_missing = split["real"]
    docket_duplicate = split["docket_duplicate"]

    print(f"  govbot={len(public_ids)}  local={len(local_ids)}  "
          f"missing={len(missing)}  extra={len(extra)}  both={len(both)}")
    if docket_duplicate:
        print(f"  ...of which {len(docket_duplicate)} are docket-stage duplicates, "
              f"not a real gap (see PLAN-coverage-completeness-check.md §10) -- "
              f"real gap: {len(real_missing)}")
        print(f"  missing by prefix: {breakdown_by_prefix(missing)}")

    if real_missing:
        report.record(FAIL, f"{jurisdiction.upper()} {session}: Tier 1 coverage (govbot) — "
                             f"{len(real_missing)} bills exist in govbot but not locally at all")
    else:
        report.record(PASS, f"{jurisdiction.upper()} {session}: Tier 1 coverage (govbot) — "
                             f"no missing bills ({len(local_ids)} local == {len(public_ids)} govbot)")
    if docket_duplicate:
        report.record(WARN, f"{jurisdiction.upper()} {session}: {len(docket_duplicate)} "
                             f"docket-stage duplicates in the raw diff, not a real gap "
                             f"(see PLAN-coverage-completeness-check.md §10)")
    if extra:
        report.record(WARN, f"{jurisdiction.upper()} {session}: {len(extra)} bills local-only "
                             f"(not automatically a failure -- see plan §4)")
    if in_two:
        report.record(WARN, f"{jurisdiction.upper()} {session}: {len(in_two)} identifiers in more "
                             f"than one of our sessions; Tier 2 compares the first "
                             f"({', '.join(sorted(in_two)[:5])})")

    tier2_ids = sorted(both)
    if tier2_limit:
        if tier2_random:
            tier2_ids = sorted(random.sample(tier2_ids, min(tier2_limit, len(tier2_ids))))
        else:
            tier2_ids = tier2_ids[:tier2_limit]
    print(f"  Running Tier 2 sub-record checks on {len(tier2_ids)} of {len(both)} "
          f"bills present in both...")
    superseded_dropped = 0  # OPEN-1340: govbot's superseded copies not counted as votes
    placeholders_dropped = 0  # OPEN-1375: govbot's 0-0 no-roll-call events not counted as votes
    exact_duplicates_dropped = 0  # OPEN-1447: identical govbot rows written by different govbot runs (Hawaii)
    same_tally_dropped = 0  # OPEN-1447: govbot's older copy of a vote (same chamber, tally, within a day)
    twelve_hour_dropped = 0  # OPEN-1447: govbot's re-stamped copy of a vote, exactly 12 hours later (US Senate)
    twelve_hour_bills = []
    day_off_bills = []  # OPEN-1447: bills where a dropped copy was dated a day off its twin (to audit by hand)
    ours_with_votes = both_with_votes = 0  # OPEN-1093: bills where our copy has votes / govbot's too
    for i, identifier in enumerate(tier2_ids):
        bill_session = own_session[identifier]
        label = f"{jurisdiction.upper()} {identifier} ({bill_session})"
        if api_bills is not None:
            local = api_bills.bill(bill_session, identifier)
        else:
            local = fetch_bill(LOCAL_API, LOCAL_KEY, jurisdiction, bill_session, identifier)
        live = govbot_index.get(identifier)
        if live and jurisdiction in GOVBOT_PLACEHOLDER_VOTE_STATES:
            kept, n_placeholders = drop_govbot_placeholder_votes(live.get("votes") or [])
            live = {**live, "votes": kept}
            placeholders_dropped += n_placeholders
        if live and jurisdiction in GOVBOT_SUPERSEDED_COPY_STATES:
            before = len(live.get("votes") or [])
            live = {**live, "votes": collapse_superseded_govbot_votes(
                live.get("votes") or [], date_may_move=jurisdiction in GOVBOT_DATE_MOVED_COPY_STATES,
                added_detail=jurisdiction in GOVBOT_ADDED_DETAIL_COPY_STATES)}
            superseded_dropped += before - len(live["votes"])
        if live:
            before = len(live.get("votes") or [])
            live = {**live, "votes": collapse_exact_duplicate_govbot_votes(live.get("votes") or [])}
            exact_duplicates_dropped += before - len(live["votes"])
            twelve = []
            live = {**live, "votes": collapse_twelve_hour_govbot_copies(live.get("votes") or [], dropped_log=twelve)}
            if twelve:
                twelve_hour_dropped += len(twelve)
                twelve_hour_bills.append(identifier)
            before, pairs = len(live.get("votes") or []), []
            live = {**live, "votes": collapse_superseded_govbot_votes(live.get("votes") or [], by_tally=True,
                                                                      dropped_log=pairs)}
            same_tally_dropped += before - len(live["votes"])
            if any((a.get("start_date") or "")[:10] != (b.get("start_date") or "")[:10] for a, b in pairs):
                day_off_bills.append(identifier)
        if local and local.get("votes"):
            ours_with_votes += 1
            if live and live.get("votes"):
                both_with_votes += 1
        compare_bills(report, local, live, label,
                      conn=conn, jurisdiction_code=jurisdiction, session=bill_session,
                      blast_radius_cache=blast_radius_cache,
                      shared_count_fn=(api_bills.shared_date_count(bill_session)
                                       if api_bills is not None else None))
        if i % 250 == 0:
            print(f"    ...{i}/{len(tier2_ids)}")

    if placeholders_dropped:
        print(f"  ...left out {placeholders_dropped} govbot placeholder vote events "
              f"(0-0 tally, no voters: no roll call, OPEN-1375)")
    if superseded_dropped:
        print(f"  ...left out {superseded_dropped} superseded govbot vote copies "
              f"(re-published after the legislature edited them, OPEN-1340/1364)")
    if exact_duplicates_dropped:
        print(f"  ...left out {exact_duplicates_dropped} exact duplicate govbot vote rows (identical chamber, time, wording "
              f"and tally, written by different govbot runs: the newest run's row stays, OPEN-1447)")
    if twelve_hour_dropped:
        print(f"  ...left out {twelve_hour_dropped} govbot vote copies re-stamped exactly 12 hours later "
              f"(same chamber, wording and tally; the earlier row, our stored time, stays; OPEN-1447) on {len(twelve_hour_bills)} "
              f"bills: {', '.join(twelve_hour_bills)}")
    if same_tally_dropped:
        print(f"  ...left out {same_tally_dropped} older govbot vote copies of a vote a later govbot scrape "
              f"re-publishes (same chamber and tally, dated within a day, OPEN-1447)")
        if day_off_bills:
            print(f"  ...{len(day_off_bills)} bills lost a copy dated a DAY OFF its twin (a re-dated vote, or two real votes "
                  f"on neighbouring days with one tally; read these against the legislature's page): "
                  f"{', '.join(day_off_bills)}")

    # OPEN-1093: a vote comparison that saw no vote on govbot's side for ANY bill where ours
    # has votes did not compare votes at all (the per-bill "local has MORE votes" warnings
    # then only mean "govbot's votes were not read"). Say so as a failure, never as a pass.
    if ours_with_votes and not both_with_votes:
        report.record(FAIL, f"{jurisdiction.upper()} {session}: vote comparison did not run (govbot)",
                      f"our copy has votes on {ours_with_votes} bills; govbot gave none on any of them "
                      "(its vote_event_logs.jsonl was not found, was empty, or its layout changed again)")

    return {
        "govbot": len(public_ids), "local": len(local_ids),
        "missing": sorted(missing), "extra": sorted(extra),
        "missing_real": sorted(real_missing),
        "missing_docket_duplicate": sorted(docket_duplicate),
        "missing_by_prefix": breakdown_by_prefix(missing),
        "tier2_checked": len(tier2_ids),
        "bills_with_votes_ours": ours_with_votes, "bills_with_votes_both": both_with_votes,
        "superseded_vote_copies_dropped": superseded_dropped,
        "placeholder_votes_dropped": placeholders_dropped,
        "exact_duplicate_vote_rows_dropped": exact_duplicates_dropped,
        "twelve_hour_vote_copies_dropped": twelve_hour_dropped,
        "same_tally_vote_copies_dropped": same_tally_dropped,
        "bills_with_a_copy_dropped_a_day_off": day_off_bills,
    }


def run_coverage_check_with_fallback(report, conn, jurisdiction, session, api_key,
                                      tier2_limit=None, tier2_random=False,
                                      blast_radius_cache=None, live_api_fallback=False):
    """OPEN-289: the real entry point --coverage now uses. Tries govbot first
    (clone/update this jurisdiction's govbot-data repo). When that repo can't be synced at
    all, or doesn't have the requested session yet, the check did NOT run: it records a FAIL
    that says so and returns source "none" -- it does NOT compare against the public OpenStates
    API (OPEN-1447: Virginia 2026, which govbot does not hold, was compared against the public
    API and read like a result of ours; the public API is not a source we read, BROKER-495).
    live_api_fallback=True (the CLI's --live-api-fallback) is the deliberate opt-in to the old
    live-API methodology (run_coverage_check(), unchanged), covering both a git failure and a
    jurisdiction govbot simply doesn't publish. Always prints and returns which source
    actually backed the result (OPEN-289 item 4) -- a reader must never have to guess which
    methodology a given pass/fail came from.

    pm-review: an existing-but-EMPTY bills/ directory (govbot mid-sync, a
    permissions problem, every metadata.json unreadable) used to pass the old
    os.path.isdir(bills_dir) check and go straight to run_govbot_coverage_check()
    with zero real bills indexed -- Tier 1's own diff logic (missing = public_ids
    - local_ids) then finds nothing "missing" against an empty public_ids and
    reports a clean PASS, which is worse than useless: a real gap would be
    silently invisible. The index is built here, once, specifically so "govbot
    has any bills to compare against at all" can gate the fallback decision
    before Tier 1 ever runs, not just "the directory exists."
    """
    ok, repo_path, detail = _ensure_govbot_repo(jurisdiction)
    if ok:
        govbot_session, local_sessions = _govbot_session_group(jurisdiction, session)
        govbot_index = build_govbot_bill_index(jurisdiction, govbot_session, repo_path)
        if govbot_index:
            print(f"  Source: govbot (govbot-data/{_govbot_slug(jurisdiction)}-legislation, {detail})")
            if GOVBOT_NOT_UPDATED in detail:
                report.record(WARN, f"{jurisdiction.upper()} {session}: govbot copy not updated before comparing",
                              detail)
            result = run_govbot_coverage_check(
                report, conn, jurisdiction, govbot_session, govbot_index,
                tier2_limit=tier2_limit, tier2_random=tier2_random,
                blast_radius_cache=blast_radius_cache, local_sessions=local_sessions,
            )
            result["source"] = "govbot"
            return result
        detail = f"repo synced but has no readable bill data for {govbot_session!r} yet"

    if not live_api_fallback:
        print(f"  Source: none (govbot cannot serve this check — {detail}; no live-API fallback)")
        report.record(FAIL, f"{jurisdiction.upper()} {session}: coverage check did not run (govbot)",
                      f"{detail}; not falling back to the public OpenStates API (pass --live-api-fallback "
                      "to compare against it on purpose)")
        return {"source": "none", "source_fallback_reason": detail, "govbot": 0, "local": 0}

    print(f"  Source: live API (fallback — {detail})")
    result = run_coverage_check(report, conn, jurisdiction, session, api_key,
                                 tier2_limit=tier2_limit, tier2_random=tier2_random,
                                 blast_radius_cache=blast_radius_cache)
    result["source"] = "live_api_fallback"
    result["source_fallback_reason"] = detail
    return result

# ── Comparison logic ──────────────────────────────────────────────────────────

def normalize(s):
    return (s or "").strip().lower()


def diff_voters(lv, rv):
    """Diff two paired vote events' per-voter votes[] lists (not just their aggregate
    counts[] tally) -- returns the (voter_name, option) tuples present on only one side
    as (local_only, live_only) sets. Pure/DB-free: this is the decisive check OPEN-26 and
    OPEN-28 both had to do by hand, diffing raw votes[] instead of just counts[]."""
    local_voters = {(v.get("voter_name"), v.get("option")) for v in (lv.get("votes") or [])}
    live_voters = {(v.get("voter_name"), v.get("option")) for v in (rv.get("votes") or [])}
    return local_voters - live_voters, live_voters - local_voters


def describe_voter_diff(local_only, live_only):
    """Format diff_voters()'s output into the specific "who and what" a tally mismatch
    hides behind its aggregate counts -- e.g. "Elizabeth B. Bennett-Parker (yes): local
    only" (the exact OPEN-26 finding). Multiple diffs are joined with "; ". A tally
    mismatch with no per-voter diff at all is itself informative (e.g. the same option
    labeled differently on each side) rather than a silent no-op, so it gets its own
    message instead of an empty string."""
    parts = [f"{name} ({option}): local only" for name, option in sorted(local_only)]
    parts += [f"{name} ({option}): live only" for name, option in sorted(live_only)]
    if not parts:
        return "no per-voter difference found (tally differs for another reason)"
    return "; ".join(parts)


def count_shared_date_signature(conn, jurisdiction_code, session, date, voter_signature,
                                 exclude_identifier, cache=None):
    """Given one bill's mismatched-vote date and its voter-diff signature (the
    (voter_name, option) tuples diff_voters() found), count how many OTHER local bills in
    the same jurisdiction/session share at least one of those same (voter_name, option)
    pairs on that date -- automates the full-corpus scan both OPEN-26 (266 bills) and
    OPEN-28 did by hand. Local-DB-only, matching AC #2's "checks other local bills"
    wording exactly -- costs zero live-API budget, unlike a live re-verification would.
    Reuses the same us/state: jurisdiction split already used by
    fetch_all_local_identifiers()/sample_local_bills_for_session() rather than adding a
    third copy of that branch. `cache`, if supplied, memoizes by
    (jurisdiction_code, session, date, frozenset(voter_signature)) so an identical
    signature repeating across many bills in one run (OPEN-26's was 266) queries once."""
    voter_signature = frozenset(voter_signature)
    if not voter_signature:
        # An empty IN (...) clause is invalid SQL, and an empty signature means the
        # tally differed for a reason other than a voter-presence diff -- nothing to size.
        return 0

    cache_key = (jurisdiction_code, session, date, voter_signature)
    if cache is not None and cache_key in cache:
        return cache[cache_key]

    cur = conn.cursor()
    if jurisdiction_code == "us":
        cur.execute("""
            SELECT COUNT(DISTINCT b.id) FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            JOIN opencivicdata_voteevent ve ON ve.bill_id = b.id
            JOIN opencivicdata_personvote pv ON pv.vote_event_id = ve.id
            WHERE j.id = 'ocd-jurisdiction/country:us/government' AND ls.identifier = %s
              AND LEFT(ve.start_date, 10) = %s
              AND (pv.voter_name, pv.option) IN %s
              AND b.identifier != %s
        """, (session, date, tuple(voter_signature), exclude_identifier))
    else:
        cur.execute("""
            SELECT COUNT(DISTINCT b.id) FROM opencivicdata_bill b
            JOIN opencivicdata_legislativesession ls ON b.legislative_session_id = ls.id
            JOIN opencivicdata_jurisdiction j ON ls.jurisdiction_id = j.id
            JOIN opencivicdata_voteevent ve ON ve.bill_id = b.id
            JOIN opencivicdata_personvote pv ON pv.vote_event_id = ve.id
            WHERE j.id LIKE ANY(%s) AND ls.identifier = %s
              AND LEFT(ve.start_date, 10) = %s
              AND (pv.voter_name, pv.option) IN %s
              AND b.identifier != %s
        """, (_jurisdiction_like_patterns(jurisdiction_code), session, date, tuple(voter_signature),
              exclude_identifier))

    count = cur.fetchone()[0]
    if cache is not None:
        cache[cache_key] = count
    return count


def _snap_live_vote_dates(local_votes, live_votes):
    """OPEN-1447: a live vote whose (date, chamber) holds no vote of ours, but whose chamber and tally equal a vote of
    ours dated ONE day off, takes that vote's date, so the two pair and are compared instead of being reported as
    "no shared vote date+chamber". Each of our votes is used once; the live record itself is not changed."""
    def key(v):
        return ((v.get("start_date") or "")[:10], (v.get("organization") or {}).get("classification") or "")
    local_keys = {key(v) for v in local_votes}
    used, out = set(), []
    for v in live_votes:
        if key(v) not in local_keys:
            tally = _vote_tally_nonzero(v)
            for i, lv in enumerate(local_votes):
                if (i not in used and tally and key(lv)[1] == key(v)[1] and _vote_tally_nonzero(lv) == tally
                        and _days_apart(lv.get("start_date"), v.get("start_date")) == 1):
                    used.add(i)
                    v = {**v, "start_date": lv.get("start_date")}
                    break
        out.append(v)
    return out


def _pair_votes_by_tally(local_votes, live_votes):
    """OPEN-1447: (pairs, left over local, left over live): votes of one day and chamber that none of the motion texts
    paired, paired on an equal tally (a zero count is no count) before the positional fallback guesses."""
    pairs, rest_live = [], list(live_votes)
    rest_local = []
    for lv in local_votes:
        tally = _vote_tally_nonzero(lv)
        match = next((rv for rv in rest_live if tally and _vote_tally_nonzero(rv) == tally), None)
        if match is None:
            rest_local.append(lv)
        else:
            rest_live.remove(match)
            pairs.append((lv, match))
    return pairs, rest_local, rest_live


def _sponsor_kind(sponsorship):
    """"primary" / "cosponsor" (api-v3 and govbot name the kind in `classification`, and flag `primary`); None when the
    record says neither, so it is always compared."""
    if sponsorship.get("classification"):
        return sponsorship["classification"].lower()
    if "primary" in sponsorship:
        return "primary" if sponsorship["primary"] else "cosponsor"
    return None


def compare_bills(report, local, live, label, conn=None, jurisdiction_code=None, session=None,
                   blast_radius_cache=None, shared_count_fn=None):
    """Diff local vs live bill on key fields.

    conn/jurisdiction_code/session/blast_radius_cache are optional and additive: when all
    three of conn/jurisdiction_code/session are supplied and a vote-tally mismatch has a
    non-empty per-voter diff, the same-date blast radius is sized via
    count_shared_date_signature() and folded into the existing WARN. Callers that omit
    them (or pass conn=None) get the per-voter diff detail with no blast-radius sizing --
    fully backward compatible with any caller that doesn't pass them.

    shared_count_fn (OPEN-958, api-v3 mode): `fn(date, signature, exclude_identifier) -> int`,
    used instead of the database query when there is no connection (see ApiBills.shared_date_count).
    """

    if local is None and live is None:
        report.record(SKIP, f"{label}: not found in either API")
        return
    if local is None:
        report.record(FAIL, f"{label}: missing from local api-v3")
        return
    if live is None:
        report.record(FAIL, f"{label}: missing from live API (may not exist upstream)")
        return
    if "_error" in local:
        report.record(FAIL, f"{label}: local API error", local["_error"])
        return
    if "_error" in live:
        report.record(FAIL, f"{label}: live API error", live["_error"])
        return

    # Title
    if normalize(local.get("title")) == normalize(live.get("title")):
        report.record(PASS, f"{label}: title matches")
    else:
        report.record(WARN, f"{label}: title differs",
                      f"local={repr(local.get('title','')[:40])} live={repr(live.get('title','')[:40])}")

    # Latest action
    la_local = normalize(local.get("latest_action_description") or "")
    la_live  = normalize(live.get("latest_action_description") or "")
    if la_local == la_live:
        report.record(PASS, f"{label}: latest_action matches")
    else:
        report.record(WARN, f"{label}: latest_action differs",
                      f"local={repr(la_local[:50])} live={repr(la_live[:50])}")

    # Vote event count
    # local > live is expected for UT/MI (we have fixes not yet merged upstream) and for FL
    # (openstates-scrapers PR #5 / _FLHouseWAFSource: upstream's un-patched scraper loses FL
    # House committee votes ~1hr into any long FL scrape, when flhouse.gov's WAF session
    # cookie expires — confirmed via direct DB + live-API diff 2026-08-05, OPEN-27; upstream
    # contribution: https://github.com/openstates/openstates-scrapers/pull/5751).
    # live > local means we're missing votes — that's the real problem.
    local_votes = local.get("votes") or []
    live_votes  = live.get("votes") or []

    # OPEN-169: compare vote events that actually carry a vote, not raw list length.
    # The live API returns placeholder vote events with no counts and no per-voter
    # rows -- an event that records only that a vote happened, with none of its
    # content. Counting those made us look behind on data we in fact hold: across
    # the six MA bills this check reported as "missing Senate votes", ALL 14 of
    # live's extra events were empty, and we held the real roll calls. That is a
    # defect in the comparison, not a gap in the data, and it made a clean MA run
    # impossible -- the gate could never be met however good the scraper got.
    #
    # Deliberately not filtering the LOCAL side by the same rule. An empty event on
    # our side is a real defect worth surfacing (see the MA House votes that
    # imported with correct tallies and zero voters), and the tally comparison below
    # is what catches it. Here we only stop crediting live for content it does not
    # have.
    def _carries_a_vote(v):
        return bool(v.get("counts")) or bool(v.get("votes"))

    live_substantive = [v for v in live_votes if _carries_a_vote(v)]
    live_empty = len(live_votes) - len(live_substantive)

    lv_count, rv_count = len(local_votes), len(live_substantive)
    if lv_count == rv_count:
        msg = f"{label}: vote event count matches ({lv_count})"
        if live_empty:
            msg += f" — ignoring {live_empty} empty live event(s)"
        report.record(PASS, msg)
    elif lv_count > rv_count:
        # We have more votes than upstream — likely our scraper fix is better
        report.record(WARN, f"{label}: local has MORE votes than live (our fix not merged?)",
                      f"local={lv_count} live={rv_count}"
                      + (f" (+{live_empty} empty live event(s) ignored)" if live_empty else ""))
    else:
        # Live has more real votes than us — we're behind
        report.record(FAIL, f"{label}: local is MISSING votes vs live",
                      f"local={lv_count} live={rv_count}"
                      + (f" (+{live_empty} empty live event(s) ignored)" if live_empty else ""))

    # Vote tallies — match same-day votes between local and live before
    # comparing counts. Comparing by list position (local_votes[0] vs
    # live_votes[0]) breaks down whenever the two sides order/paginate a
    # bill's vote events differently, which makes two unrelated roll calls
    # look like a tally mismatch.
    # Normalize to the calendar date (first 10 chars) rather than the full
    # start_date string — both sides return full ISO timestamps in practice,
    # but the two APIs aren't guaranteed to agree on time-of-day/timezone
    # formatting, and "same day" is the granularity that actually matters here.
    def vote_date(v):
        return (v.get("start_date") or "")[:10]

    # OPEN-169: pair on (date, CHAMBER), not date alone. Both chambers routinely
    # vote on the same bill on the same day, with near-identical motion text --
    # "Enacted", "Passed to be engrossed" -- so a date-only key happily compares a
    # Senate roll call against a House one and reports a 40-vs-148 "tally mismatch"
    # that is really two different votes.
    #
    # This was latent rather than new. It could not fire while MA held only Senate
    # votes: there was nothing on our side for a live House vote to be mispaired
    # with. Backfilling the House roll calls is what exposed it, and it accounted
    # for the bulk of the warnings on the first clean run.
    #
    # organization.classification ("lower"/"upper") is the authoritative field --
    # the same one that settled which chamber was actually missing. Falls back to
    # the empty string so a record without it still groups consistently on both
    # sides rather than silently dropping out of the comparison.
    def vote_chamber(v):
        return ((v.get("organization") or {}).get("classification") or "")

    def vote_key(v):
        return (vote_date(v), vote_chamber(v))

    live_substantive = _snap_live_vote_dates(local_votes, live_substantive)  # OPEN-1447: one day off, same tally
    local_by_date = defaultdict(list)
    for v in local_votes:
        local_by_date[vote_key(v)].append(v)
    # Pair against live's *substantive* events for the same reason the count
    # comparison above ignores them: an event with no counts and no voters has
    # nothing to compare a tally against. Left unfiltered, every live placeholder
    # produced two warnings that could never be acted on -- a "vote tally differs
    # ... live={}" against an empty dict, and a "vote count differs" for the
    # event-count gap the check had just decided to forgive. On MA that is not a
    # rounding error: live carries an empty `upper` placeholder on most of these
    # bills, and those warnings are the ones the readiness recommendation gets
    # read against.
    #
    # The local side stays unfiltered here, exactly as above -- an empty event of
    # ours is a real defect and this loop is what surfaces it, as a tally of {}
    # against live's real counts.
    live_by_date = defaultdict(list)
    for v in live_substantive:
        live_by_date[vote_key(v)].append(v)

    shared_dates = sorted(d for d in local_by_date if d in live_by_date)
    if local_votes and live_substantive and not shared_dates:
        report.record(WARN, f"{label}: no shared vote date+chamber to compare tallies against",
                      f"local={sorted('/'.join(k) for k in local_by_date)} "
                      f"live={sorted('/'.join(k) for k in live_by_date)}")

    def tally(v):
        # OPEN-1447: a missing count and a count of 0 are the same count
        return {c["option"]: c["value"] for c in (v.get("counts") or []) if c["value"]}

    for key in shared_dates:
        lvs, rvs = list(local_by_date[key]), list(live_by_date[key])
        # Unpack rather than carrying the tuple further: `date` stays a plain
        # date string, which is what count_shared_date_signature()'s SQL binds,
        # and the chamber only decorates the message. Keeping the tuple here
        # silently passed a record into `LEFT(ve.start_date, 10) = %s`.
        date, chamber = key
        where = f"{date}/{chamber}" if chamber else date

        # A single day can carry more than one vote (companion votes, committee
        # + floor, or a "vote-a-rama" of amendments all dated the same day) --
        # matching same-date votes by list position breaks down exactly the
        # same way full-list position did. motion_text (e.g. "Passed", "do pass
        # amended") identifies the actual roll call and survives reordering
        # even when identifier is blank on both sides, so pair on that first.
        lvs_by_motion = defaultdict(list)
        for v in lvs:
            lvs_by_motion[normalize(v.get("motion_text"))].append(v)
        rvs_by_motion = defaultdict(list)
        for v in rvs:
            rvs_by_motion[normalize(v.get("motion_text"))].append(v)

        pairs = []
        for motion in list(lvs_by_motion):
            if not motion or motion not in rvs_by_motion:
                continue
            lgroup, rgroup = lvs_by_motion.pop(motion), rvs_by_motion.pop(motion)
            pairs.extend(zip(lgroup, rgroup))
            # Uneven counts under the same motion_text fall through to the
            # positional fallback below rather than being silently dropped.
            lvs_by_motion[""].extend(lgroup[len(rgroup):])
            rvs_by_motion[""].extend(rgroup[len(lgroup):])

        # Whatever motion_text couldn't match on both sides (blank, or only
        # present on one side) falls back to positional pairing -- worse than
        # a motion_text match, but still better than dropping the comparison.
        remaining_local = [v for group in lvs_by_motion.values() for v in group]
        remaining_live = [v for group in rvs_by_motion.values() for v in group]
        tally_pairs, remaining_local, remaining_live = _pair_votes_by_tally(remaining_local, remaining_live)
        pairs.extend(tally_pairs)
        pairs.extend(zip(remaining_local, remaining_live))

        for lv, rv in pairs:
            lc, rc = tally(lv), tally(rv)
            if lc == rc:
                report.record(PASS, f"{label}: vote tally matches on {where} ({lc})")
            else:
                local_only, live_only = diff_voters(lv, rv)
                detail = f"local={lc} live={rc} | {describe_voter_diff(local_only, live_only)}"
                signature = local_only | live_only
                count_fn = shared_count_fn
                if count_fn is None and conn is not None and jurisdiction_code is not None \
                        and session is not None:
                    def count_fn(d, sig, exclude):
                        return count_shared_date_signature(
                            conn, jurisdiction_code, session, d, sig,
                            exclude_identifier=exclude, cache=blast_radius_cache)
                if signature and count_fn is not None:
                    shared_count = count_fn(date, signature, local.get("identifier"))
                    detail += (f" | {shared_count} other local bill(s) share this "
                               f"signature on {where}")
                report.record(WARN, f"{label}: vote tally differs on {where}", detail)
        if len(lvs) != len(rvs):
            report.record(WARN, f"{label}: vote count on {where} differs",
                          f"local={len(lvs)} live={len(rvs)}")

    # Sponsorship count (allow ±1 — upstream may have added one since our scrape)
    # OPEN-1447: only the sponsor kinds the other side lists are compared. govbot lists only the primary
    # sponsors of a Wisconsin bill (and of many New York and New Hampshire bills), where ours also holds the cosponsors.
    local_sponsors = local.get("sponsorships") or []
    live_sponsors = live.get("sponsorships") or []
    live_kinds = {_sponsor_kind(sp) for sp in live_sponsors} - {None}
    compared = ([sp for sp in local_sponsors if _sponsor_kind(sp) in live_kinds | {None}]
                if live_kinds else local_sponsors)
    left_out = len(local_sponsors) - len(compared)
    note = (f" ({left_out} of ours not compared: the other side lists only {'/'.join(sorted(live_kinds))})"
            if left_out else "")
    ls, rs = len(compared), len(live_sponsors)
    if left_out and live_kinds == {"primary"} and abs(len(local_sponsors) - rs) < abs(ls - rs):
        # OPEN-1447 (Delaware): govbot labels EVERY sponsor "primary" there, cosponsors included (12,492 of 12,492), so
        # "only the kinds govbot lists" left out our cosponsors and compared 2-8 primaries with its whole list of 8-31.
        # govbot lists ONLY the primaries in Wisconsin, New York and New Hampshire, where the first rule is the right
        # one. The labels cannot tell the two apart, so the sponsors are counted on the basis that comes closer to
        # govbot's list: our primaries alone (the rule above), or all of ours (this one), and the line says which.
        ls = len(local_sponsors)
        note = " (govbot labels every sponsor 'primary': compared all of our sponsors, cosponsors included)"
    if ls == rs:
        report.record(PASS, f"{label}: sponsorship count matches ({ls}){note}")
    elif abs(ls - rs) <= 1:
        report.record(WARN, f"{label}: sponsorship count off by 1",
                      f"local={ls} live={rs}{note}")
    else:
        report.record(FAIL, f"{label}: sponsorship count mismatch",
                      f"local={ls} live={rs}{note}")


def compare_people(report, local, live, label):
    if local is None and live is None:
        report.record(SKIP, f"{label}: not found in either API")
        return
    if local is None:
        report.record(FAIL, f"{label}: missing from local api-v3")
        return
    if live is None:
        report.record(FAIL, f"{label}: missing from live API")
        return
    if "_error" in local:
        report.record(FAIL, f"{label}: local error", local["_error"])
        return
    if "_error" in live:
        report.record(FAIL, f"{label}: live error", live["_error"])
        return

    # Name
    if normalize(local.get("name")) == normalize(live.get("name")):
        report.record(PASS, f"{label}: name matches ({local.get('name')})")
    else:
        report.record(WARN, f"{label}: name differs",
                      f"local={local.get('name')} live={live.get('name')}")

    # Current role
    lr = local.get("current_role") or {}
    rr = live.get("current_role") or {}
    if lr.get("org_classification") == rr.get("org_classification"):
        report.record(PASS, f"{label}: chamber matches ({lr.get('org_classification')})")
    else:
        report.record(FAIL, f"{label}: chamber mismatch",
                      f"local={lr.get('org_classification')} live={rr.get('org_classification')}")

    if str(lr.get("district")) == str(rr.get("district")):
        report.record(PASS, f"{label}: district matches ({lr.get('district')})")
    else:
        report.record(WARN, f"{label}: district differs",
                      f"local={lr.get('district')} live={rr.get('district')}")

# ── Coverage & completeness (PLAN-coverage-completeness-check.md) ─────────────

def run_coverage_check(report, conn, jurisdiction, session, api_key, tier2_limit=None,
                        tier2_random=False, blast_radius_cache=None):
    """
    Tier 1: full identifier-set diff (public vs local) for a jurisdiction+session --
    catches bills we never scraped at all, not just bills that differ once scraped.
    Tier 2: compare_bills() over every identifier present in BOTH sets, reusing the
    existing WARN/FAIL split (local>live votes = our unmerged fix; live>local = real gap).
    """
    if blast_radius_cache is None:
        blast_radius_cache = {}
    print(f"\n{'═'*60}")
    print(f"  COVERAGE CHECK: {jurisdiction.upper()} {session}")
    print(f"{'═'*60}")

    print("  Fetching full identifier set from live API (paginated)...")
    public_ids = fetch_all_public_identifiers(jurisdiction, session, api_key)
    local_ids = fetch_all_local_identifiers(conn, jurisdiction, session)

    missing = public_ids - local_ids   # THE headline number -- bills we don't have at all
    extra = local_ids - public_ids     # informational only, not a failure -- see plan §4
    both = public_ids & local_ids

    # Normalize away docket/bill-number duplication (DOCKET_PREFIX_MAP) before
    # deciding pass/fail -- a no-op for jurisdictions not in that map, so
    # real_missing == missing and docket_duplicate is empty there.
    split = split_missing_by_docket_prefix(missing, jurisdiction)
    real_missing = split["real"]
    docket_duplicate = split["docket_duplicate"]

    print(f"  live={len(public_ids)}  local={len(local_ids)}  "
          f"missing={len(missing)}  extra={len(extra)}  both={len(both)}")
    if docket_duplicate:
        print(f"  ...of which {len(docket_duplicate)} are docket-stage duplicates, "
              f"not a real gap (see PLAN-coverage-completeness-check.md §10) -- "
              f"real gap: {len(real_missing)}")
        print(f"  missing by prefix: {breakdown_by_prefix(missing)}")

    if real_missing:
        report.record(FAIL, f"{jurisdiction.upper()} {session}: Tier 1 coverage — "
                             f"{len(real_missing)} bills exist live but not locally at all")
    else:
        report.record(PASS, f"{jurisdiction.upper()} {session}: Tier 1 coverage — "
                             f"no missing bills ({len(local_ids)} local == {len(public_ids)} live)")
    if docket_duplicate:
        report.record(WARN, f"{jurisdiction.upper()} {session}: {len(docket_duplicate)} "
                             f"docket-stage duplicates in the raw diff, not a real gap "
                             f"(see PLAN-coverage-completeness-check.md §10)")
    if extra:
        report.record(WARN, f"{jurisdiction.upper()} {session}: {len(extra)} bills local-only "
                             f"(not automatically a failure -- see plan §4)")

    # Tier 2: sub-record completeness on every bill present in both sets.
    # tier2_limit caps API usage for a first manual run; omit for a full sweep.
    # tier2_random samples that many bills at random instead of taking the first N
    # (sorted) -- first-N skews toward low-numbered, early-filed bills every time.
    tier2_ids = sorted(both)
    if tier2_limit:
        if tier2_random:
            tier2_ids = sorted(random.sample(tier2_ids, min(tier2_limit, len(tier2_ids))))
        else:
            tier2_ids = tier2_ids[:tier2_limit]
    print(f"  Running Tier 2 sub-record checks on {len(tier2_ids)} of {len(both)} "
          f"bills present in both...")
    for i, identifier in enumerate(tier2_ids):
        label = f"{jurisdiction.upper()} {identifier} ({session})"
        local = fetch_bill(LOCAL_API, LOCAL_KEY, jurisdiction, session, identifier)
        live = fetch_bill(LIVE_API, api_key, jurisdiction, session, identifier)
        compare_bills(report, local, live, label,
                      conn=conn, jurisdiction_code=jurisdiction, session=session,
                      blast_radius_cache=blast_radius_cache)
        if i % 25 == 0:
            print(f"    ...{i}/{len(tier2_ids)}")
        time.sleep(0.5)  # stay under the live API's 2 req/sec limit

    return {
        "live": len(public_ids), "local": len(local_ids),
        "missing": sorted(missing), "extra": sorted(extra),
        "missing_real": sorted(real_missing),
        "missing_docket_duplicate": sorted(docket_duplicate),
        "missing_by_prefix": breakdown_by_prefix(missing),
        "tier2_checked": len(tier2_ids),
    }


def run_tier2_only_check(report, conn, jurisdiction, session, api_key, tier2_limit=None,
                          tier2_random=False, blast_radius_cache=None):
    """Tier 2 sub-record completeness, standalone -- no Tier 1 identifier diff first.
    Samples bills straight from the local DB (sample_local_bills_for_session) instead of
    from Tier 1's public/local overlap, so this never pages through live's full bill list.
    A locally-sampled bill that turns out not to exist live at all still produces a normal
    compare_bills() finding ("missing from live API") rather than being silently excluded --
    that's a real, useful signal here, just not one this mode set out looking for."""
    if blast_radius_cache is None:
        blast_radius_cache = {}

    print(f"\n{'═'*60}")
    print(f"  TIER 2 (standalone): {jurisdiction.upper()} {session}")
    print(f"{'═'*60}")

    tier2_ids = sample_local_bills_for_session(conn, jurisdiction, session,
                                                limit=tier2_limit, random_order=tier2_random)
    print(f"  Checking {len(tier2_ids)} bills sampled directly from the local DB "
          f"({'random' if tier2_random else 'identifier order'})...")
    for i, identifier in enumerate(tier2_ids):
        label = f"{jurisdiction.upper()} {identifier} ({session})"
        local = fetch_bill(LOCAL_API, LOCAL_KEY, jurisdiction, session, identifier)
        live = fetch_bill(LIVE_API, api_key, jurisdiction, session, identifier)
        compare_bills(report, local, live, label,
                      conn=conn, jurisdiction_code=jurisdiction, session=session,
                      blast_radius_cache=blast_radius_cache)
        if i % 25 == 0:
            print(f"    ...{i}/{len(tier2_ids)}")
        time.sleep(0.5)  # stay under the live API's 2 req/sec limit

    return {"tier2_checked": len(tier2_ids)}


def run_bill_ids_check(report, conn, jurisdiction, session, identifiers, api_key,
                        blast_radius_cache=None):
    """Local-vs-live compare_bills() for an explicit, caller-supplied list of bill
    identifiers (OPEN-67) -- e.g. spot-checking specific bills a downstream consumer
    flagged, rather than Tier 2's random/sorted sample of everything in a session.
    Only ever proves CURRENT correctness: the local DB only has data from whenever
    this jurisdiction was first scraped here (confirmed for UT: 2026-06-14 onward),
    so this can't reconstruct a historical bug window that predates local coverage --
    it's a snapshot check, not a time-travel diff."""
    if blast_radius_cache is None:
        blast_radius_cache = {}

    print(f"\n{'═'*60}")
    print(f"  BILL-IDS CHECK: {jurisdiction.upper()} {session} ({len(identifiers)} bills)")
    print(f"{'═'*60}")

    for identifier in identifiers:
        label = f"{jurisdiction.upper()} {identifier} ({session})"
        local = fetch_bill(LOCAL_API, LOCAL_KEY, jurisdiction, session, identifier)
        live = fetch_bill(LIVE_API, api_key, jurisdiction, session, identifier)
        compare_bills(report, local, live, label,
                      conn=conn, jurisdiction_code=jurisdiction, session=session,
                      blast_radius_cache=blast_radius_cache)

        # OPEN-67: compare_bills() above only diffs local vs live -- it never checks
        # whether a vote's own motion_text agrees with the chamber it's recorded
        # under. Run that invariant check against both sources independently.
        for source_label, source in ((f"{label} local", local), (f"{label} live", live)):
            if not source or "_error" in source:
                continue
            for vote in (source.get("votes") or []):
                verdict = motion_text_chamber_mismatch(vote)
                if verdict is None:
                    continue
                motion = vote.get("motion_text")
                if verdict:
                    report.record(PASS, f"{source_label}: chamber matches motion text "
                                         f"({motion!r})")
                else:
                    chamber = (vote.get("organization") or {}).get("classification")
                    report.record(FAIL, f"{source_label}: chamber SWAPPED vs motion text",
                                  f"motion_text={motion!r} recorded_chamber={chamber!r}")

        time.sleep(0.5)  # stay under the live API's 2 req/sec limit

    return {"checked": len(identifiers)}

# ── Stage 3 structural gates (OPEN-445) ──────────────────────────────────────────
#
# Tier 1/Tier 2 above compare COUNTS (bill identifiers, vote-event counts, sponsorship counts)
# against the live API -- NC passed 2,338/2,338 bills and 1,081/1,081 Tier 2 checks while every
# vote and sponsorship was unresolved, because a count gate can't see an unresolved reference, a
# cross-session key collision, or missing structural fields. These four gates close that blind
# spot. All four are read-only queries over whatever is already imported for the jurisdiction --
# no live API call, no OPENSTATES_API_KEY needed -- so they run both under --coverage (Stage 3's
# existing gate) and standalone under --structural (see main()).

# Both ceilings below are derived from a real --structural sweep of all 9 tracked jurisdictions
# against the production-mirrored DB, run 2026-10-30 -- see
# notes/OPEN-445-stage3-structural-gates-floors-20261030.md for the full per-state table and
# method. NC is the ticket's test subject, excluded from deriving its own bar. Two jurisdictions
# that sweep measured -- VA and MA -- exceed the ceiling below on attribution resolution; they are
# NOT folded into deriving it (the same reasoning that excludes NC: a state with a real, unticketed
# gap is a finding this gate should surface, not evidence the bar is wrong). See the notes file for
# both.
#
# Measured unresolved share, votes | sponsorships (9 tracked jurisdictions, 2026-10-30):
#   us 4.30%|4.62%  fl 1.04%|2.68%  wa 0.39%|3.09%  va 7.79%|9.66% (**)  mi 0.97%|0.01%
#   ut 0.00%|2.54%  az 0.37%|0.01%  ma 16.06%|1.55% (**)  nc 0.85%|3.44% (OPEN-233/234, test subject)
#   (**) exceeds the ceiling below -- newly-discovered, not yet ticketed as of this sweep.

# Gate 1 (attribution resolution): a CEILING on the UNRESOLVED share, not a floor on the resolved
# share -- named _CEILING to avoid the floor/ceiling ambiguity the ticket's own "floor" wording
# left open (an unresolved-share gate needs a maximum, not a minimum). 0.047 is the measured
# maximum among the 6 jurisdictions not flagged above (us's 4.62% sponsorship rate), rounded up to
# the next thousandth for a stable constant -- no further margin added. Matches the 95%-resolved
# convention already on record (notes/nc-tier2-250-bill-baseline-sweep-20260831.md: "both
# resolution rates now clear the plan's 95% sign-off bar").
ATTRIBUTION_UNRESOLVED_CEILING = 0.047

# Gate 3 (version stage coverage): a CEILING on the share of bill versions with NO stage
# (note_stage() == STAGE_UNKNOWN). NC's own number here is NOW 250/6,191 (4.0%) -- OPEN-366 (the
# 3,800/6,191 the ticket cites) has since shipped; 3,800/6,191 is what Stage 3 would have measured
# before that fix, not what it measures today. 0.055 is the measured maximum among the 8 OTHER
# tracked jurisdictions (mi's 5.49%), rounded up to the next thousandth -- no further margin added.
#
# Measured no-stage share (9 tracked jurisdictions, 2026-10-30):
#   us 2.59%  fl 0.00%  wa 0.00%  va 0.15%  mi 5.49%  ut 0.02%  az 0.84%  ma 0.00%  nc 4.04% (test subject)
VERSION_STAGE_UNKNOWN_CEILING = 0.055


def run_people_loaded_gate(report, conn, jurisdiction_code):
    """OPEN-445 Gate 4 (people loaded first): people for this jurisdiction must be > 0 in the
    target database. Binary -- no threshold to calibrate.

    This is the Stage 3 RE-ASSERTION of the exact invariant verify-jurisdiction's gate H already
    enforces before the first import (OPEN-446): NC's root cause was that its legislators were
    never loaded before the first import, and nothing re-checked that fact afterward. Reuses
    qa_primitives.count_people_loaded() rather than a second copy of the query, so the two
    checkpoints can't drift apart.

    The AC's second checkpoint ("again... before routing") has no entry point in THIS repo --
    jurisdiction routing is ddp-broker-py's concern (BROKER-302), a separate repo. This gate is
    the "again" re-check within ddp-open-states' own pipeline stage; the literal pre-routing
    checkpoint in the broker is out of reach here and is flagged, not silently dropped (see
    RUNBOOK.md's Stage 3 structural gates section)."""
    return _record_people_loaded(report, jurisdiction_code, count_people_loaded(conn, jurisdiction_code))


def _record_people_loaded(report, jurisdiction_code, count):
    """The gate's verdict, shared by the database mode above and the api-v3 mode (OPEN-958)."""
    label = f"{jurisdiction_code.upper()}: people loaded"
    if count == 0:
        report.record(FAIL, label,
                      f"0 people loaded for {jurisdiction_code} -- run "
                      f"`os-people to-database {jurisdiction_code}` before importing "
                      "(votes and sponsorships would import unresolved)")
    else:
        report.record(PASS, label, f"{count} people loaded")
    return count


def run_vote_key_uniqueness_gate(report, conn, jurisdiction_code):
    """OPEN-445 Gate 2 (unique vote keys): for a jurisdiction with more than one session that has
    votes, every VoteEvent.dedupe_key must be unique across sessions and bills -- the importer
    matches a keyed vote on the key alone (PRIMITIVES.md, OPEN-252/397), so a repeated key means
    either two different votes were silently collapsed into one row, or a future import with a
    fresh row for either one will fail. Binary -- no threshold to calibrate.

    Same rule as verify-jurisdiction's gate I / compare_vote_keys() (OPEN-397), run here over the
    full imported dataset instead of a bounded dry-scrape sample -- Stage 0's sample can miss a
    collision Stage 3's full-dataset check will always catch."""
    collisions, n_sessions = find_db_vote_key_collisions(conn, jurisdiction_code)
    keyed, total = count_db_votes_with_dedupe_key(conn, jurisdiction_code)
    return _record_vote_key_uniqueness(report, jurisdiction_code, collisions, n_sessions, (keyed, total))


def _govbot_event_identity_key(raw, bill_folder):
    """(key, derived) for one govbot vote event (OPEN-1547). The key is the event's own `dedupe_key` when the
    state's scraper set one (a roll-call page address, a vote id). When it has none the key is derived from what the
    source gives: bill folder, chamber, start date, motion text, result and the yes/no counts (`derived` True). A
    derived key names a bill, so two sessions can only collide on it when the same bill number repeats the same vote
    on the same day in the same words; it cannot tell two same-day, same-tally votes on one bill apart (Alaska)."""
    key = raw.get("dedupe_key")
    if key:
        return str(key), False
    counts = {c.get("option"): c.get("value") for c in raw.get("counts") or [] if isinstance(c, dict)}
    chamber = _parse_govbot_ref(raw.get("organization")).get("classification") or ""
    return ("derived", bill_folder, chamber, str(raw.get("start_date") or "")[:10], str(raw.get("motion_text") or ""),
            str(raw.get("result") or ""), counts.get("yes"), counts.get("no")), True


def govbot_vote_key_collisions(jurisdiction_code):
    """OPEN-1547: the unique-vote-key rule over govbot's vote records for EVERY session govbot holds for the state.
    Read-only on the local clone, no network, nothing in govbot's data is written (it never calls
    _ensure_govbot_repo, which fetches). Same rule as find_db_vote_key_collisions(): an identity key may belong to
    only one (session, bill) pair. govbot rescrapes write the same vote again under the same session and bill, which
    is one pair, so they are not collisions.

    Returns None when govbot has no vote events for the state (no clone, no sessions folder, or no vote lines),
    else {"collisions": {key: [(session, bill), ...]}, "sessions": sessions with votes, "events": N, "keyed": N,
    "derived": N, "unreadable": files that could not be read (the gate then FAILs: an incomplete scan is not a pass)}."""
    root = os.path.join(_govbot_repo_path(jurisdiction_code), "country:us",
                        f"state:{_govbot_slug(jurisdiction_code)}", "sessions")
    if not os.path.isdir(root):
        return None
    where, sessions = {}, set()
    events = keyed = unreadable = 0
    for session in sorted(os.listdir(root)):
        bills_dir = os.path.join(root, session, "bills")
        if not os.path.isdir(bills_dir):
            continue
        for bill in sorted(os.listdir(bills_dir)):
            path = os.path.join(bills_dir, bill, "vote_event_logs.jsonl")
            if not os.path.isfile(path):
                continue
            try:
                with open(path, encoding="utf-8") as f:
                    lines = f.read().splitlines()
            except (OSError, UnicodeDecodeError):
                unreadable += 1  # a partial scan must never read as a pass
                continue
            for line in lines:
                try:
                    raw = json.loads(line).get("vote_event")
                except (json.JSONDecodeError, AttributeError):
                    continue
                if not isinstance(raw, dict):
                    continue
                key, derived = _govbot_event_identity_key(raw, bill)
                events += 1
                keyed += not derived
                sessions.add(session)
                where.setdefault(key, set()).add((session, bill))
    if not events and not unreadable:
        return None
    return {"unreadable": unreadable, "collisions": {k: sorted(w) for k, w in where.items() if len(w) > 1}, "sessions": len(sessions),
            "events": events, "keyed": keyed, "derived": events - keyed}


def _record_govbot_vote_key_uniqueness(report, jurisdiction_code, why):
    """OPEN-1547: the gate's answer from govbot's votes when the stored votes cannot give one (`why` says what was
    missing there). NOT RUN only when govbot has no vote data for the state."""
    label = f"{jurisdiction_code.upper()}: unique vote keys"
    found = govbot_vote_key_collisions(jurisdiction_code)
    if found is None:
        report.record(NOT_RUN, label, f"NOT RUN: {why}, and govbot has no vote data for {jurisdiction_code} "
                                      "(no local clone or no vote events)")
        return
    if found["unreadable"]:
        report.record(FAIL, label, f"govbot: {found['unreadable']} vote log file(s) could not be read, so the scan is "
                                   f"incomplete ({found['events']} events read); fix the clone and re-run")
        return
    how = f"{found['events']} govbot vote events in {found['sessions']} session(s)"
    if found["derived"]:
        how += (f"; {found['derived']} have no dedupe_key, so their key is bill + chamber + date + motion + result "
                "+ yes/no counts (derived)")
    cols = found["collisions"]
    if cols:
        # A repeat here is in govbot's own files, the fallback source, not in what we store: the gate only warns and
        # names the files (a repeat in our stored votes is the FAIL in _record_vote_key_uniqueness).
        examples = "; ".join(
            f"{str(k)[:100]!r} in " + " and ".join(f"sessions/{s}/bills/{b}/vote_event_logs.jsonl" for s, b in w[:3])
            for k, w in sorted(cols.items(), key=str)[:2])
        report.record(WARN, label, f"govbot (fallback source, not our stored votes): {len(cols)} key(s) repeat across "
                                   f"sessions/bills ({how}): {examples}")
    else:
        report.record(PASS, label, f"govbot: no key repeats across sessions/bills ({how}); stored votes: {why}")


def _record_vote_key_uniqueness(report, jurisdiction_code, collisions, n_sessions, key_counts=None):
    """The gate's verdict, shared by the database mode above and the api-v3 mode (OPEN-958).
    key_counts is (votes with a dedupe_key, all votes) in database mode. OPEN-1081: a state that has votes but none
    carries a key was never checked, so that is NOT RUN (not verified), not the quiet "nothing to collide with"."""
    label = f"{jurisdiction_code.upper()}: unique vote keys"
    if key_counts is not None and key_counts[1] > 0 and key_counts[0] == 0:
        _record_govbot_vote_key_uniqueness(
            report, jurisdiction_code, f"0 of {key_counts[1]} stored votes carry a dedupe_key (a dedupe_key from the "
            "source's own vote identity in that state's scraper would let the stored votes be checked, like OPEN-965)")
        return collisions
    if n_sessions <= 1:
        _record_govbot_vote_key_uniqueness(
            report, jurisdiction_code, f"only {n_sessions} stored session(s) with votes, nothing to collide with")
        return collisions
    if collisions:
        examples = "; ".join(
            f"{key!r} on {where}" for key, where in sorted(collisions.items())[:10]
        )
        report.record(FAIL, label,
                      f"{len(collisions)} dedupe_key(s) repeat across sessions/bills "
                      f"({n_sessions} sessions with votes): {examples}")
    else:
        report.record(PASS, label,
                      f"no dedupe_key repeats across {n_sessions} sessions with votes")
    return collisions


def run_version_stage_coverage_gate(report, conn, jurisdiction_code):
    """OPEN-445 Gate 3 (version stage coverage): what share of this jurisdiction's bill versions
    have no classifiable stage. Imports note_stage()/STAGE_UNKNOWN from openstates-core's
    version_ordering module (OPEN-34/OPEN-366-audited) rather than reimplementing stage
    classification a second time -- "no stage" means exactly what api-v3's bill-detail endpoint
    and text_extract.py already mean by it, nothing else.

    0 bill versions is reported not-applicable (SKIP), never a vacuous pass or a ZeroDivisionError.

    A paper whose saved document the recompute flagged not-a-version (`ddp_bill_version_document.
    is_bill_version` false, OPEN-492; the same test api-v3 uses, OPEN-422: any flagged document)
    has no stage by design, so it is left out of the count and reported in the detail (OPEN-1293).
    A version with no document row, or an undecided (null) flag, still counts."""
    from openstates.utils import version_ordering
    from openstates.utils.version_ordering import note_stage, STAGE_UNKNOWN

    # OPEN-1380 / OPEN-1407: every state is classified with core's state-aware `version_stage(name, note, text)`, which is
    # `note_stage(note)` plus the state's own rules: a state that reads the stored page text (core's `_DOCUMENT_RANKS`,
    # OPEN-1361: South Carolina's dated printings) is given each version's text (only such a state's text is fetched), and a
    # note-only state is given text=None (Tennessee's "Current Version" is a current-text stage, core OPEN-1407; every other
    # note-only state reads exactly what `note_stage` says). A core without the hook (no `version_stage`) falls back to the
    # note alone.
    version_stage = getattr(version_ordering, "version_stage", None)
    reads_text = getattr(version_ordering, "_DOCUMENT_RANKS", None) or {}

    cur = conn.cursor()
    cur.execute(
        """
        SELECT v.note,
               EXISTS (SELECT 1 FROM ddp_bill_version_document d
                       WHERE d.bill_id = v.bill_id AND d.version_note = v.note
                         AND d.is_bill_version IS FALSE) AS not_a_version,
               j.name,
               CASE WHEN j.name = ANY(%s) THEN
                 (SELECT d.raw_text FROM ddp_bill_version_document d
                  WHERE d.bill_id = v.bill_id AND d.version_note = v.note AND d.raw_text IS NOT NULL
                  ORDER BY d.id LIMIT 1) END AS text
        FROM opencivicdata_billversion v
        JOIN opencivicdata_bill b ON b.id = v.bill_id
        JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
        JOIN opencivicdata_jurisdiction j ON j.id = ls.jurisdiction_id
        WHERE ls.jurisdiction_id = %s
        """,
        (list(reads_text) if version_stage is not None else [], _ocd_id(jurisdiction_code)),
    )
    rows = cur.fetchall()
    kept = [r for r in rows if not r[1]]
    excluded = len(rows) - len(kept)
    if version_stage is not None and kept:
        name = kept[0][2]
        texts = [(note, text) for note, _, _, text in kept]
        return _record_version_stage_coverage(
            report, jurisdiction_code, texts,
            lambda pair: version_stage(name, pair[0], pair[1]), STAGE_UNKNOWN, excluded=excluded)
    notes = [r[0] for r in kept]
    return _record_version_stage_coverage(report, jurisdiction_code, notes, note_stage, STAGE_UNKNOWN,
                                          excluded=excluded)


def _record_version_stage_coverage(report, jurisdiction_code, notes, note_stage, stage_unknown, excluded=0):
    """The gate's verdict over a list of version notes, shared by the database mode above and the
    api-v3 mode (OPEN-958). The classifier is passed in so the api-v3 mode can hand it the core it
    has checked (see load_stage_rules()) instead of whichever core the interpreter finds first.
    `excluded` is how many papers flagged not-a-version the caller already left out of `notes`
    (database mode only; api-v3 does not return the flag); it is only reported."""
    label = f"{jurisdiction_code.upper()}: version stage coverage"
    total = len(notes)
    excluded_note = f"; {excluded} flagged not-a-version excluded" if excluded else ""
    if total == 0:
        report.record(SKIP, label, f"no bill versions for this jurisdiction{excluded_note}")
        return {"total": 0, "no_stage": 0}

    no_stage = sum(1 for note in notes if note_stage(note)[0] == stage_unknown)
    share = no_stage / total
    detail = f"{no_stage}/{total} versions have no stage ({share:.1%}){excluded_note}"
    if share > VERSION_STAGE_UNKNOWN_CEILING:
        report.record(FAIL, label,
                      f"{detail}, exceeds the {VERSION_STAGE_UNKNOWN_CEILING:.1%} ceiling")
    else:
        report.record(PASS, label, detail)
    return {"total": total, "no_stage": no_stage}


def run_attribution_resolution_gate(report, conn, jurisdiction_code):
    """OPEN-445 Gate 1 (attribution resolution): what share of this jurisdiction's imported vote
    rows and person-sponsorships resolved to a person, not just a name. A voter_name with a NULL
    voter_id counts as unresolved, which is exactly the NC failure mode (every vote and
    sponsorship resolved to nobody because legislators were never loaded).

    Reported SEPARATELY for votes and sponsorships (qa_primitives.attribution_resolution_rates())
    -- they have different denominators and different known-exception tickets (OPEN-233/234 only
    ever affected NC's votes, not its sponsorships), so a single blended rate would obscure which
    side actually has a problem. Each side with 0 rows is reported not-applicable (SKIP).

    OPEN-261 ("Add a probe/QA gate for unresolved voter attribution") named this exact gap first
    and remains open with no implementation anywhere in this repo as of this ticket -- this gate
    calls qa_primitives.attribution_resolution_rates(), the one real implementation, so OPEN-261
    can adopt it rather than duplicate it."""
    return _record_attribution_resolution(report, jurisdiction_code,
                                           attribution_resolution_rates(conn, jurisdiction_code))


def _record_attribution_resolution(report, jurisdiction_code, rates):
    """The gate's verdict, shared by the database mode above and the api-v3 mode (OPEN-958)."""
    results = {}
    for kind in ("votes", "sponsorships"):
        total = rates[kind]["total"]
        unresolved = rates[kind]["unresolved"]
        label = f"{jurisdiction_code.upper()}: attribution resolution ({kind})"
        if total == 0:
            report.record(SKIP, label, f"no {kind} for this jurisdiction")
            results[kind] = {"total": 0, "unresolved": 0}
            continue
        share = unresolved / total
        detail = f"{unresolved}/{total} unresolved ({share:.1%})"
        if share > ATTRIBUTION_UNRESOLVED_CEILING:
            report.record(FAIL, label,
                          f"{detail}, exceeds the {ATTRIBUTION_UNRESOLVED_CEILING:.1%} ceiling")
        else:
            report.record(PASS, label, detail)
        results[kind] = {"total": total, "unresolved": unresolved}
    return results


def run_structural_gates(report, conn, jurisdiction_code):
    """Runs all four OPEN-445 Stage 3 gates against jurisdiction_code, writing into the same
    Report object Tier 1/Tier 2 already use -- a FAIL here blocks Stage 3 through the exact same
    Report/exit-code contract (report.summary() -> False -> non-zero exit) those checks already
    use, so no new blocking mechanism is needed. Deliberately does NOT short-circuit: every gate
    always runs and reports, even if an earlier one failed, so a single run surfaces every
    applicable problem at once instead of stopping at the first one (NC's 2026-09-01 state fails
    multiple gates simultaneously, and all of them should be visible in one report)."""
    print(f"\n{'─'*60}")
    print(f"  STRUCTURAL GATES (OPEN-445)")
    print(f"{'─'*60}")
    run_people_loaded_gate(report, conn, jurisdiction_code)
    run_vote_key_uniqueness_gate(report, conn, jurisdiction_code)
    run_version_stage_coverage_gate(report, conn, jurisdiction_code)
    run_attribution_resolution_gate(report, conn, jurisdiction_code)
    print_unlabelled_failed_votes_advisory(conn, jurisdiction_code)


def print_unlabelled_failed_votes_advisory(conn, jurisdiction_code):
    """OPEN-1342, ADVISORY: failed whole-chamber votes with no passage label, grouped by wording, for a person
    to judge once per pattern. A warning section only: it prints, it records nothing in the Report, so the
    pass/fail tally and the exit code are exactly what the four gates above made them (a failure of the query
    itself prints one line and is not a gate failure). The list is qa_primitives.unlabelled_failed_votes_summary(),
    the same one verify-jurisdiction's probe report prints. Labels nothing, writes nothing."""
    print(f"\n{'─'*60}")
    print(f"  WARNING (advisory, OPEN-1342): failed whole-chamber votes with no passage label")
    print(f"{'─'*60}")
    try:
        lines = unlabelled_failed_votes_lines(unlabelled_failed_votes_summary(conn, jurisdiction_code))
    except Exception as e:  # advisory: never the reason a run fails
        try:
            conn.rollback()
        except Exception:
            pass
        lines = [f"could not be listed ({type(e).__name__})"]
    for line in lines:
        print(f"  {line}")


def print_structural_gate_recommendation(report, jurisdiction_code):
    """If any Stage 3 structural gate failed, print a recommendation naming what to do --
    mirrors verify-jurisdiction's render_report() Recommendation section, the only existing
    precedent in this repo for this shape (probe fails -> a human/agent files a ticket -> the
    state's fix-cycle work happens at Stage 1). No Jira client exists anywhere in this repo, and
    none is added here: this prints guidance for a human/agent to act on, the same as
    verify-jurisdiction's own "File templated tickets per RUNBOOK.md §5 Stage 1" text.

    Deliberately does NOT write to jurisdictions.yaml's `status` field -- that enum has no Stage-1
    value (only live/probing/paused), and a script silently flipping it could overwrite a
    deliberate human override (NC's `status: live`, OPEN-417)."""
    failed_labels = [label for symbol, label, _ in report.checks if symbol == FAIL]
    if not failed_labels:
        return
    print(f"\n{'─'*60}")
    print("  RECOMMENDATION")
    print(f"{'─'*60}")
    print(f"  {jurisdiction_code.upper()} failed {len(failed_labels)} Stage 3 structural gate(s):")
    for label in failed_labels:
        print(f"    - {label}")
    print(f"  File a `quality-regression`-labeled ticket per RUNBOOK.md's Stage 3 structural "
          f"gates section and route {jurisdiction_code}'s fix-cycle work back through the Stage "
          "1 convention (see RUNBOOK.md §5 Stage 1, same as verify-jurisdiction's own gate "
          "failures) -- this script does not file the ticket or change jurisdictions.yaml itself.")

# ── api-v3 mode (OPEN-958) ────────────────────────────────────────────────────
#
# `--api-url` runs the Stage 3 structural gates and the govbot coverage check from api-v3 reads
# alone: HTTP GETs, no database login (Ramon 2026-11-28: "use the api-v3 instead of trying to
# manipulate the database directly"). One paged /bills crawl (include=versions,votes,
# sponsorships,actions; api-v3 caps a page at 20 bills when it carries includes) feeds every gate
# and the coverage comparison, and the people gate reads /people. The verdict code is the
# database mode's own (_record_* above), so the ceilings and the output lines are the same.
#
# The one thing api-v3 does not hand over is the version-stage CLASSIFICATION: it returns the
# notes, and this script classifies them. That must be done by the same openstates-core rules
# api-v3 runs (OPEN-579), or the figure is wrong in the unlucky direction: on 2026-11-28 the dev
# venv's core (~280 commits behind main, no per-state note rules) read 25.5% (KY), 8.4% (NV) and
# 40.3% (HI) of versions as having no stage, where core's main reads 0 / 0 / 1 of 2,561 / 262 /
# 10,703. load_stage_rules() therefore refuses to classify with a core it cannot show is at or
# past the commit api-v3 runs.
API_PAGE_SIZE = 20  # api-v3's cap on /bills when it carries includes
API_BILL_INCLUDES = ["versions", "votes", "sponsorships", "actions"]
_FULL_SHA = re.compile(r"[0-9a-f]{40}")


class ApiError(Exception):
    """An api-v3 read failed, or returned something this mode cannot use. Never a pass."""


class CoreMismatch(Exception):
    """The openstates-core on hand cannot be shown to be the one api-v3 runs."""


def api_key():
    """The key for api-v3: QUALITY_CHECK_API_KEY if set, else the documented local dev key
    (RUNBOOK.md). Never printed; errors go through _redact()."""
    return os.environ.get("QUALITY_CHECK_API_KEY") or LOCAL_KEY


def _core_commit_of(core_root):
    """The commit a core directory is at: its DDP_CORE_COMMIT record (the same file the scrapers
    image's Dockerfile writes, so an unpacked `git archive` can carry one), else a git checkout's
    HEAD. None when it can say neither."""
    record = os.path.join(core_root, "DDP_CORE_COMMIT")
    if os.path.isfile(record):
        with open(record) as f:
            text = f.read().strip()
        return text if _FULL_SHA.fullmatch(text) else None
    ok, out = _run_git(["rev-parse", "HEAD"], cwd=core_root, timeout=30)
    return out if ok and _FULL_SHA.fullmatch(out) else None


def load_stage_rules(core_root, core_commit):
    """Import note_stage()/STAGE_UNKNOWN/version_stage() from the openstates-core at `core_root`, after showing it
    is the core api-v3 runs (`core_commit`, the live scrapers image's core: `check-core-pin-drift.py
    --print-image-core`, since api-v3 is built at that commit, OPEN-586) or a descendant of it.
    Raises CoreMismatch otherwise; never falls back to whatever core the interpreter finds first.
    """
    if not core_root or not core_commit:
        raise CoreMismatch("--api-url needs --openstates-core-root DIR and --core-commit SHA: the "
                           "version-stage rules must come from the core api-v3 runs, not from "
                           "whichever openstates this interpreter happens to find")
    if not _FULL_SHA.fullmatch(core_commit):
        raise CoreMismatch(f"--core-commit must be a full 40-character commit, got {core_commit!r}")
    if not os.path.isdir(os.path.join(core_root, "openstates")):
        raise CoreMismatch(f"{core_root} has no openstates/ package")
    have = _core_commit_of(core_root)
    if have is None:
        raise CoreMismatch(f"cannot tell which commit {core_root} is at (no DDP_CORE_COMMIT file and "
                           "not a git checkout); write the commit into DDP_CORE_COMMIT there")
    if have != core_commit:
        ok, _ = _run_git(["merge-base", "--is-ancestor", core_commit, have], cwd=core_root, timeout=30)
        if not ok:
            raise CoreMismatch(f"core at {core_root} is {have[:12]}, which is not at or after the "
                               f"{core_commit[:12]} api-v3 runs (or cannot be compared: no git "
                               "history there); use a core checkout at or past that commit")
    # A git checkout with edits is not the commit it says it is (an unpacked export has no git of its own).
    ok_top, top = _run_git(["rev-parse", "--show-toplevel"], cwd=core_root, timeout=30)
    if ok_top and os.path.realpath(top) == os.path.realpath(core_root):
        ok, dirty = _run_git(["status", "--porcelain", "--", "openstates"], cwd=core_root, timeout=30)
        if not ok:
            raise CoreMismatch(f"cannot tell whether {core_root} has uncommitted changes: {dirty}")
        if dirty:
            raise CoreMismatch(f"{core_root} has uncommitted changes under openstates/; use a clean checkout")
    root = os.path.realpath(core_root)
    sys.path.insert(0, root)
    import openstates
    loaded = os.path.realpath(os.path.dirname(os.path.dirname(openstates.__file__)))
    if loaded != root:
        raise CoreMismatch(f"openstates was already loaded from {loaded}, not {root}")
    from openstates.utils import version_ordering
    # OPEN-1407: the state-aware reader too (None on a core without it: the note alone is then all there is).
    return version_ordering.note_stage, version_ordering.STAGE_UNKNOWN, getattr(version_ordering, "version_stage", None)


class ApiBills:
    """One jurisdiction's bills as api-v3 serves them, crawled once and shared by every gate and
    by the coverage comparison. All reads are HTTP GETs."""

    def __init__(self, base_url, key, jurisdiction_code):
        self.base_url = base_url.rstrip("/")
        self.key = key
        self.code = jurisdiction_code
        self.jurisdiction = _ocd_id(jurisdiction_code)
        self._bills = None
        self._by_key = None
        self._date_index = {}

    def _get(self, path, params):
        try:
            r = _get_with_retry(f"{self.base_url}{path}", dict(params, apikey=self.key), timeout=180)
            return r.json()
        except Exception as e:
            raise ApiError(f"GET {path} failed: {_redact(str(e))}")

    def people_count(self):
        """Current legislators api-v3 serves for the jurisdiction (the database mode counts people
        with any membership, so this can read lower, never higher, for the same data)."""
        d = self._get("/people", {"jurisdiction": self.jurisdiction, "per_page": 1})
        try:
            return d["pagination"]["total_items"]
        except (KeyError, TypeError):
            raise ApiError("GET /people: response has no pagination.total_items")

    def bills(self):
        if self._bills is None:
            bills, page = [], 1
            while True:
                d = self._get("/bills", {"jurisdiction": self.jurisdiction, "include": API_BILL_INCLUDES,
                                         "per_page": API_PAGE_SIZE, "page": page})
                try:
                    bills.extend(d["results"])
                    last = page >= d["pagination"]["max_page"]
                except (KeyError, TypeError):
                    raise ApiError("GET /bills: response has no results/pagination.max_page")
                if last:
                    break
                page += 1
            self._bills = bills
            self._by_key = {(b["session"], b["identifier"]): b for b in bills}
        return self._bills

    def identifiers(self, session):
        self.bills()
        return {b["identifier"] for b in self._bills if b["session"] == session}

    def bill(self, session, identifier):
        self.bills()
        return self._by_key.get((session, identifier))

    def shared_date_count(self, session):
        """Returns fn(date, signature, exclude_identifier) -> how many OTHER bills of this session
        have a vote on `date` by any of the (voter_name, option) pairs in `signature`: the crawl's
        version of count_shared_date_signature()."""
        def count(date, signature, exclude_identifier):
            if (session, date) not in self._date_index:
                idx = []
                for b in self.bills():
                    if b["session"] != session:
                        continue
                    pairs = {(pv.get("voter_name"), pv.get("option"))
                             for ve in b.get("votes") or [] if (ve.get("start_date") or "")[:10] == date
                             for pv in ve.get("votes") or []}
                    idx.append((b["identifier"], pairs))
                self._date_index[(session, date)] = idx
            signature = set(signature)
            return sum(1 for ident, pairs in self._date_index[(session, date)]
                       if ident != exclude_identifier and pairs & signature)
        return count


def api_vote_key_collisions(bills):
    """(collisions, n_sessions_with_votes) from the crawl's vote events' `dedupe_key`, the same
    rule as find_db_vote_key_collisions(). None unless EVERY vote event carries the field (a
    response with some events missing it would be a check of a subset): the gate then says so and
    never passes silently."""
    events = [(b, ve) for b in bills for ve in b.get("votes") or []]
    if events and not all("dedupe_key" in ve for _, ve in events):
        return None
    seen, sessions = {}, set()
    for b, ve in events:
        key = ve.get("dedupe_key")
        if key is None:
            continue
        sessions.add(b["session"])
        seen.setdefault(key, set()).add((b["session"], b["identifier"]))
    return {k: sorted(w) for k, w in seen.items() if len(w) > 1}, len(sessions)


def api_attribution_rates(bills):
    """Same shape as qa_primitives.attribution_resolution_rates(), counted from the crawl: a vote
    row is unresolved when `voter` is null, a person-sponsorship when `person` is null. Only votes
    and sponsorships on bills (the crawl's reach); a vote event with no bill is not seen."""
    vt = vu = st = su = 0
    for b in bills:
        for ve in b.get("votes") or []:
            for pv in ve.get("votes") or []:
                vt += 1
                vu += pv.get("voter") is None
        for sp in b.get("sponsorships") or []:
            if sp.get("entity_type") == "person":
                st += 1
                su += sp.get("person") is None
    return {"votes": {"total": vt, "unresolved": vu},
            "sponsorships": {"total": st, "unresolved": su}}


def run_structural_gates_api(report, api, jurisdiction_code, stage_rules):
    """run_structural_gates() over api-v3 reads. Same four gates, same ceilings, same labels; every
    gate always runs. `stage_rules` is load_stage_rules()'s (note_stage, STAGE_UNKNOWN, version_stage)."""
    print(f"\n{'─'*60}")
    print(f"  STRUCTURAL GATES (OPEN-445, via api-v3 {api.base_url})")
    print(f"{'─'*60}")
    _record_people_loaded(report, jurisdiction_code, api.people_count())
    bills = api.bills()
    keys = api_vote_key_collisions(bills)
    if keys is None:
        _record_govbot_vote_key_uniqueness(
            report, jurisdiction_code, "api-v3 does not return dedupe_key on every vote event")
    else:
        _record_vote_key_uniqueness(report, jurisdiction_code, *keys)
    note_stage, stage_unknown, version_stage = stage_rules
    notes = [v["note"] for b in bills for v in b.get("versions") or []]
    # OPEN-1407: read through core's state-aware `version_stage` with the jurisdiction's name from the bills' own
    # `jurisdiction.name` (api-v3 sends no page text, so text=None: the note-only path, as in database mode).
    name = next((b["jurisdiction"]["name"] for b in bills if (b.get("jurisdiction") or {}).get("name")), None)
    if version_stage is not None and name:
        _record_version_stage_coverage(report, jurisdiction_code, notes, lambda note: version_stage(name, note),
                                       stage_unknown)
    else:
        _record_version_stage_coverage(report, jurisdiction_code, notes, note_stage, stage_unknown)
    _record_attribution_resolution(report, jurisdiction_code, api_attribution_rates(bills))


def run_coverage_check_api(report, api, jurisdiction, session, tier2_limit=None, tier2_random=False):
    """--coverage over api-v3: the govbot comparison with our side read from the crawl. There is no
    live-API fallback in this mode (that path needs the database), so a missing govbot clone is a
    SKIP that says so."""
    ok, repo_path, detail = _ensure_govbot_repo(jurisdiction)
    govbot_session, local_sessions = _govbot_session_group(jurisdiction, session)
    index = build_govbot_bill_index(jurisdiction, govbot_session, repo_path) if ok else None
    if not index:
        report.record(SKIP, f"{jurisdiction.upper()} {session}: coverage check",
                      f"no govbot data for {govbot_session!r} ({detail}); the live-API fallback needs "
                      "the database, so --api-url cannot run it")
        return {"source": "none"}
    print(f"  Source: govbot (govbot-data/{_govbot_slug(jurisdiction)}-legislation, {detail})")
    if GOVBOT_NOT_UPDATED in detail:
        report.record(WARN, f"{jurisdiction.upper()} {session}: govbot copy not updated before comparing", detail)
    result = run_govbot_coverage_check(report, None, jurisdiction, govbot_session, index,
                                       tier2_limit=tier2_limit, tier2_random=tier2_random,
                                       blast_radius_cache={}, local_sessions=local_sessions,
                                       api_bills=api)
    result["source"] = "govbot"
    return result


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--bills",        type=int, default=5,
                        help="Bills to sample per jurisdiction (default: 5)")
    parser.add_argument("--people",       type=int, default=3,
                        help="People to sample per jurisdiction (default: 3)")
    parser.add_argument("--jurisdiction", type=str, default=None,
                        help="Limit to one jurisdiction code (e.g. fl)")
    parser.add_argument("--no-people",    action="store_true",
                        help="Skip people checks")
    parser.add_argument("--coverage", nargs=2, metavar=("JURISDICTION", "SESSION"),
                        help="Run a Tier 1+2 coverage/completeness check instead of the "
                             "default sample-based check (PLAN-coverage-completeness-check.md). "
                             "OPEN-289: sources every bill from that jurisdiction's govbot-data "
                             "git clone by default (cloned/updated automatically to "
                             "$GOVBOT_DATA_DIR, no live-API rate limit) -- falls back to the "
                             "live API's own 250-bill-style sample only if govbot doesn't have "
                             "that jurisdiction/session available.")
    parser.add_argument("--tier2", nargs=2, metavar=("JURISDICTION", "SESSION"),
                        help="Run Tier 2 sub-record completeness standalone, with no Tier 1 "
                             "identifier diff first -- samples bills directly from the local "
                             "DB instead of from Tier 1's public/local overlap, so it never "
                             "pages through live's full bill list. Use --coverage instead if "
                             "you also want Tier 1's coverage numbers.")
    parser.add_argument("--tier2-limit", type=int, default=None,
                        help="Cap Tier 2 sub-record checks to N bills (with --coverage: N "
                             "present in both APIs; with --tier2: N sampled from the local DB; "
                             "omit either for a full sweep). Takes the first N in sorted order "
                             "by default -- combine with --tier2-random to randomly sample N "
                             "instead.")
    parser.add_argument("--tier2-random",  action="store_true",
                        help="With --tier2-limit, randomly sample that many bills instead of "
                             "taking the first N in sorted order (only with --coverage or "
                             "--tier2)")
    parser.add_argument("--bill-ids", nargs=3, metavar=("JURISDICTION", "SESSION", "IDS"),
                        help="Local-vs-live compare_bills() for an explicit comma-separated "
                             "list of bill identifiers instead of a sample, e.g. "
                             "--bill-ids ut 2026 'HB392,HB223,SB189'. Only proves current "
                             "correctness -- can't reconstruct a bug window that predates "
                             "this jurisdiction's local scrape history.")
    parser.add_argument("--structural", type=str, metavar="JURISDICTION",
                        help="OPEN-445: run only the four Stage 3 structural gates (people "
                             "loaded, unique vote keys, version stage coverage, attribution "
                             "resolution) against this jurisdiction -- DB-only, no "
                             "OPENSTATES_API_KEY/live API/govbot dependency. Cheap enough to "
                             "sweep every tracked jurisdiction repeatedly when calibrating "
                             "thresholds. Use --coverage instead for the full Tier 1+2+structural "
                             "Stage 3 report.")
    parser.add_argument("--live-api-fallback", action="store_true",
                        help="OPEN-1447: with --coverage, when govbot cannot serve the session (no repo, "
                             "no session, no readable bills) compare against the public OpenStates API "
                             "instead of stopping with a FAIL. Off by default: a session govbot does not "
                             "hold (Virginia 2026) must not read like a result of ours.")
    parser.add_argument("--api-url", nargs="?", const=LOCAL_API, default=None, metavar="URL",
                        help="OPEN-958: with --structural or --coverage, read OUR side through "
                             "api-v3 (HTTP GETs only, default http://localhost:8002, key from "
                             "QUALITY_CHECK_API_KEY or the documented local dev key) instead of "
                             "the database -- no database login. Needs --openstates-core-root and "
                             "--core-commit: version stages are classified here, by the core "
                             "api-v3 runs. The vote-key gate needs api-v3 to return dedupe_key on "
                             "vote events and otherwise says 'not available through api-v3'. "
                             "--coverage has no live-API fallback in this mode (govbot only).")
    parser.add_argument("--openstates-core-root", metavar="DIR", default=None,
                        help="With --api-url: the openstates-core to classify version notes with "
                             "(a git checkout, or an unpacked `git archive` with a DDP_CORE_COMMIT "
                             "file).")
    parser.add_argument("--core-commit", metavar="SHA", default=None,
                        help="With --api-url: the 40-character core commit api-v3 runs "
                             "(`check-core-pin-drift.py --print-image-core`). The core in "
                             "--openstates-core-root must be at or after it, or the run stops.")
    args = parser.parse_args()

    if args.api_url is not None and not (args.structural or args.coverage):
        parser.error("--api-url applies to --structural and --coverage only")
    if args.api_url is None and (args.openstates_core_root or args.core_commit):
        parser.error("--openstates-core-root/--core-commit apply to --api-url only")

    # --structural never calls the live API, so it's the one mode that doesn't need a key;
    # --api-url neither (govbot is its only comparison source).
    if not LIVE_KEY and not args.structural and args.api_url is None:
        print("ERROR: set OPENSTATES_API_KEY to your live v3.openstates.org API key")
        sys.exit(1)

    if args.api_url is not None:
        jurisdiction = args.structural or args.coverage[0]
        try:
            stage_rules = load_stage_rules(args.openstates_core_root, args.core_commit)
        except CoreMismatch as e:
            print(f"ERROR: {e}")
            sys.exit(2)
        api = ApiBills(args.api_url, api_key(), jurisdiction)
        report = Report()
        try:
            if args.coverage:
                os.makedirs("logs/quality-check", exist_ok=True)
                log_path = f"logs/quality-check/{jurisdiction}_{args.coverage[1]}_api.log"
                with open(log_path, "w") as logf:
                    tee = Tee(sys.stdout, logf)
                    old_stdout, sys.stdout = sys.stdout, tee
                    try:
                        coverage_result = run_coverage_check_api(
                            report, api, jurisdiction, args.coverage[1],
                            tier2_limit=args.tier2_limit, tier2_random=args.tier2_random)
                        run_structural_gates_api(report, api, jurisdiction, stage_rules)
                        ok = report.summary()
                        print(f"  source: {coverage_result['source']} (api-v3 {api.base_url})")
                        print_structural_gate_recommendation(report, jurisdiction)
                    finally:
                        sys.stdout = old_stdout
                print(f"\n  (full output also written to {log_path})")
            else:
                run_structural_gates_api(report, api, jurisdiction, stage_rules)
                ok = report.summary()
                print_structural_gate_recommendation(report, jurisdiction)
        except ApiError as e:
            print(f"ERROR: {e}")
            sys.exit(2)
        sys.exit(0 if ok else 1)

    if args.structural:
        jurisdiction = args.structural
        report = Report()
        conn = psycopg2.connect(DB_URL)
        try:
            run_structural_gates(report, conn, jurisdiction)
        finally:
            conn.close()
        ok = report.summary()
        print_structural_gate_recommendation(report, jurisdiction)
        sys.exit(0 if ok else 1)

    if args.coverage:
        jurisdiction, session = args.coverage
        os.makedirs("logs/quality-check", exist_ok=True)
        log_path = f"logs/quality-check/{jurisdiction}_{session}.log"
        with open(log_path, "w") as logf:
            tee = Tee(sys.stdout, logf)
            old_stdout, sys.stdout = sys.stdout, tee
            try:
                report = Report()
                conn = psycopg2.connect(DB_URL)
                coverage_result = run_coverage_check_with_fallback(
                    report, conn, jurisdiction, session, LIVE_KEY,
                    tier2_limit=args.tier2_limit,
                    tier2_random=args.tier2_random,
                    blast_radius_cache={}, live_api_fallback=args.live_api_fallback)
                run_structural_gates(report, conn, jurisdiction)
                conn.close()
                ok = report.summary()
                print(f"  source: {coverage_result['source']}"
                      + (f" ({coverage_result['source_fallback_reason']})"
                         if coverage_result.get("source_fallback_reason") else ""))
                print_structural_gate_recommendation(report, jurisdiction)
            finally:
                sys.stdout = old_stdout
        print(f"\n  (full output also written to {log_path})")
        sys.exit(0 if ok else 1)

    if args.tier2:
        jurisdiction, session = args.tier2
        os.makedirs("logs/quality-check", exist_ok=True)
        log_path = f"logs/quality-check/{jurisdiction}_{session}_tier2only.log"
        with open(log_path, "w") as logf:
            tee = Tee(sys.stdout, logf)
            old_stdout, sys.stdout = sys.stdout, tee
            try:
                report = Report()
                conn = psycopg2.connect(DB_URL)
                run_tier2_only_check(report, conn, jurisdiction, session, LIVE_KEY,
                                      tier2_limit=args.tier2_limit,
                                      tier2_random=args.tier2_random,
                                      blast_radius_cache={})
                conn.close()
                ok = report.summary()
            finally:
                sys.stdout = old_stdout
        print(f"\n  (full output also written to {log_path})")
        sys.exit(0 if ok else 1)

    if args.bill_ids:
        jurisdiction, session, raw_ids = args.bill_ids
        identifiers = parse_bill_ids(raw_ids)
        os.makedirs("logs/quality-check", exist_ok=True)
        log_path = f"logs/quality-check/{jurisdiction}_{session}_bill-ids.log"
        with open(log_path, "w") as logf:
            tee = Tee(sys.stdout, logf)
            old_stdout, sys.stdout = sys.stdout, tee
            try:
                report = Report()
                conn = psycopg2.connect(DB_URL)
                run_bill_ids_check(report, conn, jurisdiction, session, identifiers, LIVE_KEY,
                                    blast_radius_cache={})
                conn.close()
                ok = report.summary()
            finally:
                sys.stdout = old_stdout
        print(f"\n  (full output also written to {log_path})")
        sys.exit(0 if ok else 1)

    jurisdictions = [args.jurisdiction] if args.jurisdiction else JURISDICTIONS
    # Add US if not limiting to a specific jurisdiction
    include_us = not args.jurisdiction or args.jurisdiction == "us"

    report = Report()
    conn = psycopg2.connect(DB_URL)
    blast_radius_cache = {}

    # ── Bills ──────────────────────────────────────────────────────────────
    print(f"\n{'═'*60}")
    print(f"  BILL CHECKS  ({args.bills} per jurisdiction)")
    print(f"{'═'*60}")

    for jcode in jurisdictions:
        rows = sample_bills(conn, jcode, args.bills)
        if not rows:
            print(f"\n  [{jcode.upper()}] no bills in local DB — skipping")
            continue
        print(f"\n  [{jcode.upper()}]")
        for identifier, session, jid in rows:
            label = f"{jcode.upper()} {identifier} ({session})"
            local = fetch_bill(LOCAL_API, LOCAL_KEY, jid, session, identifier)
            live  = fetch_bill(LIVE_API,  LIVE_KEY,  jid, session, identifier)
            compare_bills(report, local, live, label,
                          conn=conn, jurisdiction_code=jcode, session=session,
                          blast_radius_cache=blast_radius_cache)

    if include_us:
        rows = sample_bills_us(conn, args.bills)
        if rows:
            print(f"\n  [US]")
            for identifier, session, jid in rows:
                label = f"US {identifier} ({session})"
                local = fetch_bill(LOCAL_API, LOCAL_KEY, jid, session, identifier)
                live  = fetch_bill(LIVE_API,  LIVE_KEY,  jid, session, identifier)
                compare_bills(report, local, live, label,
                              conn=conn, jurisdiction_code="us", session=session,
                              blast_radius_cache=blast_radius_cache)

    # ── People ─────────────────────────────────────────────────────────────
    if not args.no_people:
        print(f"\n{'═'*60}")
        print(f"  PEOPLE CHECKS  ({args.people} per jurisdiction)")
        print(f"{'═'*60}")

        for jcode in jurisdictions:
            rows = sample_people(conn, jcode, args.people)
            if not rows:
                print(f"\n  [{jcode.upper()}] no people in local DB — skipping")
                continue
            print(f"\n  [{jcode.upper()}]")
            for person_id, name in rows:
                label = f"{jcode.upper()} {name}"
                local = fetch_person(LOCAL_API, LOCAL_KEY, person_id)
                live  = fetch_person(LIVE_API,  LIVE_KEY,  person_id)
                compare_people(report, local, live, label)

    conn.close()

    # ── Rate limit estimate ────────────────────────────────────────────────
    n_jur = len(jurisdictions) + (1 if include_us else 0)
    total_reqs = n_jur * args.bills + (0 if args.no_people else n_jur * args.people)
    print(f"\n  (used ~{total_reqs * 2} API requests: {total_reqs} local + {total_reqs} live)")

    ok = report.summary()
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
