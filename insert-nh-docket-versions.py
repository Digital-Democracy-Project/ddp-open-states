#!/usr/bin/env python3
"""
OPEN-1734 / OPEN-1030: insert the missing bill-version rows of New Hampshire's 2026 bills that have no text, from the
docket pages the probe already saved. HELD: it runs only on Ramon's own go, by the prod agent.

232 NH 2026 bills have no version rows at all (the scraper's carry-over fallback missed the live docket layout until
openstates-scrapers #644). This reads each SAVED docket page (it fetches nothing: no network, no site), takes the version
links out with the scraper's own parser (`NHBillScraper.scrape_versions_from_docket`, imported, with a stand-in `get` that
returns the saved bytes and refuses any other address), and adds `opencivicdata_billversion` and
`opencivicdata_billversionlink` rows for a bill that has NO version. It never deletes and never updates a version or any
other table, and a bill that already has a version is skipped, so a second run inserts nothing. Turning the new links into
stored documents is the archiver's job, a separate go (it reads the legislature's site).

A bill is found by (New Hampshire, session, LSR) from the page's own address (`bill_docket.aspx?lsr=..&sy=..`), never by
file name; nine of the 232 share an LSR with a bill of another session, so the session is always part of the key.

Saved pages: a directory with a `summary.json` (a list, or {"pages": [...]}) of {"file", "url", optional "status",
"redirected_to"} like the probe's own summary; only listed files are read. The real saved pages are on prod (the probe's
output), so the prod agent runs the dry run there, or sends the files for a dry run on the Mac replica first.
Without a `summary.json` (the probe's tarballs hold none) the pages are the files named like the probe's own: versions mode
`page_bill-status-legacy-bs2016-bill-docket-aspx-lsr-NNNN-sy-YYYY-sortoption-txtsessionyear-YYYY.html`, sponsors mode
`page_bill-status-legacy-bs2016-bill-status-aspx-lsr-NNNN-sy-YYYY-sortoption-txtsessionyear-YYYY-\
txtbillnumber-HB-201036.html` (the bill number is the last part: `HB 1036`; a status page's `<title>` must also name the
bill, "HB1036 (2026)"), in `--pages`
or in its `_probe/nh/bill-pages` folder (an extracted probe tarball). The LSR and the year come from the file name, the
address is rebuilt from them, and every such page must also name its own bill ("Official Docket of HB54") as the bill the
database holds for that LSR, or it is REFUSED: a file name alone never identifies a page. Only the scraper's own address
shape is read: any other .html file name is reported as not read.

Dry run (default; read-only session, nothing written) prints one line per bill and a total:
    NH 2026 HB 54 (LSR 0010): would insert 2 versions with 4 links
    would insert N versions with M links for K bills; B bills with no link; R pages not read; X bills skipped (already have versions)
A real run prints the same with "inserted". Read-back (printed at the end, run it on the replica after it syncs):
bills with no versions 232 -> B; versions +N; every other bill unchanged. See READBACK_SQL.

SPONSORS MODE (`--mode sponsors`, OPEN-1030; the same tool, the same safeties): adds the missing `opencivicdata_billsponsorship`
rows of NH 2026 bills whose stored sponsors are fewer than the legacy status page's (a former member the roster file lacks:
Vose, Oppel, St. Clair, Hartnett, Murray, Haskins). `--pages DIR` holds SAVED status pages (a probe's output, the address the
scraper reads: `bill_status/legacy/bs2016/bill_status.aspx?lsr=..&sy=..&txtsessionyear=..&txtbillnumber=..`); the tool fetches
nothing, so the human pace and the stop at the first 403/429/captcha are the probe's. The names and the prime flag come from
the scraper's own `NHBillScraper.name_sponsors_from_status_page` (imported, saved bytes through a stand-in `get`). A name is
matched to a person as core's `resolve_person` does for a bare name (name, other name or family name, a seat in the state's
legislature in the session window, one person or the one with a current role); a name that matches no one, or several, is
REPORTED and skipped, never inserted bare. Only a missing row is inserted: a person the bill already lists (by person or by
first+last name) is never touched, and a primary is added only to a bill that has no primary. Never updates or deletes.
Cap/count/database/way-back rules are the versions mode's: `--expect-bills K --expect-rows N` instead of the version counts;
way-back files: sponsorships.csv, bill_updated_at.csv, undo.sql (delete those sponsorship ids).

Usage:
    python3 insert-nh-docket-versions.py --state NH --pages DIR [--session 2026] [--scrapers DIR]         # dry run
    python3 insert-nh-docket-versions.py --state NH --pages DIR --commit --max-bills K --expect-bills K \\
        --expect-versions N --expect-links M --confirm-db DBNAME --list WAYBACK_DIR [--bump-updated-at]
    python3 insert-nh-docket-versions.py --state NH --mode sponsors --pages DIR                      # dry run
    python3 insert-nh-docket-versions.py --state NH --mode sponsors --pages DIR --commit --max-bills K --expect-bills K \\
        --expect-rows N --confirm-db DBNAME --list WAYBACK_DIR [--bump-updated-at]

--commit needs the explicit state, a cap (--max-bills: only the first K bills by LSR are written; trial a few first),
the exact counts the dry run printed, and the database name the run prints. Everything is one transaction; any count that
differs aborts with nothing written. The way-back directory (versions.csv, links.csv, bill_updated_at.csv, undo.sql:
delete the links, then the versions, and with --bump-updated-at the UPDATEs that put `updated_at` back) takes its name only after the commit.
"""
import argparse
import csv
import json
import logging
import os
import re
import sys
import types
import uuid
from urllib.parse import parse_qs, urlparse

import psycopg2
import psycopg2.extras

HERE = os.path.dirname(os.path.abspath(__file__))

