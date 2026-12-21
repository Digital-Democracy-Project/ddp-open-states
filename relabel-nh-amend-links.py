#!/usr/bin/env python3
"""
OPEN-1790: mark New Hampshire's 2026 amendment links as web pages (`text/html`), so the archive can store their text.
HELD: a production tool, not a scrape; it runs only on Ramon's own words (a trial, then a run), by the prod agent.

Why a tool: 243 amendment versions of NH 2026 (`billText.aspx?sy=2026&txtFormat=amend&id=<amendment number>`) are stored with
media type `application/pdf`, but the address answers a web page (HTML), so the archive step finds no text for them (they are the
8.1% of NH 2026 versions without a stored document). 2026 is no longer scraped (since 2026-12-16 only 2027 is), so no scrape will
correct them. Ramon (/ask-me 2026-12-21): "Accept (1) only; build the relabel tool for (2)".

What it does: sets `opencivicdata_billversionlink.media_type` to `text/html` on the link rows that are ALL of: in a New Hampshire
bill of the session (default 2026), on the NH legislature host (`https://gc.nh.gov/`), an address with the query parameter
`txtFormat=amend` exactly (`?` or `&` before it; `&`, `#` or the end after it, so `txtFormat=amendment` is not matched), and
media type `application/pdf` now. That WHERE matches nothing else (the second run matches 0). It writes that one column of those rows
and nothing else: no bill, version, vote, action, sponsor or document row, and NEVER `bills.updated_at` (an `updated_since` reader will
not re-fetch these bills; the amendment's media type is read at request time; same choice the widen tool recorded). NO network at all:
database only (no docket or page fetch), so the live-fetch rules do not apply.

PHYSICAL ORDER (OPEN-1774's lesson). A reader with no ORDER BY gets a version's links in the table's physical order. An UPDATE writes a
new row version (it may land on another page), so the touched row's position can change. It does NOT matter here, and the tool
enforces it: each of the 243 versions holds this ONE link and no other (measured on the Mac copy: 243 versions with exactly 1 link),
so there is no order to disturb. A version that holds another link is counted in the trial and ABORTS the run (nothing written).
Nothing references a link id (the id does not change in an UPDATE); `opencivicdata_searchablebill.version_link_id` is not touched.

A link whose address already has a stored document aborts the run too (the archive delta would not be N).
STOP RULES: before and after (inside the transaction, and again after the commit) it counts NH bills, versions, vote events, person
votes, actions, sponsorships, stored documents (NH host) and link rows by media type. Everything must be equal except the link media
types: exactly N fewer `application/pdf`, exactly N more `text/html`, link rows in total equal. Any other difference aborts, rolls back,
and prints both counts. The rows are locked FOR UPDATE and re-read (must still be the planned rows). One transaction.

Trial (the default; a read-only session; writes nothing; prints the stored counts, the rows to relabel and the expected counts):
    python3 relabel-nh-amend-links.py --state NH [--session 2026]
Run (`--commit` needs the cap, the exact count the trial printed, the database name, a NEW way-back directory):
    python3 relabel-nh-amend-links.py --state NH --commit --max-rows K --expect-rows N --confirm-db DBNAME --list WAYBACK_DIR
Way back (`--list`): links_before.csv (the rows as they were), links_after.csv (as read back after the update), undo.sql (one
transaction: puts `application/pdf` back on exactly those rows, each only if it still reads `text/html` with its address and version).
"""
import argparse
import csv
import importlib.util
import os
import sys

import psycopg2
import psycopg2.extras

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # reuse: STATES, DB_CONFIG, DATABASE_URL

FROM_MEDIA = "application/pdf"
TO_MEDIA = "text/html"

# the one WHERE: state, session, host, address shape, current media type (the UPDATE repeats it, so it can match nothing else)
MATCH = ("s.jurisdiction_id = %s AND s.identifier = %s AND l.url LIKE 'https://gc.nh.gov/%%' "
         "AND l.url ~* '[?&]txtFormat=amend(&|#|$)' AND l.media_type = 'application/pdf'")
