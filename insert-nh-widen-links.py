#!/usr/bin/env python3
"""
OPEN-1774: put the working `billText.aspx` PDF address FIRST on the latest version of New Hampshire's 2026 bills, so the
"Latest version" pill opens a document. HELD: a production tool, not a scrape; it runs only on Ramon's own words (a trial,
then a run), by the prod agent.

Why a tool: openstates-scrapers #703 and #706 make NH's scraper add a stage-coded `billText.aspx?sy=<year>&v=<code>&id=<LSR><year>
&txtFormat=pdf` link first on each bill's latest version (the old `pdf.aspx?id=..&q=billVersion` address answers an empty page),
but since 2026-12-16 the scraper reads the 2027 session only, so nothing re-reads the 2026 bills and their ~1,155 pills stay dead.

What it does, per stored NH bill of the session (default 2026):
  1. LSR = the bill's stored docket source address (`bill_docket.aspx?lsr=<LSR>&sy=..`); chamber = the identifier's prefix
     (H = lower, S = upper); a prefix that is neither (a CACR, 25 bills) takes the stored from_organization's chamber, the
     scraper's own input; no chamber at all is skipped and counted.
  2. The bill's LATEST version = the one api-v3 serves last: of the versions that have a dropdown link (`pdf.aspx?id=..&q=billVersion`),
     the last by openstates-core's own `version_sort_key`, a stable sort in stored order (the rule api-v3 uses to build `versions[-1]`,
     which the pill and the broker read); a version core cannot place (stage unknown) is not a candidate, exactly as in api-v3. A bill with no dropdown link
     (the 232 docket-only bills: their links are already billText) is skipped and counted.
  3. The new address comes from THE SCRAPER'S OWN functions (imported through --scrapers, called on a stand-in scraper object that
     has only what they read): `NHBillScraper.billtext_introduced_pdf_url` for an "Introduced" latest version (built from the
     chamber and the LSR with NO request: `v=HI` / `v=SI`) and `NHBillScraper.latest_billtext_pdf_url` for any other latest version
     (ONE docket GET, the LAST stage code on the docket; the leading zeros of the LSR are dropped by the scraper's own rule).
  4. It ADDS that link as the FIRST application/pdf link of the version and keeps every existing link with its address and media type.
  5. VERSION LINK ROWS ONLY: no bill, vote, document, action, sponsor or version row is written. A bill whose version already holds
     the address is skipped (a second run adds nothing).

LINK ORDER (measured, OPEN-1774). `opencivicdata_billversionlink` has no order column and a random uuid id; api-v3 reads
`version.links` through a SQLAlchemy relationship with no ORDER BY, so the order a reader gets is the table's physical order,
which for a version written in one go is the order the rows were inserted. A plain INSERT of the new row therefore puts it LAST
(the dead pdf.aspx link would stay first). The way the importer makes a link first is to re-create the version's link set in the new order; this tool does the
same for the touched versions only, inside one transaction: delete the version's link rows, insert the new link, then insert the
old links again (same address, same media type, same relative order, new ids). Nothing references a link row's id (the one
foreign key, `opencivicdata_searchablebill.version_link_id`, holds 0 rows on the replica; the run refuses a link that row refers
to; documents point at the address, not the id). Before the commit the tool reads every touched version's links back in
physical order (ORDER BY ctid) AND with the plain unordered query api-v3 makes, and aborts, rolling back, unless the new link is
the first application/pdf in both; the existing link rows are locked FOR UPDATE for the re-read.
Heap order is NOT insertion order: when the page being filled is full Postgres may pick an EARLIER page from the free-space map
(room left by earlier rolled-back or undone runs), so a later row can land before an earlier one (the first merged version aborted
on this 4 times in 9). `insert_in_order` therefore reads each insert's ctid and, at the first row that lands before the row ahead of it,
deletes the version's rows inserted so far and inserts the version again (at most 50 tries, then the run aborts, nothing written); the
read-backs below stay as the final check. Every id list is sent as `::uuid[]` (the columns are uuid). The ordering itself is the table's physical
order, the same thing every scraper write relies on; api-v3 defines no other (a durable order would be an api-v3 change, not built here).

STOP RULES: before and after (inside the transaction, and again after the commit) it counts NH vote events, person votes, bills,
versions, actions and stored documents (NH host) and aborts if any differ; link rows must rise by exactly the planned count.
Docket requests: plain GET, `--pace` seconds apart (default 2 = 30 a minute), the scraper's own retry on an empty page, no other
retry; the FIRST 403 or 429 ends the run (non-zero, nothing written). A docket that fails to load or holds no usable stage code is
skipped with a WARNING and counted (the scraper does the same).

Trial (the default; a read-only session; the docket GETs of the non-Introduced bills are the only requests):
    python3 insert-nh-widen-links.py --state NH --scrapers DIR [--session 2026] [--max-bills K] [--pace 2]
Run (`--commit` needs the cap, the exact counts the trial printed, the database name, a NEW way-back directory):
    python3 insert-nh-widen-links.py --state NH --scrapers DIR --commit --max-bills K --expect-bills K \\
        --expect-links N --confirm-db DBNAME --list WAYBACK_DIR
Way back (`--list`): links_before.csv (every link row of the touched versions, in physical order), links_added.csv, undo.sql
(delete the version's links, insert the original rows back with their original ids and order).
"""
import argparse
import csv
import importlib.util
import logging
import os
import re
import sys
import time
import uuid