DATABASE_URL = os.getenv("DATABASE_URL")
DB_CONFIG = {
    "host": os.getenv("OPENSTATES_DB_HOST", "localhost"),
    "port": int(os.getenv("OPENSTATES_DB_PORT", "5433")),
    "dbname": os.getenv("OPENSTATES_DB_NAME", "openstates"),
    "user": os.getenv("OPENSTATES_DB_USER", "openstates"),
    "password": os.getenv("OPENSTATES_DB_PASSWORD", "openstates_dev"),
}

STATES = {"NH": "ocd-jurisdiction/country:us/state:nh/government"}
NOTE_MAX, URL_MAX, VERSIONS_MAX = 300, 2000, 20  # column limits, and a sanity cap (existing NH bills average 2)
MEDIA_TYPES = {"text/html", "application/pdf"}
HOST = "gc.nh.gov"
STATUS_PAGE = "bill_status.aspx"

# Every 2026 bill of the state with its LSR (the extras key) and how many versions it has now.
BILLS_SQL = """
    SELECT b.id, b.identifier, b.extras->>'LSR' AS lsr,
           (SELECT count(*) FROM opencivicdata_billversion v WHERE v.bill_id = b.id) AS versions
    FROM opencivicdata_bill b
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = %s AND s.identifier = %s
"""

# Inside the transaction: lock the chosen bills, then (a second statement, so it takes a fresh snapshot: under READ
# COMMITTED a wait on a row lock does not re-check a NOT EXISTS when only a child row was added) of those, the ones that
# still have no version.
LOCK_SQL = "SELECT b.id FROM opencivicdata_bill b WHERE b.id = ANY(%s) FOR UPDATE"
RECHECK_SQL = """
    SELECT b.id FROM opencivicdata_bill b
    WHERE b.id = ANY(%s)
      AND NOT EXISTS (SELECT 1 FROM opencivicdata_billversion v WHERE v.bill_id = b.id)
"""
OLD_TS_SQL = "SELECT id, updated_at FROM opencivicdata_bill WHERE id = ANY(%s)"
INSERT_VERSION_SQL = (
    "INSERT INTO opencivicdata_billversion (id, note, date, classification, extras, bill_id) "
    "VALUES (%s, %s, '', '', '{}', %s)"
)
INSERT_LINK_SQL = (
    "INSERT INTO opencivicdata_billversionlink (id, media_type, url, version_id) VALUES (%s, %s, %s, %s)"
)
COUNT_SQL = "SELECT count(*) FROM opencivicdata_billversion WHERE bill_id = ANY(%s)"
BUMP_SQL = "UPDATE opencivicdata_bill SET updated_at = clock_timestamp() WHERE id = ANY(%s)"
READBACK_SQL = (
    "SELECT count(*) FILTER (WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_billversion v WHERE v.bill_id = b.id)) "
    "AS bills_without_versions, (SELECT count(*) FROM opencivicdata_billversion v JOIN opencivicdata_bill b2 "
    "ON b2.id = v.bill_id JOIN opencivicdata_legislativesession s2 ON s2.id = b2.legislative_session_id "
    "WHERE s2.jurisdiction_id = '{jur}' AND s2.identifier = '{session}') AS versions "
    "FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
    "WHERE s.jurisdiction_id = '{jur}' AND s.identifier = '{session}'"
)


class Refused(Exception):
    """A saved page that cannot be used: reported, never silently skipped."""


def load_scraper(scrapers_dir, mode="versions"):
    """The scraper's own NH class, from a scrapers checkout that has the live-layout docket fix (#644); for the sponsors
    mode, the one that has `name_sponsors_from_status_page` (OPEN-1030)."""
    path = os.path.join(scrapers_dir, "scrapers")
    bills_py = os.path.join(path, "nh", "bills.py")
    if not os.path.exists(bills_py):
        sys.exit(f"aborted, nothing written: {bills_py} not found (--scrapers names an openstates-scrapers checkout)")
    if "docket-table" not in open(bills_py).read():
        sys.exit("aborted, nothing written: that scrapers checkout does not read the live docket layout (#644)")
    if mode == "sponsors" and "def name_sponsors_from_status_page" not in open(bills_py).read():
        sys.exit("aborted, nothing written: that scrapers checkout has no status-page sponsor reader (OPEN-1030)")
    sys.path.insert(0, path)
    try:
        from nh.bills import NHBillScraper
    except ModuleNotFoundError as err:
        if err.name != "feedparser":
            sys.exit(f"aborted, nothing written: the scrapers checkout needs the Python module {err.name!r}, "
                     "which is not installed here")
        # feedparser is imported at the top of nh/bills.py but used only by the RSS listing (`scrape_from_web`), never by
        # the docket or status-page parsers this tool calls: a placeholder that fails loudly on any use lets them load.
        placeholder = types.ModuleType("feedparser")

        def unavailable(name):
            raise ImportError("feedparser is not installed: this tool reads saved pages and never runs the RSS listing")

        placeholder.__getattr__ = unavailable
        sys.modules["feedparser"] = placeholder
        from nh.bills import NHBillScraper
    needed = "name_sponsors_from_status_page" if mode == "sponsors" else "scrape_versions_from_docket"
    if not hasattr(NHBillScraper, needed) or not hasattr(NHBillScraper, "docket_url"):
        sys.exit(f"aborted, nothing written: the scrapers checkout's NHBillScraper has no {needed} (needs #644 / OPEN-1030)")
    return NHBillScraper


def page_key(url, session, page="bill_docket.aspx"):
    """The LSR of a docket (or, with page="bill_status.aspx", a status page) address; refuses anything that is not that
    session's page of that kind."""
    parsed = urlparse(url)
    q = parse_qs(parsed.query)
    if parsed.netloc != HOST or not parsed.path.lower().endswith(page):
        raise Refused(f"not a {page} address: {url}")
    lsr, sy, txt = (q.get(k, [""])[0] for k in ("lsr", "sy", "txtsessionyear"))
    if not re.fullmatch(r"\d{4}", lsr):
        raise Refused(f"LSR is not four digits: {lsr!r}")
    if not (sy == txt == session):
        raise Refused(f"page year sy={sy!r} txtsessionyear={txt!r}, expected {session}")
    return lsr