PLAN_SQL = (
    "SELECT l.id, l.version_id, l.media_type, l.url, b.identifier, "
    "(SELECT count(*) FROM opencivicdata_billversionlink o WHERE o.version_id = l.version_id AND o.id <> l.id) AS other_links, "
    "EXISTS (SELECT 1 FROM ddp_bill_version_document d WHERE d.source_url = l.url) AS has_document "
    "FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id "
    "JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
    f"WHERE {MATCH} ORDER BY l.id"
)
LOCK_SQL = "SELECT id FROM opencivicdata_billversionlink WHERE id = ANY(%s::uuid[]) FOR UPDATE"
# the versions too: a concurrent insert of a second link takes a key-share lock on its version and waits (the "no other link" rule holds to the commit)
LOCK_VERSIONS_SQL = "SELECT id FROM opencivicdata_billversion WHERE id = ANY(%s::uuid[]) FOR UPDATE"
BY_IDS_SQL = ("SELECT id, version_id, media_type, url FROM opencivicdata_billversionlink WHERE id = ANY(%s::uuid[]) ORDER BY id")
OTHERS_SQL = ("SELECT count(*) FROM opencivicdata_billversionlink WHERE version_id = ANY(%s::uuid[]) AND NOT (id = ANY(%s::uuid[]))")
# the ONLY write: one column, only rows that still match the whole WHERE (state and session are fixed by the ids the plan chose)
UPDATE_SQL = ("UPDATE opencivicdata_billversionlink SET media_type = 'text/html' WHERE id = ANY(%s::uuid[]) "
              "AND media_type = 'application/pdf' AND url LIKE 'https://gc.nh.gov/%%' AND url ~* '[?&]txtFormat=amend(&|#|$)'")

_NH_BILL = ("JOIN opencivicdata_bill b ON b.id = {t}.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
            "WHERE s.jurisdiction_id = %s")
COUNT_SQL = {  # every NH table the tool must not change (plus the link rows, whose media types may)
    "bills": "SELECT count(*) FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
             "WHERE s.jurisdiction_id = %s",
    "versions": "SELECT count(*) FROM opencivicdata_billversion v " + _NH_BILL.format(t="v"),
    "actions": "SELECT count(*) FROM opencivicdata_billaction a " + _NH_BILL.format(t="a"),
    "sponsorships": "SELECT count(*) FROM opencivicdata_billsponsorship p " + _NH_BILL.format(t="p"),
    "vote events": "SELECT count(*) FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession s "
                   "ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
    "person votes": "SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id "
                    "JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
    "documents": "SELECT count(*) FROM ddp_bill_version_document WHERE source_url LIKE 'https://gc.nh.gov/%'",  # no bill_id: prod lacks it
    "links": "SELECT count(*) FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id "
             "JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
             "WHERE s.jurisdiction_id = %s",
}
UNCHANGED = ("bills", "versions", "actions", "sponsorships", "vote events", "person votes", "documents", "links")
TYPES_SQL = ("SELECT l.media_type, count(*) FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id "
             "JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id "
             "WHERE s.jurisdiction_id = %s GROUP BY l.media_type")


def counts(cur, jurisdiction):
    """Every stop-rule count, plus the link rows by media type."""
    out = {}
    for name, sql in COUNT_SQL.items():
        cur.execute(sql, (jurisdiction,) if "%s" in sql else None)
        out[name] = cur.fetchone()[0]
    cur.execute(TYPES_SQL, (jurisdiction,))
    out["types"] = {m: c for m, c in cur.fetchall()}
    return out


def compare_counts(before, after, n):
    """The differences from "unchanged except N link rows moved from application/pdf to text/html"; empty when nothing else moved."""
    problems = [f"{k}: {before[k]} -> {after[k]}" for k in UNCHANGED if before[k] != after[k]]
    want = dict(before["types"])
    want[FROM_MEDIA] = want.get(FROM_MEDIA, 0) - n
    want[TO_MEDIA] = want.get(TO_MEDIA, 0) + n
    want = {k: v for k, v in want.items() if v}
    got = {k: v for k, v in after["types"].items() if v}
    if got != want:
        problems.append(f"link media types: {before['types']} -> {after['types']}, expected {want}")
    return problems