import psycopg2
import psycopg2.extras
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # reuse: STATES, DB_CONFIG, DATABASE_URL, load_scraper, page_key, Refused

LOG = logging.getLogger("insert-nh-widen-links")
JURISDICTION_NAME = "New Hampshire"
DROPDOWN_LINK = re.compile(r"pdf\.aspx\?id=\d+&q=billVersion", re.I)
PRINT_EVERY = 100

BILLS_SQL = """
    SELECT b.id, b.identifier, bs.url AS docket_url, o.classification AS chamber
    FROM opencivicdata_bill b
    LEFT JOIN opencivicdata_organization o ON o.id = b.from_organization_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    LEFT JOIN opencivicdata_billsource bs ON bs.bill_id = b.id AND bs.url LIKE '%%bill_docket.aspx?lsr=%%'
    WHERE s.jurisdiction_id = %s AND s.identifier = %s
    ORDER BY b.identifier, b.id
"""
VERSIONS_SQL = """
    SELECT v.id, v.bill_id, v.note, v.date
    FROM opencivicdata_billversion v
    JOIN opencivicdata_bill b ON b.id = v.bill_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = %s AND s.identifier = %s
    ORDER BY v.ctid
"""
# physical order (ctid) is the order api-v3 reads a version's links in (no ORDER BY there)
LINKS_SQL = """
    SELECT l.version_id, l.id, l.media_type, l.url
    FROM opencivicdata_billversionlink l
    JOIN opencivicdata_billversion v ON v.id = l.version_id
    JOIN opencivicdata_bill b ON b.id = v.bill_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = %s AND s.identifier = %s
    ORDER BY l.ctid
"""
LOCK_SQL = "SELECT id FROM opencivicdata_billversion WHERE id = ANY(%s::uuid[]) FOR UPDATE"
CURRENT_LINKS_SQL = "SELECT version_id, id, media_type, url FROM opencivicdata_billversionlink WHERE version_id = ANY(%s::uuid[]) ORDER BY ctid"
# the commit-time re-read locks the link rows themselves (a concurrent edit of one waits, and is then seen as "changed")
LOCK_LINKS_SQL = CURRENT_LINKS_SQL + " FOR UPDATE"
# the read api-v3 makes (a selectin on version_id, NO ORDER BY): the new link must come first in this too
UNORDERED_LINKS_SQL = "SELECT version_id, id, media_type, url FROM opencivicdata_billversionlink WHERE version_id = ANY(%s::uuid[])"
REFERENCED_SQL = "SELECT count(*) FROM opencivicdata_searchablebill WHERE version_link_id = ANY(%s::uuid[])"
DELETE_LINK_SQL = "DELETE FROM opencivicdata_billversionlink WHERE id = ANY(%s::uuid[])"
# RETURNING ctid: where the row landed (block, offset), read at once so a row that lands before the one inserted ahead of it is caught
INSERT_LINK_SQL = ("INSERT INTO opencivicdata_billversionlink (id, media_type, url, version_id) VALUES (%s, %s, %s, %s) "
                   "RETURNING ctid::text")