PAGE_DIR_IN_PROBE = os.path.join("_probe", "nh", "bill-pages")
PROBE_PAGE_NAME = re.compile(r"page_bill-status-legacy-bs2016-bill-docket-aspx-lsr-(\d{4})-sy-(\d{4})-sortoption-"
                             r"txtsessionyear-(\d{4})\.html")


def resolve_pages_dir(pages_dir):
    """`--pages` as given, or its `_probe/nh/bill-pages` folder when it is an extracted probe tarball."""
    inner = os.path.join(pages_dir, PAGE_DIR_IN_PROBE)
    return inner if os.path.isdir(inner) and not os.path.exists(os.path.join(pages_dir, "summary.json")) else pages_dir


def has_summary(pages_dir):
    return os.path.exists(os.path.join(pages_dir, "summary.json"))


STATUS_PAGE_NAME = re.compile(r"page_bill-status-legacy-bs2016-bill-status-aspx-lsr-(\d{4})-sy-(\d{4})-sortoption-"
                              r"txtsessionyear-(\d{4})-txtbillnumber-([A-Z]+)-20(\d+)\.html")  # "-20" is the encoded space


def entries_from_file_names(pages_dir, mode="versions"):
    """Without a summary.json: one entry per probe-named page of the mode's kind. The address is rebuilt from the name (a
    status page's bill number is the name's last part: HB-201036 is `HB 1036`); a page of any other .html name becomes an
    entry with no url (refused, reported)."""
    entries = []
    for name in sorted(os.listdir(pages_dir)):
        m = (STATUS_PAGE_NAME if mode == "sponsors" else PROBE_PAGE_NAME).fullmatch(name)
        if m and mode == "sponsors":
            lsr, sy, txt, kind, number = m.groups()
            url = (f"https://{HOST}/bill_status/legacy/bs2016/bill_status.aspx"
                   f"?lsr={lsr}&sy={sy}&sortoption=&txtsessionyear={txt}&txtbillnumber={kind}%20{number}")
            entries.append({"file": name, "url": url, "status": 200})
        elif m:
            lsr, sy, txt = m.groups()
            url = (f"https://{HOST}/bill_status/legacy/bs2016/bill_docket.aspx"
                   f"?lsr={lsr}&sy={sy}&sortoption=&txtsessionyear={txt}")
            entries.append({"file": name, "url": url, "status": 200})
        elif name.endswith(".html"):
            entries.append({"file": name, "status": "not the probe's page file name for this mode"})
    return entries


def read_pages(pages_dir, session, mode="versions"):
    """[(lsr, url, bytes)] for the usable saved pages and [(url_or_file, reason)] for the refused ones."""
    if has_summary(pages_dir):
        with open(os.path.join(pages_dir, "summary.json")) as f:
            summary = json.load(f)
        entries = summary["pages"] if isinstance(summary, dict) else summary
    else:
        entries = entries_from_file_names(pages_dir, mode)
    root = os.path.realpath(pages_dir)
    pages, refused, seen = [], [], set()
    for e in entries:
        label = e.get("url") or e.get("file") or "?"
        try:
            if e.get("status", 200) != 200:
                raise Refused(f"status {e['status']}")
            page = STATUS_PAGE if mode == "sponsors" else "bill_docket.aspx"
            lsr = page_key(e["url"], session, page)
            if e.get("redirected_to") and page_key(e["redirected_to"], session, page) != lsr:
                raise Refused(f"redirected to {e['redirected_to']}")
            if e["url"] in seen:
                raise Refused("the same address listed twice")
            seen.add(e["url"])
            path = os.path.realpath(os.path.join(pages_dir, e["file"]))
            if not path.startswith(root + os.sep):
                raise Refused(f"file {e['file']!r} is outside the pages directory")
            if not os.path.isfile(path):
                raise Refused(f"file {e['file']!r} is missing")
            html = open(path, "rb").read()
            text = html.decode("utf-8", "replace")
            if "<head></head>" in text:
                raise Refused("the site's empty shell (needs another probe run)")
            if mode == "sponsors":
                if "sponsor-list" not in text:
                    raise Refused("not a bill status page (no sponsor list)")
            elif "docket-table" not in text and "Table1" not in text:
                raise Refused("not a docket page (no docket table)")
            pages.append((lsr, e["url"], html))
        except (Refused, KeyError) as err:
            refused.append((label, str(err) if isinstance(err, Refused) else f"entry lacks {err}"))
    return pages, refused


def parse_versions(scraper_cls, lsr, session, html):
    """[(note, [(url, media_type)])] by the scraper's own docket parser. The stand-in `get` returns the saved bytes for
    the page's own address and raises for any other, so this can never reach the network."""
    from openstates.scrape import Bill

    scraper = scraper_cls.__new__(scraper_cls)  # the constructor sets up a scrape run; the method needs none of it
    scraper.logger = logging.getLogger("insert-nh-docket-versions")
    own = scraper.docket_url(lsr, session)

    def get(url, **kwargs):
        if url != own:
            raise RuntimeError(f"refusing to fetch {url}: this tool reads saved pages only")
        return type("Saved", (), {"content": html})()

    scraper.get = get
    bill = Bill("HB 0", session, "saved page")
    scraper.scrape_versions_from_docket(bill, lsr, session)
    return [(v["note"], [(link["url"], link["media_type"]) for link in v["links"]]) for v in bill.versions]