def plan(rows):
    """The rows to relabel, and the counts that decide whether it is safe. Reads only what it is given."""
    return dict(rows=rows, others=sum(1 for r in rows if r["other_links"]), with_document=sum(1 for r in rows if r["has_document"]),
                versions=len({r["version_id"] for r in rows}))


def write_wayback(directory, rows, after_rows):
    """Way-back files under `directory` (the caller gives a .partial name and renames after the commit)."""
    os.makedirs(directory, exist_ok=False)
    for name, data in (("links_before.csv", [(r["id"], r["version_id"], r["media_type"], r["url"]) for r in rows]),
                       ("links_after.csv", after_rows)):
        with open(os.path.join(directory, name), "x", newline="") as f:
            w = csv.writer(f)
            w.writerow(["link_id", "version_id", "media_type", "url"])
            w.writerows(data)
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write("-- puts application/pdf back on exactly the rows this run relabelled, each only if it still reads text/html with its address.\n"
                "-- One transaction. Order is untouched (each version holds this one link). Run it only if nothing has rewritten them since.\n"
                "BEGIN;\n")
        for r in rows:
            url = r["url"].replace("'", "''")
            f.write(f"UPDATE opencivicdata_billversionlink SET media_type = '{r['media_type']}' WHERE id = '{r['id']}' "
                    f"AND version_id = '{r['version_id']}' AND media_type = '{TO_MEDIA}' AND url = '{url}';\n")
        f.write("COMMIT;\n")