MAX_PLACEMENTS = 50  # tries for one version's rows to land in order (see insert_in_order); then the run aborts, nothing written
# NH rows of every table this tool must not change, plus the version rows and the link rows (links rise by the plan)
COUNT_SQL = {
    "vote events": "SELECT count(*) FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession s "
                   "ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
    "person votes": "SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id "
                    "JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
    "bills": "SELECT count(*) FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
             "WHERE s.jurisdiction_id = %s",
    "versions": "SELECT count(*) FROM opencivicdata_billversion v JOIN opencivicdata_bill b ON b.id = v.bill_id "
                "JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = %s",
    "actions": "SELECT count(*) FROM opencivicdata_billaction a JOIN opencivicdata_bill b ON b.id = a.bill_id "
               "JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = %s",
    "documents": "SELECT count(*) FROM ddp_bill_version_document WHERE source_url LIKE 'https://gc.nh.gov/%'",  # no bill_id: prod lacks it
    "links": "SELECT count(*) FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id "
             "JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
             "WHERE s.jurisdiction_id = %s",
}
UNCHANGED = ("vote events", "person votes", "bills", "versions", "actions", "documents")
LINK_KINDS_SQL = (
    "SELECT count(*) FILTER (WHERE l.url ILIKE '%%pdf.aspx?id=%%q=billVersion%%'), "
    "count(*) FILTER (WHERE l.url ILIKE '%%billText.aspx%%' AND l.media_type = 'application/pdf') "
    "FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id "
    "JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
    "WHERE s.jurisdiction_id = %s"
)


class Blocked(BaseException):
    """The site answered 403 or 429. A BaseException on purpose: the scraper's own `except Exception` around the docket read
    must not swallow it as an ordinary 'docket failed' warning."""


class DocketGetter:
    """The stand-in `get` of the scraper: a plain GET, `pace` seconds after the previous one, stopping at the first 403/429."""

    def __init__(self, pace):
        self.pace = pace
        self.last = None
        self.requests = 0

    def __call__(self, url, **kwargs):
        if self.last is not None and self.pace:
            wait = self.pace - (time.monotonic() - self.last)
            if wait > 0:
                time.sleep(wait)
        self.last = time.monotonic()
        self.requests += 1
        resp = http_get(url, headers=kwargs.get("headers"), allow_redirects=kwargs.get("allow_redirects", True), timeout=30)
        if resp.status_code in (403, 429):
            raise Blocked(f"{resp.status_code} from {url}")
        resp.raise_for_status()
        return resp


def http_get(url, **kwargs):
    """The one place that touches the network (tests replace it)."""
    return requests.get(url, **kwargs)


def stand_in_scraper(scraper_cls, getter, warnings):
    """The scraper's class with only what #703/#706's two functions read: logger, warning, docket_url, get, versions_by_lsr.
    The constructor sets up a scrape run; the functions need none of it (the same device insert-nh-docket-versions.py uses)."""
    scraper = scraper_cls.__new__(scraper_cls)
    scraper.logger = LOG
    scraper.versions_by_lsr = {}
    scraper.get = getter

    def warning(message, *args, **kwargs):
        warnings.append(str(message))
        LOG.warning(message)

    scraper.warning = warning
    return scraper


class StandInBill:
    """What the two scraper functions read of a Bill: `identifier` and pupa's `from_organization` string."""

    def __init__(self, identifier, origin):
        self.identifier = identifier
        body = {"H": "lower", "S": "upper"}[origin]
        self.from_organization = f'~{{"classification": "{body}"}}'  # pupa's own shape for the chamber


def stand_in_page(note):
    """The bill page's version dropdown the scraper reads, reduced to the one row that decides: the latest version's note."""
    import lxml.html

    return lxml.html.fromstring(
        f'<html><body><select name="ctl00$pageBody$ddlBillVersions"><option value="1">{note}</option></select></body></html>'
    )


def load_core():
    try:
        from openstates.utils.version_ordering import STAGE_UNKNOWN, version_sort_key, version_stage
    except ImportError as err:
        sys.exit(f"aborted, nothing written: openstates-core is not importable here ({err}); the latest version is read with its "
                 "own version_sort_key, the rule api-v3 uses")
    return STAGE_UNKNOWN, version_sort_key, version_stage