def check_plausible(lsr, versions, session):
    """Stop before any write on a row the columns or the NH shape would not hold."""
    if len(versions) > VERSIONS_MAX:
        raise Refused(f"LSR {lsr}: {len(versions)} versions (cap {VERSIONS_MAX})")
    years = {session, str(int(session) - 1)}
    for note, links in versions:
        if len(note) > NOTE_MAX:
            raise Refused(f"LSR {lsr}: a version note of {len(note)} characters")
        for url, media in links:
            parsed = urlparse(url)
            if len(url) > URL_MAX or parsed.netloc != HOST:
                raise Refused(f"LSR {lsr}: link outside {HOST} or over {URL_MAX} characters: {url[:80]}")
            if media not in MEDIA_TYPES:
                raise Refused(f"LSR {lsr}: media type {media!r}")
            if parse_qs(parsed.query).get("sy", [session])[0] not in years:
                raise Refused(f"LSR {lsr}: link year is neither {session} nor the year before: {url}")


STATUS_OWNER = re.compile(r"<title>\s*([A-Za-z]+\s*\d+)\s*\(", re.I)  # "<title>HB1036 (2026) - Bill Status - ..."


def status_owner(html):
    """The bill a status page says it is for ("HB1036"), or None."""
    m = STATUS_OWNER.search(html.decode("utf-8", "replace"))
    return m.group(1) if m else None


DOCKET_OWNER = re.compile(r"Official Docket of\s*<strong>\s*([A-Za-z]+\s*\d+)", re.I)


def docket_owner(html):
    """The bill a docket page says it is for ("HB54"), or None."""
    m = DOCKET_OWNER.search(html.decode("utf-8", "replace"))
    return m.group(1) if m else None


def squash(identifier):
    return re.sub(r"\s+", "", identifier).upper()


def plan(bills, pages, scraper_cls, session, max_bills=None, check_owner=False):
    """The insert plan. bills: rows of BILLS_SQL. Returns dict(chosen, skipped, no_link, refused). With check_owner (pages
    named by file name, no summary.json) a page must say it is for the bill the database holds for its LSR."""
    by_lsr = {}
    for b in bills:
        if b["lsr"]:
            by_lsr.setdefault(b["lsr"], []).append(b)
    dupes = sorted(lsr for lsr, rows in by_lsr.items() if len(rows) > 1)
    if dupes:
        sys.exit(f"aborted, nothing written: more than one {session} bill for LSR {dupes[:5]}")
    chosen, skipped, no_link, refused = [], [], [], []
    for lsr, url, html in sorted(pages):
        rows = by_lsr.get(lsr)
        if not rows:
            refused.append((url, f"no {session} bill has LSR {lsr}"))
            continue
        bill = rows[0]
        if check_owner:
            owner = docket_owner(html)
            if owner is None or squash(owner) != squash(bill["identifier"]):
                refused.append((url, f"the page is for {owner!r}, the bill with LSR {lsr} is {bill['identifier']!r}"))
                continue
        if bill["versions"]:
            skipped.append(bill)
            continue
        try:
            versions = parse_versions(scraper_cls, lsr, session, html)
            if not versions:
                no_link.append(bill)
                continue
            check_plausible(lsr, versions, session)
        except Refused as err:
            refused.append((url, str(err)))
            continue
        chosen.append(dict(bill=bill, lsr=lsr, versions=[
            dict(id=str(uuid.uuid4()), note=note, links=[
                dict(id=str(uuid.uuid4()), url=u, media_type=m) for u, m in links]) for note, links in versions]))
    if max_bills is not None:
        chosen = chosen[:max_bills]
    return dict(chosen=chosen, skipped=skipped, no_link=no_link, refused=refused)


def totals(p):
    chosen = p["chosen"]
    return len(chosen), sum(len(c["versions"]) for c in chosen), sum(
        len(v["links"]) for c in chosen for v in c["versions"])


def summary_line(p, verb, state, session):
    k, n, m = totals(p)
    return (f"{verb} {n} versions with {m} links for {k} bills; {len(p['no_link'])} bills with no link; "
            f"{len(p['refused'])} pages not read; {len(p['skipped'])} bills skipped (already have versions)")