def commit(conn, p, jurisdiction, wayback):
    """One transaction: lock the rows, re-check them, update the one column, read back, check every stop-rule count, commit."""
    rows = p["rows"]
    ids = [r["id"] for r in rows]
    versions = sorted({r["version_id"] for r in rows})
    partial = f"{wayback}.partial"
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (ids,))
        cur.execute(LOCK_VERSIONS_SQL, (versions,))
        cur.execute(BY_IDS_SQL, (ids,))
        now = {(str(i), str(v), m, u) for i, v, m, u in cur.fetchall()}
        if now != {(str(r["id"]), str(r["version_id"]), r["media_type"], r["url"]) for r in rows}:
            conn.rollback()
            sys.exit("aborted, nothing written: the planned link rows changed since the plan")
        cur.execute(OTHERS_SQL, (versions, ids))
        if cur.fetchone()[0]:
            conn.rollback()
            sys.exit("aborted, nothing written: a version of these links holds another link (the order of its links could change)")
        before = counts(cur, jurisdiction)
        cur.execute(UPDATE_SQL, (ids,))
        if cur.rowcount != len(ids):
            conn.rollback()
            sys.exit(f"aborted, nothing written: updated {cur.rowcount} link rows, planned {len(ids)}")
        cur.execute(BY_IDS_SQL, (ids,))
        after_rows = [(str(i), str(v), m, u) for i, v, m, u in cur.fetchall()]
        planned = {str(r["id"]): (str(r["version_id"]), r["url"]) for r in rows}
        if len(after_rows) != len(rows) or any(m != TO_MEDIA or planned.get(i) != (v, u) for i, v, m, u in after_rows):
            conn.rollback()
            sys.exit("aborted, nothing written: the rows did not read back as text/html with their address and version unchanged")
        problems = compare_counts(before, counts(cur, jurisdiction), len(ids))
        if problems:
            conn.rollback()
            sys.exit("aborted, nothing written: " + "; ".join(problems) + " (before the commit)")
    write_wayback(partial, rows, after_rows)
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
    ap.add_argument("--commit", action="store_true", help="write (without it: a trial, nothing written)")
    ap.add_argument("--max-rows", type=int, help="cap on link rows to relabel (required with --commit)")
    ap.add_argument("--expect-rows", type=int, help="the rows to relabel the trial printed")
    ap.add_argument("--confirm-db", help="the database name this run prints (required with --commit)")
    ap.add_argument("--list", dest="wayback", help="way-back directory (new; required with --commit)")
    args = ap.parse_args(argv)
    if args.commit:
        missing = [n for n, v in (("--max-rows", args.max_rows), ("--expect-rows", args.expect_rows),
                                  ("--confirm-db", args.confirm_db), ("--list", args.wayback)) if v is None]
        if missing:
            ap.error(f"--commit needs {', '.join(missing)}")
    if args.wayback and (os.path.exists(args.wayback) or os.path.exists(f"{args.wayback}.partial")):
        ap.error(f"{args.wayback} already exists; an earlier way-back is never overwritten")

    jurisdiction = base.STATES[args.state]
    conn = None
    try:
        conn = psycopg2.connect(base.DATABASE_URL) if base.DATABASE_URL else psycopg2.connect(**base.DB_CONFIG)
        dsn = conn.get_dsn_parameters()
        print(f"database: host={dsn.get('host')} dbname={dsn.get('dbname')}")
        if args.commit and args.confirm_db != dsn.get("dbname"):
            sys.exit(f"aborted, nothing written: --confirm-db {args.confirm_db!r} is not the database this run reached")
        conn.autocommit = False
        conn.set_session(readonly=True)  # planning never holds a write transaction
        with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
            cur.execute(PLAN_SQL, (jurisdiction, args.session))
            p = plan([dict(r) for r in cur.fetchall()])
            before = counts(cur, jurisdiction)
        conn.rollback()
        n = len(p["rows"])
        print("stored now: " + ", ".join(f"{k} {before[k]}" for k in UNCHANGED) + f"; link rows by media type {before['types']}")
        print(f"amendment links to relabel {FROM_MEDIA} -> {TO_MEDIA}: {n} (in {p['versions']} versions); versions that hold another "
              f"link: {p['others']}; links whose address already has a stored document: {p['with_document']}")
        for r in p["rows"]:
            print(f"  {r['identifier']}\t{r['version_id']}\t{r['url']}")
        if args.commit:
            if args.expect_rows != n or args.max_rows < n:
                sys.exit(f"aborted, nothing written: {n} rows to relabel, --expect-rows {args.expect_rows} --max-rows {args.max_rows}")
            if not n:
                sys.exit("aborted, nothing written: nothing to relabel")
            if p["others"]:
                sys.exit(f"aborted, nothing written: {p['others']} of these links share their version with another link")
            if p["with_document"]:
                sys.exit(f"aborted, nothing written: {p['with_document']} of these links already have a stored document "
                         "(the expected archive result would differ; read them first)")
            conn.set_session(readonly=False, isolation_level="READ COMMITTED")
            before = commit(conn, p, jurisdiction, args.wayback)
            with conn.cursor() as cur:  # a fresh read after the commit: the same stop rules, now loud rather than preventive
                after = counts(cur, jurisdiction)
            conn.rollback()
            problems = compare_counts(before, after, n)
            if problems:
                print("STOP: " + "; ".join(problems), file=sys.stderr)
                sys.exit(1)
            print(f"relabelled {n} links to {TO_MEDIA}; link media types {before['types']} -> {after['types']}; every other count "
                  f"equal; way back: {args.wayback}")
        else:
            print(f"would relabel {n} links; link media types {before['types']} -> "
                  f"{ {**before['types'], FROM_MEDIA: before['types'].get(FROM_MEDIA, 0) - n, TO_MEDIA: before['types'].get(TO_MEDIA, 0) + n} }")
            print("Trial: nothing written.")
        print("read-back (run it on the replica after it syncs): SELECT media_type, count(*) FROM opencivicdata_billversionlink l JOIN "
              "opencivicdata_billversion v ON v.id = l.version_id JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN "
              "opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.identifier = '2026' AND s.jurisdiction_id "
              "LIKE '%state:nh%' AND l.url ILIKE '%txtFormat=amend%' GROUP BY 1 (expect text/html 243 and no application/pdf); then "
              "the archive step (ddp-sync manual archive trigger for NH) stores the text")
    except psycopg2.Error as err:
        sys.exit(f"database error: {str(err).strip()}; rolled back, nothing written")
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
