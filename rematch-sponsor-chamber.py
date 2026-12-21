#!/usr/bin/env python3
"""
OPEN-1792: give the bill sponsors North Carolina stored with only a surname (Smith, Johnson, Jones, Jackson) the person the
bill's own chamber settles, by the same tie-break openstates-core's bill importer now applies when it stores a sponsor
(core PR OPEN-1792: `BillImporter._resolve_sponsor_in_bill_chamber`). HELD: a production tool, not a scrape; a trial and a run each
need Ramon's own words, run by the prod agent. No network at all.

NC only, by design: core applies this tie-break ONLY to a state whose ETL module declares `SPONSOR_SAME_CHAMBER_TIEBREAK = True`
(openstates/ddp_states/<st>.py; North Carolina alone, core PR OPEN-1792 "opt-in"), because in states where a bill's sponsor can be a
member of the OTHER chamber an ambiguous surname would be taken for the bill's own chamber's member. This tool applies the same rule to
the stored rows of that same one state (ALLOWED_STATES below); another state needs its own opt-in in core, with its own measured
cross-chamber rate, before it is added here. (North Carolina: 0 of 25,490 resolved person sponsorships are a single-chamber member
of the other chamber than the bill.)

The rule (core's, IMPORTED and run, never copied into SQL here): for a stored sponsorship with no person, whose bare name the
session's members of BOTH chambers share (core's plain session lookup leaves it ambiguous), look the name up again among the
members of the BILL's own chamber (upper or lower) in the bill's session, and take the person only if exactly one fits. A name
two members of that chamber share stays blank; a name the plain session lookup resolves, or that fits nobody, is not touched.
The tool calls the importer's own `resolve_person` and `_resolve_sponsor_in_bill_chamber` through core's Django models, so it
cannot disagree with the importer (name, other name and family name match, the session window, the current-member tie-break);
the Django connection is put in a read-only session, and every write below goes through its own psycopg2 transaction.

What it does (--state NC):
  * UPDATEs `opencivicdata_billsponsorship.person_id` and NOTHING ELSE, only of rows of that state that are person-type, have
    no person, and whose name resolves to exactly one person by the rule above;
  * never writes `opencivicdata_bill.updated_at` (an `updated_since` reader will not re-fetch these bills; the legislator
    sponsored-bills lists read the sponsorship table at request time, so they change at once. Whether to bump `updated_at` is a
    decision for Ramon, the same as OPEN-1774's, OPEN-1790's and OPEN-1791's tools);
  * idempotent: a second run finds no such row and changes 0.

STOP RULES: before and after (inside the transaction, and again after the commit) it counts, for the state, bills, sponsorships
(total, with a person, without), versions, actions, vote events and person votes. Every count except the with/without split must
be equal, and the split must move by exactly the planned rows (with +N, without -N); any other difference rolls everything back
and prints both counts. The rows are locked FOR UPDATE and re-read; if one changed since the plan the run aborts, nothing written.

Trial (the default; writes nothing; prints, by session, chamber and name, who each would resolve to or why it stays blank):
    python3 rematch-sponsor-chamber.py --state NC
Run (`--commit` needs the cap, the exact count the trial printed, the database name, a NEW way-back directory):
    python3 rematch-sponsor-chamber.py --state NC --commit --max-rows N --expect-rows N --confirm-db DBNAME --list WAYBACK_DIR
Way back (`--list`): sponsorships_before.csv (id, bill_id, name, person_id before (empty), person_id after), undo.sql (one
transaction: UPDATE ... SET person_id = NULL for each changed row, only where it still holds the person this run set).
"""
import argparse
import csv
import importlib.util
import os
import sys
from collections import Counter, defaultdict
from urllib.parse import quote

import psycopg2

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # reuse: DB_CONFIG, DATABASE_URL (the one place the database settings are read)

ALLOWED_STATES = ("NC",)
JURISDICTION = "ocd-jurisdiction/country:us/state:{}/government"
UNDO_CHUNK = 1000