def write_wayback(directory, p, old_ts, bump=False):
    """Way-back files, written under .partial names inside `directory` + '.partial' and renamed after the commit."""
    os.makedirs(directory, exist_ok=False)
    versions = [(v, c["bill"]["id"]) for c in p["chosen"] for v in c["versions"]]
    with open(os.path.join(directory, "versions.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "bill_id", "note"])
        w.writerows([v["id"], bill_id, v["note"]] for v, bill_id in versions)
    with open(os.path.join(directory, "links.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "version_id", "url", "media_type"])
        w.writerows([ln["id"], v["id"], ln["url"], ln["media_type"]] for v, _ in versions for ln in v["links"])
    with open(os.path.join(directory, "bill_updated_at.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "updated_at"])
        w.writerows(sorted(old_ts.items()))
    link_ids = ", ".join(f"'{ln['id']}'" for v, _ in versions for ln in v["links"])
    version_ids = ", ".join(f"'{v['id']}'" for v, _ in versions)
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write(
            "-- links first: the foreign key points from link to version.\n"
            f"DELETE FROM opencivicdata_billversionlink WHERE id IN ({link_ids});\n"
            f"DELETE FROM opencivicdata_billversion WHERE id IN ({version_ids});\n"
        )
        if bump:  # --bump-updated-at was used: put every updated_at back (the same values as bill_updated_at.csv)
            f.write("-- updated_at back to what it was before --bump-updated-at:\n")
            for bill_id, ts in sorted(old_ts.items()):
                f.write(f"UPDATE opencivicdata_bill SET updated_at = '{ts}' WHERE id = '{bill_id}';\n")


def commit(conn, p, bump, wayback):
    """One transaction: lock and re-check, insert versions then links, check every count, then commit."""
    k, n, m = totals(p)
    bill_ids = [c["bill"]["id"] for c in p["chosen"]]
    partial = f"{wayback}.partial"
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (bill_ids,))
        cur.execute(RECHECK_SQL, (bill_ids,))
        still_empty = {r[0] for r in cur.fetchall()}
        if still_empty != set(bill_ids):
            conn.rollback()
            sys.exit(f"aborted, nothing written: {len(bill_ids) - len(still_empty)} of {k} bills gained a version since the plan")
        cur.execute(OLD_TS_SQL, (bill_ids,))
        old_ts = {r[0]: str(r[1]) for r in cur.fetchall()}
        inserted_v = inserted_l = 0
        for c in p["chosen"]:
            for v in c["versions"]:
                cur.execute(INSERT_VERSION_SQL, (v["id"], v["note"], c["bill"]["id"]))
                inserted_v += cur.rowcount
                for ln in v["links"]:
                    cur.execute(INSERT_LINK_SQL, (ln["id"], ln["media_type"], ln["url"], v["id"]))
                    inserted_l += cur.rowcount
        if (inserted_v, inserted_l) != (n, m):
            conn.rollback()
            sys.exit(f"aborted, nothing written: planned {n} versions and {m} links, inserted {inserted_v} and {inserted_l}")
        cur.execute(COUNT_SQL, (bill_ids,))
        if cur.fetchone()[0] != n:
            conn.rollback()
            sys.exit(f"aborted, nothing written: the chosen bills do not hold exactly {n} versions after the insert")
        if bump:
            cur.execute(BUMP_SQL, (bill_ids,))
            if cur.rowcount != k:
                conn.rollback()
                sys.exit(f"aborted, nothing written: bumped {cur.rowcount} bills, expected {k}")
    write_wayback(partial, p, old_ts, bump)
    try:
        conn.commit()
    except psycopg2.Error as e:  # the one place where the outcome can be unknown (a connection lost during COMMIT)
        sys.exit(f"database error during COMMIT: {str(e).strip()}; the outcome is UNKNOWN: read the database back (READ-BACK "
                 f"query, or look for the new versions) before any retry; the way-back files are complete at {partial}")
    try:
        os.rename(partial, wayback)
    except OSError as e:
        sys.exit(f"COMMITTED, but the way-back directory could not take its name ({e}); it is complete at {partial}. "
                 "Do not run again: the commit is done")


# ---- sponsors mode (OPEN-1030) ----

SESSION_SQL = "SELECT start_date, end_date FROM opencivicdata_legislativesession WHERE jurisdiction_id = %s AND identifier = %s"
STORED_SPONSORS_SQL = (
    'SELECT id, bill_id, name, person_id, classification, "primary" FROM opencivicdata_billsponsorship '
    "WHERE bill_id = ANY(%s)"
)
# core's resolve_person for a bare name: name, an other name or the family name (case-insensitive) of a person with a seat
# in the state's legislature whose term overlaps the session (core's bounds: ends after the start, starts before the end).
ROSTER_SQL = """
    SELECT DISTINCT p.id, p.current_role IS NOT NULL AS current
    FROM opencivicdata_person p
    JOIN opencivicdata_membership m ON m.person_id = p.id
    JOIN opencivicdata_organization o ON o.id = m.organization_id
    WHERE o.jurisdiction_id = %(jur)s AND o.classification IN ('upper', 'lower', 'legislature')
      AND (m.end_date = '' OR m.end_date > %(start)s) AND (m.start_date = '' OR m.start_date < %(end)s)
      AND (lower(p.name) = lower(%(name)s) OR lower(p.family_name) = lower(%(name)s)
           OR EXISTS (SELECT 1 FROM opencivicdata_personname n WHERE n.person_id = p.id AND lower(n.name) = lower(%(name)s)))
"""
SPONSOR_IDS_SQL = "SELECT id, bill_id FROM opencivicdata_billsponsorship WHERE bill_id = ANY(%s)"
INSERT_SPONSOR_SQL = (
    "INSERT INTO opencivicdata_billsponsorship (id, name, entity_type, person_id, bill_id, classification, \"primary\") "
    "VALUES (%s, %s, 'person', %s, %s, %s, %s)"
)
SUFFIXES = {"jr", "sr", "ii", "iii", "iv"}


def name_key(name):
    """(first, last) of a printed name, lower case, no dots or commas, no Jr/Sr: "Mike S Belcher" and "Mike Belcher" meet."""
    words = [w for w in re.sub(r"[.,]", "", name).lower().split() if w not in SUFFIXES]
    return (words[0], words[-1]) if words else ("", "")


def make_resolver(cur, jurisdiction, session_dates):
    """name -> person id or None, by ROSTER_SQL; one match, or the one with a current role, else None (never a guess)."""
    start, end = session_dates
    cache = {}

    def resolve(name):
        name = re.sub(r"\s+", " ", name).strip()
        if name not in cache:
            cur.execute(ROSTER_SQL, dict(jur=jurisdiction, start=start, end=end, name=name))
            rows = cur.fetchall()
            ids = {r[0] for r in rows}
            current = {r[0] for r in rows if r[1]}
            cache[name] = ids.pop() if len(ids) == 1 else current.pop() if len(current) == 1 else None
        return cache[name]

    return resolve


def parse_sponsors(scraper_cls, lsr, session, identifier, html):
    """[(name, is_prime)] by the scraper's own `name_sponsors_from_status_page`. A stand-in `get` hands it the saved bytes
    for this bill's status address and raises for any other address, so this can never reach the network. (That method
    keeps the old list unless the page names as many sponsors as the roster file has rows; the page's own count is
    passed, so it always takes the page's list.)"""
    import lxml.html
    from openstates.scrape import Bill

    scraper = scraper_cls.__new__(scraper_cls)
    scraper.logger = logging.getLogger("insert-nh-docket-versions")
    scraper.warning = scraper.logger.warning

    def get(url, **kwargs):
        parsed = urlparse(url)
        q = parse_qs(parsed.query)
        if (parsed.netloc, parsed.path.lower().rsplit("/", 1)[-1], q.get("lsr"), q.get("txtbillnumber")) != (
                HOST, STATUS_PAGE, [lsr], [identifier]):
            raise RuntimeError(f"refusing to fetch {url}: this tool reads saved pages only")
        return type("Saved", (), {"content": html})()

    scraper.get = get
    count = len(lxml.html.fromstring(html).xpath("//ul[@class='sponsor-list']/li"))
    bill = Bill(identifier, session, "saved page")
    scraper.name_sponsors_from_status_page(bill, lsr, session, count, [])
    return [(sp["name"], bool(sp["primary"])) for sp in bill.sponsorships]


def plan_sponsors(bills, stored, pages, scraper_cls, session, resolve, max_bills=None, check_owner=False):
    """The insert plan. bills: rows of BILLS_SQL; stored: bill id -> its sponsorship rows (dicts); resolve: name -> person
    id or None. Returns dict(chosen, complete, unmatched, conflicts, refused). A chosen bill has `rows`: dicts
    (id, name, person_id, classification, primary)."""
    by_lsr = {}
    for b in bills:
        if b["lsr"]:
            by_lsr.setdefault(b["lsr"], []).append(b)
    dupes = sorted(lsr for lsr, rows in by_lsr.items() if len(rows) > 1)
    if dupes:
        sys.exit(f"aborted, nothing written: more than one {session} bill for LSR {dupes[:5]}")
    chosen, complete, unmatched, conflicts, refused = [], [], [], [], []
    for lsr, url, html in sorted(pages):
        bill = (by_lsr.get(lsr) or [None])[0]
        if bill is None:
            refused.append((url, f"no {session} bill has LSR {lsr}"))
            continue
        want = parse_qs(urlparse(url).query).get("txtbillnumber", [""])[0]
        if re.sub(r"\s+", "", want).upper() != re.sub(r"\s+", "", bill["identifier"]).upper():  # ownership: this bill's page
            refused.append((url, f"the page is for {want!r}, the bill with LSR {lsr} is {bill['identifier']!r}"))
            continue
        if check_owner:  # pages named by file name: the page itself must say which bill it is too
            owner = status_owner(html)
            if owner is None or squash(owner) != squash(bill["identifier"]):
                refused.append((url, f"the page is for {owner!r}, the bill with LSR {lsr} is {bill['identifier']!r}"))
                continue
        try:
            sponsors = parse_sponsors(scraper_cls, lsr, session, want, html)
        except Exception as err:  # the scraper's parser or the stand-in `get`; the page is reported, never half-read
            refused.append((url, f"sponsors not read: {err}"))
            continue
        if not sponsors:
            refused.append((url, "the sponsor list is empty"))
            continue
        have = stored.get(bill["id"], [])
        have_people = {r["person_id"] for r in have if r["person_id"]}
        have_keys = {name_key(r["name"]) for r in have}
        has_primary = any(r["primary"] for r in have)
        rows, seen_names = [], set()
        for name, is_prime in sponsors:
            key = name_key(name)
            if key in seen_names:  # a name printed twice on the page counts once
                continue
            seen_names.add(key)
            person = None if key in have_keys else resolve(name)
            if key in have_keys or person in have_people:
                if is_prime and not any(r["primary"] and (name_key(r["name"]) == key or r["person_id"] == person)
                                        for r in have):
                    conflicts.append((bill, name, "the page names this member prime, the bill stores them as a "
                                                  "cosponsor or stores another primary: not changed"))
                continue
            if person is None:
                unmatched.append((bill, name))
                continue
            if person in {r["person_id"] for r in rows}:
                continue
            if is_prime and has_primary:
                conflicts.append((bill, name, "the page names this member prime, the bill already stores another "
                                              "primary: not changed"))
                continue
            rows.append(dict(id=str(uuid.uuid4()), name=name, person_id=person,
                             classification="primary" if is_prime else "cosponsor", primary=is_prime))
            has_primary = has_primary or is_prime  # a second prime on the page meets the one just planned
        if rows:
            chosen.append(dict(bill=bill, lsr=lsr, rows=rows, seen=sorted(r["id"] for r in have)))
        else:
            complete.append(bill)
    if max_bills is not None:
        chosen = chosen[:max_bills]
    return dict(chosen=chosen, complete=complete, unmatched=unmatched, conflicts=conflicts, refused=refused)


def sponsor_totals(p):
    return len(p["chosen"]), sum(len(c["rows"]) for c in p["chosen"])


def counts_by_name(p):
    counts = {}
    for c in p["chosen"]:
        for r in c["rows"]:
            counts[r["name"]] = counts.get(r["name"], 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))


def sponsor_summary_line(p, verb):
    k, n = sponsor_totals(p)
    names = ", ".join(f"{name} {c}" for name, c in counts_by_name(p)) or "none"
    return (f"{verb} {n} sponsor rows for {k} bills ({names}); {len(p['unmatched'])} names not matched to a person "
            f"(skipped); {len(p['conflicts'])} prime-sponsor conflicts (not changed); {len(p['complete'])} bills "
            f"complete; {len(p['refused'])} pages not read")


def write_sponsor_wayback(directory, p, old_ts, bump=False):
    os.makedirs(directory, exist_ok=False)
    rows = [(r, c["bill"]["id"]) for c in p["chosen"] for r in c["rows"]]
    with open(os.path.join(directory, "sponsorships.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "bill_id", "person_id", "name", "classification"])
        w.writerows([r["id"], bill_id, r["person_id"], r["name"], r["classification"]] for r, bill_id in rows)
    with open(os.path.join(directory, "bill_updated_at.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "updated_at"])
        w.writerows(sorted(old_ts.items()))
    ids = ", ".join(f"'{r['id']}'" for r, _ in rows)
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write(f"DELETE FROM opencivicdata_billsponsorship WHERE id IN ({ids});\n")
        if bump:
            f.write("-- updated_at back to what it was before --bump-updated-at:\n")
            for bill_id, ts in sorted(old_ts.items()):
                f.write(f"UPDATE opencivicdata_bill SET updated_at = '{ts}' WHERE id = '{bill_id}';\n")


def commit_sponsors(conn, p, bump, wayback):
    """One transaction: lock the bills, check their sponsor rows are exactly what the plan read, insert, check that the
    rows now stored are exactly those plus the new ones (nothing else moved), then commit."""
    k, n = sponsor_totals(p)
    bill_ids = [c["bill"]["id"] for c in p["chosen"]]
    partial = f"{wayback}.partial"
    seen = {i for c in p["chosen"] for i in c["seen"]}
    new = {r["id"] for c in p["chosen"] for r in c["rows"]}
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (bill_ids,))
        cur.execute(SPONSOR_IDS_SQL, (bill_ids,))  # a second statement: a fresh snapshot after the lock wait
        if {r[0] for r in cur.fetchall()} != seen:
            conn.rollback()
            sys.exit("aborted, nothing written: a chosen bill's sponsors changed since the plan was read")
        cur.execute(OLD_TS_SQL, (bill_ids,))
        old_ts = {r[0]: str(r[1]) for r in cur.fetchall()}
        inserted = 0
        for c in p["chosen"]:
            for r in c["rows"]:
                cur.execute(INSERT_SPONSOR_SQL, (r["id"], r["name"], r["person_id"], c["bill"]["id"],
                                                 r["classification"], r["primary"]))
                inserted += cur.rowcount
        if inserted != n:
            conn.rollback()
            sys.exit(f"aborted, nothing written: planned {n} sponsor rows, inserted {inserted}")
        cur.execute(SPONSOR_IDS_SQL, (bill_ids,))
        if {r[0] for r in cur.fetchall()} != seen | new:  # the insert-only guard
            conn.rollback()
            sys.exit("aborted, nothing written: the stored sponsor rows are not exactly the old ones plus the new ones")
        if bump:
            cur.execute(BUMP_SQL, (bill_ids,))
            if cur.rowcount != k:
                conn.rollback()
                sys.exit(f"aborted, nothing written: bumped {cur.rowcount} bills, expected {k}")
    write_sponsor_wayback(partial, p, old_ts, bump)
    try:
        conn.commit()
    except psycopg2.Error as e:
        sys.exit(f"database error during COMMIT: {str(e).strip()}; the outcome is UNKNOWN: read the database back before "
                 f"any retry; the way-back files are complete at {partial}")
    try:
        os.rename(partial, wayback)
    except OSError as e:
        sys.exit(f"COMMITTED, but the way-back directory could not take its name ({e}); it is complete at {partial}. "
                 "Do not run again: the commit is done")


def run_sponsors(args, conn, jurisdiction, pages, refused_pages, scraper_cls, check_owner=False):
    with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
        cur.execute(BILLS_SQL, (jurisdiction, args.session))
        bills = [dict(r) for r in cur.fetchall()]
        cur.execute(SESSION_SQL, (jurisdiction, args.session))
        dates = cur.fetchone()
        if not dates:
            sys.exit(f"aborted, nothing written: no {args.session} session for {args.state}")
        by_lsr = {b["lsr"]: b["id"] for b in bills if b["lsr"]}
        ids = [by_lsr[lsr] for lsr, _, _ in pages if lsr in by_lsr]
        cur.execute(STORED_SPONSORS_SQL, (ids,))
        stored = {}
        for r in cur.fetchall():
            stored.setdefault(r["bill_id"], []).append(dict(r))
        resolve = make_resolver(cur, jurisdiction, (dates[0], dates[1]))
        p = plan_sponsors(bills, stored, pages, scraper_cls, args.session, resolve, args.max_bills, check_owner)
    p["refused"] = refused_pages + p["refused"]
    verb = "inserted" if args.commit else "would insert"

    def print_chosen():
        for c in p["chosen"]:
            print(f"{args.state} {args.session} {c['bill']['identifier']} (LSR {c['lsr']}): {verb} {len(c['rows'])} rows")
            for r in c["rows"]:
                print(f"    {r['classification']} {r['name']} -> {r['person_id']}")

    if not args.commit:
        print_chosen()
    for bill, name in p["unmatched"]:
        print(f"{args.state} {args.session} {bill['identifier']} (LSR {bill['lsr']}): {name!r} matches no single person: "
              "skipped, not inserted")
    for bill, name, why in p["conflicts"]:
        print(f"{args.state} {args.session} {bill['identifier']} (LSR {bill['lsr']}): {name}: {why}")
    for label, reason in p["refused"]:
        print(f"not read: {label}: {reason}")
    k, n = sponsor_totals(p)
    if args.commit:
        for name, got, want in (("bills", k, args.expect_bills), ("rows", n, args.expect_rows)):
            if got != want:
                conn.rollback()
                sys.exit(f"aborted, nothing written: {got} {name}, --expect-{name} {want}")
        if not k:
            conn.rollback()
            sys.exit("aborted, nothing written: nothing to insert")
        commit_sponsors(conn, p, args.bump_updated_at, args.wayback)
        print_chosen()
        print(sponsor_summary_line(p, "inserted") + f"; way back: {args.wayback}")
    else:
        conn.rollback()
        print(sponsor_summary_line(p, "would insert"))
        print("Dry run: nothing written.")
    print("read-back: " + SPONSOR_READBACK_SQL.format(jur=jurisdiction, session=args.session))


SPONSOR_READBACK_SQL = (
    "SELECT count(*) AS sponsor_rows, count(*) FILTER (WHERE sp.\"primary\") AS primaries, count(DISTINCT b.id) FILTER "
    "(WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_billsponsorship x WHERE x.bill_id = b.id AND x.\"primary\")) "
    "AS bills_without_primary FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id = "
    "b.legislative_session_id LEFT JOIN opencivicdata_billsponsorship sp ON sp.bill_id = b.id WHERE s.jurisdiction_id = "
    "'{jur}' AND s.identifier = '{session}'"
)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state", required=True, choices=sorted(STATES), help="explicit state (only NH exists)")
    ap.add_argument("--session", default="2026")
    ap.add_argument("--mode", choices=("versions", "sponsors"), default="versions",
                    help="versions (default): missing bill versions from docket pages; sponsors: missing sponsorship rows "
                         "from status pages (OPEN-1030)")
    ap.add_argument("--pages", required=True,
                    help="directory with the saved docket pages and summary.json (or probe-named pages, or an extracted "
                         "probe tarball)")
    ap.add_argument("--scrapers", default=os.path.join(HERE, "openstates-scrapers"), help="openstates-scrapers checkout")
    ap.add_argument("--commit", action="store_true", help="write (without it: a dry run)")
    ap.add_argument("--max-bills", type=int, help="cap: only the first K bills by LSR (required with --commit)")
    ap.add_argument("--expect-bills", type=int)
    ap.add_argument("--expect-versions", type=int)
    ap.add_argument("--expect-links", type=int)
    ap.add_argument("--expect-rows", type=int, help="sponsors mode: the sponsor rows the dry run printed")
    ap.add_argument("--confirm-db", help="the database name this run prints (required with --commit)")
    ap.add_argument("--list", dest="wayback", help="way-back directory (new; required with --commit)")
    ap.add_argument("--bump-updated-at", action="store_true",
                    help="also set updated_at on the bills that got versions (so updated_since readers see them)")
    args = ap.parse_args(argv)

    if args.commit:
        counts = ((("--expect-rows", args.expect_rows),) if args.mode == "sponsors" else
                  (("--expect-versions", args.expect_versions), ("--expect-links", args.expect_links)))
        missing = [n for n, v in (("--max-bills", args.max_bills), ("--expect-bills", args.expect_bills), *counts,
                                  ("--confirm-db", args.confirm_db), ("--list", args.wayback)) if v is None]
        if missing:
            ap.error(f"--commit needs {', '.join(missing)}")
    if args.wayback and (os.path.exists(args.wayback) or os.path.exists(f"{args.wayback}.partial")):
        ap.error(f"{args.wayback} already exists; an earlier way-back is never overwritten")

    scraper_cls = load_scraper(args.scrapers, args.mode)
    pages_dir = resolve_pages_dir(args.pages)
    check_owner = not has_summary(pages_dir)
    pages, refused_pages = read_pages(pages_dir, args.session, args.mode)
    jurisdiction = STATES[args.state]

    conn = None
    try:
        conn = psycopg2.connect(DATABASE_URL) if DATABASE_URL else psycopg2.connect(**DB_CONFIG)
        dsn = conn.get_dsn_parameters()
        print(f"database: host={dsn.get('host')} dbname={dsn.get('dbname')}")
        if args.commit and args.confirm_db != dsn.get("dbname"):
            sys.exit(f"aborted, nothing written: --confirm-db {args.confirm_db!r} is not the database this run reached")
        conn.autocommit = False
        if args.commit:
            # the lock re-check and the final count rely on READ COMMITTED seeing a version committed while the lock waited
            conn.set_session(isolation_level="READ COMMITTED")
        else:
            conn.set_session(readonly=True)
        if args.mode == "sponsors":
            return run_sponsors(args, conn, jurisdiction, pages, refused_pages, scraper_cls, check_owner)
        with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
            cur.execute(BILLS_SQL, (jurisdiction, args.session))
            bills = [dict(r) for r in cur.fetchall()]
        p = plan(bills, pages, scraper_cls, args.session, args.max_bills, check_owner)
        p["refused"] = refused_pages + p["refused"]
        verb = "inserted" if args.commit else "would insert"

        def print_chosen():
            for c in p["chosen"]:
                nv = len(c["versions"])
                nl = sum(len(v["links"]) for v in c["versions"])
                print(f"{args.state} {args.session} {c['bill']['identifier']} (LSR {c['lsr']}): "
                      f"{verb} {nv} versions with {nl} links")

        if not args.commit:
            print_chosen()
        for b in p["no_link"]:
            print(f"{args.state} {args.session} {b['identifier']} (LSR {b['lsr']}): no version link on the page")
        for b in p["skipped"]:
            print(f"{args.state} {args.session} {b['identifier']} (LSR {b['lsr']}): skipped, already has versions")
        for label, reason in p["refused"]:
            print(f"not read: {label}: {reason}")
        k, n, m = totals(p)
        if args.commit:
            for name, got, want in (("bills", k, args.expect_bills), ("versions", n, args.expect_versions),
                                    ("links", m, args.expect_links)):
                if got != want:
                    conn.rollback()
                    sys.exit(f"aborted, nothing written: {got} {name}, --expect-{name} {want}")
            if not k:
                conn.rollback()
                sys.exit("aborted, nothing written: nothing to insert")
            commit(conn, p, args.bump_updated_at, args.wayback)
            print_chosen()  # "inserted" lines only now: every --expect-* check and the commit have passed
            print(summary_line(p, "inserted", args.state, args.session) + f"; way back: {args.wayback}")
        else:
            conn.rollback()
            print(summary_line(p, "would insert", args.state, args.session))
            print("Dry run: nothing written.")
        print("read-back: " + READBACK_SQL.format(jur=jurisdiction, session=args.session))
    except psycopg2.Error as err:  # the connection is closed below, which rolls back anything open
        sys.exit(f"database error: {str(err).strip()}; rolled back, nothing written")
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