def latest_version(versions, links_by_version, identifier, core):
    """The version api-v3 serves last (version_sort_key, stage-unknown excluded) among those with a dropdown link."""
    stage_unknown, version_sort_key, version_stage = core
    origin = {"H": "house", "S": "senate"}.get((identifier or " ")[0].upper())
    candidates = [v for v in versions
                  if any(DROPDOWN_LINK.search(ln["url"]) for ln in links_by_version.get(v["id"], ()))
                  and version_stage(JURISDICTION_NAME, v["note"])[0] != stage_unknown]
    if not candidates:
        return None
    # api-v3's own `sorted(...)` then `[-1]`: a stable sort, so of versions that tie on stage ("As Amended by the House" and
    # "...the Senate" are both stage 1) the one stored last wins, as it does there
    return sorted(candidates, key=lambda v: version_sort_key(
        v["note"], v["date"], [ln["url"] for ln in links_by_version.get(v["id"], ())], origin, JURISDICTION_NAME))[-1]


def plan(bills, versions, links, scraper_cls, session, core, getter, max_bills=None, progress=print):
    """One entry per bill that gains a link, and the counts of every other outcome. Reads the database rows given and (for a
    non-Introduced latest version) the docket page; writes nothing."""
    warnings = []
    scraper = stand_in_scraper(scraper_cls, getter, warnings)
    versions_by = {}
    for v in versions:
        versions_by.setdefault(v["bill_id"], []).append(v)
    links_by = {}
    for ln in links:
        links_by.setdefault(ln["version_id"], []).append(ln)
    skipped = dict(no_docket_source=0, ambiguous_docket=0, unknown_chamber=0, no_versions=0, docket_only=0, already_has=0,
                   docket_failed_or_no_code=0, not_buildable=0)
    docket_failed = []
    chosen, examined = [], 0
    by_bill = {}
    for b in bills:
        by_bill.setdefault(b["id"], dict(b, sources=set()))["sources"].add(b["docket_url"])
    for b in by_bill.values():
        sources = {s for s in b["sources"] if s}
        lsrs = set()
        for s in sources:
            try:
                lsrs.add(base.page_key(s, session))
            except base.Refused:
                pass
        if not lsrs:
            skipped["no_docket_source"] += 1
            continue
        if len(lsrs) > 1:
            skipped["ambiguous_docket"] += 1
            continue
        lsr = lsrs.pop()
        identifier = b["identifier"]
        origin = (identifier or " ")[0].upper()
        if origin not in ("H", "S"):  # a CACR: the chamber it came from is the stored from_organization (what the scraper reads)
            origin = {"lower": "H", "upper": "S"}.get(b.get("chamber"), "")
        if origin not in ("H", "S"):
            skipped["unknown_chamber"] += 1
            continue
        bill_versions = versions_by.get(b["id"], [])
        if not bill_versions:
            skipped["no_versions"] += 1
            continue
        latest = latest_version(bill_versions, links_by, identifier, core)
        if latest is None:
            skipped["docket_only"] += 1
            continue
        if max_bills is not None and examined >= max_bills:
            break
        examined += 1
        if examined % PRINT_EVERY == 0:
            progress(f"progress: {examined} bills examined, {len(chosen)} links to add, {getter.requests} docket requests")
        bill = StandInBill(identifier, origin)
        scraper.versions_by_lsr = {lsr: f"{int(lsr)}{session}"}  # the bulk id the scraper compares with: LSR without zeros + year
        if latest["note"].strip() == "Introduced":
            url = scraper_cls.billtext_introduced_pdf_url(scraper, bill, lsr, session)
            kind = "introduced"
            if url is None:
                skipped["not_buildable"] += 1
                continue
        else:
            before = len(warnings)
            url = scraper_cls.latest_billtext_pdf_url(scraper, bill, lsr, session, stand_in_page(latest["note"]))
            kind = "docket"
            if url is None:
                skipped["docket_failed_or_no_code"] += 1
                docket_failed.append(f"{identifier} (LSR {lsr}): " + (warnings[before] if len(warnings) > before else "no code"))
                continue
        old = links_by.get(latest["id"], [])
        if any(ln["url"] == url for ln in old):
            skipped["already_has"] += 1
            continue
        chosen.append(dict(bill=b, lsr=lsr, version=latest, url=url, kind=kind, old=old))
    return dict(chosen=chosen, examined=examined, skipped=skipped, docket_failed=docket_failed, requests=getter.requests)


def counts(cur, jurisdiction):
    out = {}
    for name, sql in COUNT_SQL.items():
        cur.execute(sql, (jurisdiction,) if "%s" in sql else None)
        out[name] = cur.fetchone()[0]
    return out