ROWS_SQL = """
    SELECT sp.id::text, sp.bill_id, sp.name, s.identifier, b.from_organization_id
    FROM opencivicdata_billsponsorship sp
    JOIN opencivicdata_bill b ON b.id = sp.bill_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = %s AND sp.person_id IS NULL AND sp.entity_type = 'person'
    ORDER BY sp.id
"""
LOCK_SQL = ("SELECT id::text, bill_id, name, person_id FROM opencivicdata_billsponsorship "
            "WHERE id = ANY(%s::uuid[]) ORDER BY id FOR UPDATE")
UPDATE_SQL = ("UPDATE opencivicdata_billsponsorship SET person_id = %s "
              "WHERE id = ANY(%s::uuid[]) AND person_id IS NULL AND entity_type = 'person'")
_JOIN = ("JOIN opencivicdata_bill b ON b.id = {t}.bill_id JOIN opencivicdata_legislativesession s "
         "ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = %s")
# the rows of every table this tool must not change, for the state given
COUNT_SQL = {
    "bills": "SELECT count(*) FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s "
             "ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = %s",
    "sponsorships": "SELECT count(*) FROM opencivicdata_billsponsorship sp " + _JOIN.format(t="sp"),
    "versions": "SELECT count(*) FROM opencivicdata_billversion v " + _JOIN.format(t="v"),
    "actions": "SELECT count(*) FROM opencivicdata_billaction a " + _JOIN.format(t="a"),
    "vote events": "SELECT count(*) FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession s "
                   "ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
    "person votes": "SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id "
                    "JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = %s",
}
WITH_SQL = ("SELECT count(*) FILTER (WHERE sp.person_id IS NOT NULL), count(*) FILTER (WHERE sp.person_id IS NULL) "
            "FROM opencivicdata_billsponsorship sp " + _JOIN.format(t="sp"))
SPLIT = ("sponsorships with a person", "sponsorships without a person")


def database_url():
    """The one connection string for psycopg2 and for core's Django (the same database, never two)."""
    if base.DATABASE_URL:
        return base.DATABASE_URL
    c = base.DB_CONFIG
    return f"postgres://{quote(str(c['user']))}:{quote(str(c['password']))}@{c['host']}:{c['port']}/{c['dbname']}"


def load_core(url):
    """core's own importer and models, on the same database, in a read-only session: never a copy of the rule."""
    os.environ["DATABASE_URL"] = url
    try:
        from openstates.utils.django import init_django
        init_django()
        from django.db import connection
        from openstates.importers import BillImporter
        from openstates.data.models import Person
        from openstates.utils import _make_pseudo_id
    except ImportError as err:
        sys.exit(f"aborted, nothing written: openstates-core is not importable here ({err}); the rule is core's own method, "
                 f"never a copy")
    if not hasattr(BillImporter, "_resolve_sponsor_in_bill_chamber"):
        sys.exit("aborted, nothing written: this openstates-core does not carry OPEN-1792's "
                 "BillImporter._resolve_sponsor_in_bill_chamber")
    with connection.cursor() as cur:
        cur.execute("SET default_transaction_read_only = on")
    return BillImporter, Person, _make_pseudo_id


def counts(cur, jurisdiction):
    """{count name: rows} for the state: the unchanged tables and the with/without-person split."""
    out = {}
    for name, sql in COUNT_SQL.items():
        cur.execute(sql, (jurisdiction,))
        out[name] = cur.fetchone()[0]
    cur.execute(WITH_SQL, (jurisdiction,))
    out[SPLIT[0]], out[SPLIT[1]] = cur.fetchone()
    return out


def decide(rows, jurisdiction):
    """Run core's rule over the stored rows. Returns (changes, report): changes = [(id, bill_id, name, person id)] for rows
    that resolve to exactly one person; report = Counter of (session, chamber, name, outcome) -> rows, where outcome is
    'resolves to <person name>' or why the row stays as it is."""
    BillImporter, Person, make_pseudo_id = load_core(database_url())
    importer = BillImporter(jurisdiction)
    names = {}
    answers = {}  # (name, session, organization) -> (person id or None, outcome text)
    changes, report = [], Counter()
    for rid, bill_id, name, session_identifier, org_id in rows:
        chamber = importer._organization_classification(org_id) or "no chamber"  # core's own cached lookup
        key = (name, session_identifier, org_id)
        if key not in answers:
            session = importer.get_session(session_identifier)
            pseudo = make_pseudo_id(name=name)
            plain = importer.resolve_person(pseudo, session.start_date, session.end_date)
            session_key = (pseudo, session.start_date, session.end_date, None, None)
            if plain is not None:
                answers[key] = (None, "not touched: the plain session lookup already resolves it (a re-scrape stores it)")
            elif session_key not in importer.ambiguous_people:
                answers[key] = (None, "not touched: no member of the session fits the name")
            else:
                found = importer._resolve_sponsor_in_bill_chamber(pseudo, session, org_id)
                if found is not None:
                    if found not in names:
                        names[found] = Person.objects.get(id=found).name
                    answers[key] = (found, f"resolves to {names[found]}")
                elif chamber not in ("upper", "lower"):
                    answers[key] = (None, "stays blank: the bill has no chamber of its own")
                else:
                    cands = importer.ambiguous_people.get((pseudo, session.start_date, session.end_date, chamber, None))
                    answers[key] = (None, f"stays blank: {len(cands[0])} {chamber} members fit the name" if cands
                                    else f"stays blank: no {chamber} member fits the name")
        person_id, outcome = answers[key]
        report[(session_identifier, chamber, name, outcome)] += 1
        if person_id is not None:
            changes.append((rid, bill_id, name, person_id))
    return changes, report


def compare(before, after, changes):
    """The problems (empty: none) between the counts before and after: every count equal, the split moved by the planned rows."""
    n = len(changes)
    problems = [f"{k}: {before[k]} -> {after[k]}" for k in before if k not in SPLIT and before[k] != after[k]]
    if after[SPLIT[0]] != before[SPLIT[0]] + n or after[SPLIT[1]] != before[SPLIT[1]] - n:
        problems.append(f"sponsorships with/without a person: expected {before[SPLIT[0]] + n}/{before[SPLIT[1]] - n}, "
                        f"found {after[SPLIT[0]]}/{after[SPLIT[1]]}")
    return problems


def sql_text(value):
    return "'" + value.replace("'", "''") + "'"