def compare_counts(before, after, added):
    """The differences from "unchanged except links +added"; empty when the run touched nothing else."""
    problems = [f"{k}: {before[k]} -> {after[k]}" for k in UNCHANGED if before[k] != after[k]]
    if after["links"] != before["links"] + added:
        problems.append(f"links: {before['links']} -> {after['links']}, expected +{added}")
    return problems


def write_wayback(directory, p):
    """Way-back files under `directory` (created here; the caller gives a .partial name and renames after the commit)."""
    os.makedirs(directory, exist_ok=False)
    with open(os.path.join(directory, "links_before.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["version_id", "link_id", "media_type", "url"])
        for c in p["chosen"]:
            w.writerows([c["version"]["id"], ln["id"], ln["media_type"], ln["url"]] for ln in c["old"])
    with open(os.path.join(directory, "links_added.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["version_id", "new_link_id", "recreated_link_ids", "url"])
        for c in p["chosen"]:
            w.writerow([c["version"]["id"], c["new_id"], " ".join(c["recreated_ids"]), c["url"]])
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write("-- per touched version: delete the rows the run wrote, then put the original rows back (original ids, original order).\n"
                "-- One transaction. Run it only if nothing has rewritten these versions since (a later scrape or import does).\n"
                "BEGIN;\n")
        for c in p["chosen"]:
            ids = ", ".join(f"'{i}'" for i in [c["new_id"], *c["recreated_ids"]])
            f.write(f"DELETE FROM opencivicdata_billversionlink WHERE id IN ({ids});\n")
            for ln in c["old"]:
                url = ln["url"].replace("'", "''")
                f.write("INSERT INTO opencivicdata_billversionlink (id, media_type, url, version_id) VALUES "
                        f"('{ln['id']}', '{ln['media_type']}', '{url}', '{c['version']['id']}');\n")
        f.write("COMMIT;\n")


def tid(text):
    """'(block,offset)' as a tuple that sorts the way the table's physical order does."""
    block, offset = text.strip("()").split(",")
    return int(block), int(offset)


def insert_in_order(cur, version_id, rows):
    """Insert a version's link rows so that they sit in the table in exactly this order. Heap order is NOT insertion order: when
    the page being filled is full, Postgres picks the next page from the free-space map, and that can be an EARLIER page (measured:
    free room left by earlier rolled-back or undone runs), so a later row lands physically before an earlier one. Each row's ctid is
    read as it lands; at the first row that lands before the row ahead of it, the version's rows inserted so far are deleted and
    the whole version is inserted again (the page chosen last is then the one the next inserts stay on, so the retry normally
    lands in order at once). Rows deleted in this transaction vanish with it. Returns the error text, or None when all rows are in
    order after at most MAX_PLACEMENTS tries."""
    for _ in range(MAX_PLACEMENTS):
        last = None
        done = []
        for lid, media, url in rows:
            cur.execute(INSERT_LINK_SQL, (lid, media, url, version_id))
            if cur.rowcount != 1:
                return "a link row was not inserted"
            done.append(lid)
            pos = tid(cur.fetchone()[0])
            if last is not None and pos < last:
                break
            last = pos
        else:
            return None
        cur.execute(DELETE_LINK_SQL, (done,))
        if cur.rowcount != len(done):
            return "link rows placed in the wrong order were not removed"
    return f"the link rows would not land in order in {MAX_PLACEMENTS} tries"


def commit(conn, p, jurisdiction, wayback):
    """One transaction: lock the versions, re-check their links are as planned, re-create each version's link set with the new
    link first, check the order read back, check every stop-rule count, then commit."""
    n = len(p["chosen"])
    version_ids = [c["version"]["id"] for c in p["chosen"]]
    partial = f"{wayback}.partial"
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (version_ids,))
        cur.execute(LOCK_LINKS_SQL, (version_ids,))
        now = {}
        for vid, lid, media, url in cur.fetchall():
            now.setdefault(vid, []).append((lid, media, url))
        for c in p["chosen"]:
            if now.get(c["version"]["id"], []) != [(ln["id"], ln["media_type"], ln["url"]) for ln in c["old"]]:
                conn.rollback()
                sys.exit(f"aborted, nothing written: the links of {c['bill']['identifier']}'s version changed since the plan")
        old_ids = [ln["id"] for c in p["chosen"] for ln in c["old"]]
        cur.execute(REFERENCED_SQL, (old_ids,))
        if cur.fetchone()[0]:
            conn.rollback()
            sys.exit("aborted, nothing written: a link row of these versions is referenced by opencivicdata_searchablebill")
        before = counts(cur, jurisdiction)
        cur.execute(DELETE_LINK_SQL, (old_ids,))
        if cur.rowcount != len(old_ids):
            conn.rollback()
            sys.exit(f"aborted, nothing written: deleted {cur.rowcount} link rows, planned {len(old_ids)}")
        for c in p["chosen"]:
            c["new_id"] = str(uuid.uuid4())
            c["recreated_ids"] = [str(uuid.uuid4()) for _ in c["old"]]
            rows = [(c["new_id"], "application/pdf", c["url"])] + [(i, ln["media_type"], ln["url"])
                                                                   for i, ln in zip(c["recreated_ids"], c["old"])]
            problem = insert_in_order(cur, c["version"]["id"], rows)  # the new link goes in FIRST, each row after the one before
            if problem:
                conn.rollback()
                sys.exit(f"aborted, nothing written: {c['bill']['identifier']}'s version: {problem}")
        for read_back in (CURRENT_LINKS_SQL, UNORDERED_LINKS_SQL):  # physical order, then the reader's own unordered query
            cur.execute(read_back, (version_ids,))
            after_links = {}
            for vid, lid, media, url in cur.fetchall():
                after_links.setdefault(vid, []).append((lid, media, url))
            for c in p["chosen"]:
                rows = after_links.get(c["version"]["id"], [])
                first_pdf = next((r for r in rows if r[1] == "application/pdf"), None)
                old_rows = [(ln["media_type"], ln["url"]) for ln in c["old"]]
                if (first_pdf is None or first_pdf[2] != c["url"]
                        or [(r[1], r[2]) for r in rows[1:]] != old_rows):
                    conn.rollback()
                    sys.exit(f"aborted, nothing written: {c['bill']['identifier']}'s version did not read back as "
                             "new link first, old links unchanged")
        problems = compare_counts(before, counts(cur, jurisdiction), n)
        if problems:
            conn.rollback()
            sys.exit("aborted, nothing written: " + "; ".join(problems) + " (before the commit)")
    write_wayback(partial, p)
    try:
        conn.commit()
    except psycopg2.Error as e:
        sys.exit(f"database error during COMMIT: {str(e).strip()}; the outcome is UNKNOWN: read the database back before any "
                 f"retry; the way-back files are complete at {partial}")
    try:
        os.rename(partial, wayback)
    except OSError as e:
        sys.exit(f"COMMITTED, but the way-back directory could not take its name ({e}); it is complete at {partial}. "
                 "Do not run again: the commit is done")
    return before


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--state", required=True, choices=sorted(base.STATES), help="explicit state (only NH exists)")
    ap.add_argument("--session", default="2026")
    ap.add_argument("--scrapers", default=os.path.join(HERE, "openstates-scrapers"), help="openstates-scrapers checkout (#703/#706)")
    ap.add_argument("--pace", type=float, default=2.0, help="seconds between docket requests (default 2 = 30 a minute)")
    ap.add_argument("--commit", action="store_true", help="write (without it: a trial, nothing written)")
    ap.add_argument("--max-bills", type=int, help="cap on bills examined (required with --commit)")
    ap.add_argument("--expect-bills", type=int, help="the bills (links to add) the trial printed")
    ap.add_argument("--expect-links", type=int, help="the same number as links to add: one per bill")
    ap.add_argument("--confirm-db", help="the database name this run prints (required with --commit)")
    ap.add_argument("--list", dest="wayback", help="way-back directory (new; required with --commit)")
    args = ap.parse_args(argv)
    if args.commit:
        missing = [n for n, v in (("--max-bills", args.max_bills), ("--expect-bills", args.expect_bills),
                                  ("--expect-links", args.expect_links), ("--confirm-db", args.confirm_db),
                                  ("--list", args.wayback)) if v is None]
        if missing:
            ap.error(f"--commit needs {', '.join(missing)}")
    if args.wayback and (os.path.exists(args.wayback) or os.path.exists(f"{args.wayback}.partial")):
        ap.error(f"{args.wayback} already exists; an earlier way-back is never overwritten")

    scraper_cls = base.load_scraper(args.scrapers, "versions")
    for needed in ("billtext_introduced_pdf_url", "latest_billtext_pdf_url"):
        if not hasattr(scraper_cls, needed):
            sys.exit(f"aborted, nothing written: that scrapers checkout's NHBillScraper has no {needed} (needs #703 and #706)")
    core = load_core()
    jurisdiction = base.STATES[args.state]
    getter = DocketGetter(args.pace)
    conn = None
    try:
        conn = psycopg2.connect(base.DATABASE_URL) if base.DATABASE_URL else psycopg2.connect(**base.DB_CONFIG)
        dsn = conn.get_dsn_parameters()
        print(f"database: host={dsn.get('host')} dbname={dsn.get('dbname')}")
        if args.commit and args.confirm_db != dsn.get("dbname"):
            sys.exit(f"aborted, nothing written: --confirm-db {args.confirm_db!r} is not the database this run reached")
        conn.autocommit = False
        conn.set_session(readonly=True)  # planning (and the slow docket reads) never hold a write transaction
        with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
            cur.execute(BILLS_SQL, (jurisdiction, args.session))
            bills = [dict(r) for r in cur.fetchall()]
            cur.execute(VERSIONS_SQL, (jurisdiction, args.session))
            versions = [dict(r) for r in cur.fetchall()]
            cur.execute(LINKS_SQL, (jurisdiction, args.session))
            links = [dict(r) for r in cur.fetchall()]
            before = counts(cur, jurisdiction)
            cur.execute(LINK_KINDS_SQL, (jurisdiction,))
            pdf_aspx, billtext_pdf = cur.fetchone()
        conn.rollback()
        print("stored now: " + ", ".join(f"{k} {v}" for k, v in before.items())
              + f"; pdf.aspx links {pdf_aspx}; billText pdf links {billtext_pdf}")
        try:
            p = plan(bills, versions, links, scraper_cls, args.session, core, getter, args.max_bills)
        except Blocked as err:
            sys.exit(f"STOPPED, nothing written: {err}. The site answered a block; no retry. Do not run again until Ramon says so.")
        n = len(p["chosen"])
        intro = sum(1 for c in p["chosen"] if c["kind"] == "introduced")
        print(f"bills examined {p['examined']} (with dropdown links); docket requests {p['requests']}")
        for line in p["docket_failed"]:
            print(f"WARNING skipped: {line}")
        print("skipped: " + ", ".join(f"{k} {v}" for k, v in p["skipped"].items()))
        verb = "inserted" if args.commit else "would add"
        if args.commit:
            if args.expect_bills != n or args.expect_links != n:
                sys.exit(f"aborted, nothing written: {n} links to add, --expect-bills {args.expect_bills} --expect-links {args.expect_links}")
            if not n:
                sys.exit("aborted, nothing written: nothing to add")
            conn.set_session(readonly=False, isolation_level="READ COMMITTED")
            before = commit(conn, p, jurisdiction, args.wayback)
            with conn.cursor() as cur:  # a fresh read after the commit: the same stop rules, now loud rather than preventive
                after = counts(cur, jurisdiction)
                cur.execute(LINK_KINDS_SQL, (jurisdiction,))
                pdf_aspx_after, billtext_after = cur.fetchone()
            conn.rollback()
            problems = compare_counts(before, after, n)
            if problems or pdf_aspx_after != pdf_aspx:
                print("STOP: " + "; ".join(problems) + f"; pdf.aspx links {pdf_aspx} -> {pdf_aspx_after}", file=sys.stderr)
                sys.exit(1)
            print(f"{verb} {n} links ({intro} Introduced + {n - intro} from the docket); billText pdf links {billtext_pdf} -> "
                  f"{billtext_after}; pdf.aspx links {pdf_aspx} -> {pdf_aspx_after}; every other count equal ({after}); "
                  f"way back: {args.wayback}")
        else:
            print(f"{verb} {n} links ({intro} Introduced + {n - intro} from the docket); billText pdf links {billtext_pdf} -> "
                  f"{billtext_pdf + n}; pdf.aspx links {pdf_aspx} unchanged")
            print("Trial: nothing written.")
        print("read-back (run it on the replica after it syncs): SELECT count(*) FROM opencivicdata_billversionlink WHERE url ILIKE "
              "'%billText.aspx%' AND media_type = 'application/pdf' (NH 2026 versions), and open a few pills")
    except psycopg2.Error as err:
        sys.exit(f"database error: {str(err).strip()}; rolled back, nothing written")
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