def write_wayback(directory, changes):
    """Way-back files under `directory` (created here; the caller gives a .partial name and renames after the commit)."""
    os.makedirs(directory, exist_ok=False)
    with open(os.path.join(directory, "sponsorships_before.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "bill_id", "name", "person_id_before", "person_id_after"])
        w.writerows([c[0], c[1], c[2], "", c[3]] for c in changes)
    by_person = defaultdict(list)
    for c in changes:
        by_person[c[3]].append(c[0])
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write("-- put each changed row's person back to NULL (the rows are in sponsorships_before.csv). One transaction.\n"
                "-- A row is put back only while it still holds the person this run set.\n"
                "BEGIN;\n")
        for person, ids in sorted(by_person.items()):
            for i in range(0, len(ids), UNDO_CHUNK):
                chunk = ", ".join(f"'{x}'" for x in ids[i:i + UNDO_CHUNK])
                f.write(f"UPDATE opencivicdata_billsponsorship SET person_id = NULL "
                        f"WHERE person_id = {sql_text(person)} AND id IN ({chunk});\n")
        f.write("COMMIT;\n")


def commit(conn, changes, jurisdiction, wayback):
    """One transaction: lock the rows, re-check them as planned, update person_id only, check every stop-rule count."""
    ids = [c[0] for c in changes]
    partial = f"{wayback}.partial"
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (ids,))
        now = {r[0]: r[1:] for r in cur.fetchall()}
        for c in changes:
            if now.get(c[0]) != (c[1], c[2], None):
                conn.rollback()
                sys.exit(f"aborted, nothing written: sponsorship row {c[0]} changed or vanished since the plan")
        before = counts(cur, jurisdiction)
        by_person = defaultdict(list)
        for c in changes:
            by_person[c[3]].append(c[0])
        for person, person_ids in sorted(by_person.items()):
            cur.execute(UPDATE_SQL, (person, person_ids))
            if cur.rowcount != len(person_ids):
                conn.rollback()
                sys.exit(f"aborted, nothing written: person {person} updated {cur.rowcount} rows, planned {len(person_ids)}")
        after = counts(cur, jurisdiction)
        problems = compare(before, after, changes)
        if problems:
            conn.rollback()
            sys.exit("aborted, nothing written (before the commit): " + "; ".join(problems)
                     + f"\n  counts before: {before}\n  counts after:  {after}")
    write_wayback(partial, changes)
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
    ap.add_argument("--state", required=True, help="state code (NC)")
    ap.add_argument("--commit", action="store_true", help="write (without it: a trial, nothing written)")
    ap.add_argument("--max-rows", type=int, help="cap on rows changed (required with --commit)")
    ap.add_argument("--expect-rows", type=int, help="the rows to change that the trial printed (required with --commit)")
    ap.add_argument("--confirm-db", help="the database name this run prints (required with --commit)")
    ap.add_argument("--list", dest="wayback", help="way-back directory (new; required with --commit)")
    args = ap.parse_args(argv)
    state = args.state.strip().upper()
    if state not in ALLOWED_STATES:
        ap.error(f"--state takes one of {', '.join(ALLOWED_STATES)}")
    if args.commit:
        missing = [n for n, v in (("--max-rows", args.max_rows), ("--expect-rows", args.expect_rows),
                                  ("--confirm-db", args.confirm_db), ("--list", args.wayback)) if v is None]
        if missing:
            ap.error(f"--commit needs {', '.join(missing)}")
    if args.wayback and (os.path.exists(args.wayback) or os.path.exists(f"{args.wayback}.partial")):
        ap.error(f"{args.wayback} already exists; an earlier way-back is never overwritten")

    jurisdiction = JURISDICTION.format(state.lower())
    conn = None
    try:
        conn = psycopg2.connect(database_url())
        dsn = conn.get_dsn_parameters()
        print(f"database: host={dsn.get('host')} dbname={dsn.get('dbname')}")
        if args.commit and args.confirm_db != dsn.get("dbname"):
            sys.exit(f"aborted, nothing written: --confirm-db {args.confirm_db!r} is not the database this run reached")
        conn.autocommit = False
        conn.set_session(readonly=True)  # planning never holds a write transaction
        with conn.cursor() as cur:
            cur.execute(ROWS_SQL, (jurisdiction,))
            rows = cur.fetchall()
            before = counts(cur, jurisdiction)
        conn.rollback()
        changes, report = decide(rows, jurisdiction)
        print("stored now: " + ", ".join(f"{k} {v}" for k, v in before.items()))
        for (session, chamber, name, outcome), n in sorted(report.items(), key=lambda kv: (kv[0][0], kv[0][1], -kv[1], kv[0][2])):
            print(f"  {state} {session} {chamber} bills, {name!r}: {n} rows {outcome}")
        n = len(changes)
        print(f"rows to change: {n} (person_id only; bills.updated_at untouched); "
              f"rows left without a person in {state}: {before[SPLIT[1]] - n} of {before['sponsorships']}")
        if args.commit:
            if args.expect_rows != n:
                sys.exit(f"aborted, nothing written: {n} rows to change, --expect-rows {args.expect_rows}")
            if n > args.max_rows:
                sys.exit(f"aborted, nothing written: {n} rows to change, over --max-rows {args.max_rows}")
            if not n:
                # a no-op way-back (header-only csv, an undo.sql with nothing in it) so the task runner, which requires undo.sql
                # of a commit run that reports success, ends this idempotent second run green too
                write_wayback(args.wayback, [])
                print("nothing to change (nothing left to match): nothing written to the database")
                return
            conn.set_session(readonly=False, isolation_level="READ COMMITTED")
            before = commit(conn, changes, jurisdiction, args.wayback)
            with conn.cursor() as cur:  # a fresh read after the commit: the same stop rules, now loud rather than preventive
                after = counts(cur, jurisdiction)
            conn.rollback()
            problems = compare(before, after, changes)
            if problems:
                print("STOP: the commit IS done (the way-back files are at " + args.wayback + "); the fresh read after it differs from the plan: "
                      + "; ".join(problems), file=sys.stderr)
                sys.exit(1)
            print(f"updated {n} rows; now {after[SPLIT[0]]} sponsorships with a person, {after[SPLIT[1]]} without "
                  f"of {after['sponsorships']}; every other count equal ({after}); way back: {args.wayback}")
        else:
            print("Trial: nothing written.")
    except psycopg2.Error as err:
        sys.exit(f"database error: {str(err).strip()}; rolled back, nothing written")
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
