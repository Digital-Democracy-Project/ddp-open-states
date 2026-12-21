#!/usr/bin/env python3
"""
OPEN-1791: put the standard sponsorship words (`primary` / `cosponsor`) on the sponsorship rows already stored for California,
Indiana, Colorado and Nevada, which hold the legislature's own words (`author`, `coauthor`, `principal coauthor`, `sponsor`). HELD:
a production tool, not a scrape; a trial and a run each need Ramon's own words, run by the prod agent. No network at all.

Why a tool: openstates-core's bill importer now maps the words when it stores sponsorships (core PR OPEN-1791,
`openstates/utils/sponsor_words.py`), which fixes NEW data once a scrapers image carries it. An incremental scrape never re-reads
an old bill, and a full re-scrape of California, Colorado and Indiana is far heavier than this: the map is deterministic from the
stored word and the stored `primary` flag, so the stored rows can be updated in place.

What it does, for the states given (--states CA,IN,CO,NV):
  * the rule is core's own function `normalize_sponsorship(word, primary)`, IMPORTED (never copied), the same one the importer
    runs: `primary` / `cosponsor` rows are never touched; a co-author word -> `cosponsor`; any other word follows the row's flag
    (true -> `primary`, false -> `cosponsor`);
  * it UPDATEs `opencivicdata_billsponsorship.classification` and NOTHING ELSE of those rows (`primary` is not written: a row whose
    flag the rule would also change, a co-author word with `primary` true, aborts the run: none exists in the replica);
  * it never writes `opencivicdata_bill.updated_at` (an `updated_since` reader will not re-fetch these bills; the legislator
    sponsored-bills lists read the sponsorship table at request time, so they change at once. Whether to bump `updated_at` is a
    decision for Ramon, as in OPEN-1774's tool) and it does NOT write the bill-extras key `ddp_sponsor_original_words` that the
    importer writes for new data: the ORIGINAL word of every row is in `sponsorships_before.csv`.
  * heap order is irrelevant here: an in-place UPDATE of one column of rows addressed by id; no reader depends on the physical
    order of sponsorship rows, and no row is deleted or inserted.
  * idempotent: a second run finds no non-standard word and changes 0.

STOP RULES: before and after (inside the transaction, and again after the commit) it counts, for the states given, bills,
sponsorships (total and by word), versions, actions, vote events and person votes. Every count except the by-word split must be
equal, and the by-word split must be exactly what the plan says (each `old word -> new word` moved its rows); any other
difference rolls everything back and prints both counts. The rows are locked FOR UPDATE and re-read; if one changed since the
plan the run aborts, nothing written.

Trial (the default; a read-only session; writes nothing, prints counts by state and word -> new word):
    python3 fix-sponsor-words.py --states CA,IN,CO,NV
Run (`--commit` needs the cap, the exact count the trial printed, the database name, a NEW way-back directory):
    python3 fix-sponsor-words.py --states CA,IN,CO,NV --commit --max-rows N --expect-rows N --confirm-db DBNAME --list WAYBACK_DIR
Way back (`--list`): sponsorships_before.csv (id, bill_id, name, old word, primary: the ORIGINAL words are kept here), undo.sql
(one transaction: UPDATE ... SET classification = <old word> for each changed row). Run undo.sql only if nothing has rewritten
these rows since (a later scrape of the bill, with core's map, would give the same standard words again).
"""
import argparse
import csv
import importlib.util
import os
import re
import sys
from collections import Counter

import psycopg2
import psycopg2.extras

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)  # reuse: DB_CONFIG, DATABASE_URL (the one place the database settings are read)

JURISDICTION = "ocd-jurisdiction/country:us/state:{}/government"
STANDARD = ("primary", "cosponsor")
UNDO_CHUNK = 1000

ROWS_SQL = """
    SELECT sp.id::text, sp.bill_id, sp.name, sp.classification, sp."primary",
           upper(left(split_part(s.jurisdiction_id, 'state:', 2), 2))
    FROM opencivicdata_billsponsorship sp
    JOIN opencivicdata_bill b ON b.id = sp.bill_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = ANY(%s) AND sp.classification NOT IN ('primary', 'cosponsor')
    ORDER BY sp.id
"""
LOCK_SQL = ("SELECT id::text, bill_id, name, classification, \"primary\" FROM opencivicdata_billsponsorship "
            "WHERE id = ANY(%s::uuid[]) ORDER BY id FOR UPDATE")
UPDATE_SQL = "UPDATE opencivicdata_billsponsorship SET classification = %s WHERE id = ANY(%s::uuid[]) AND classification = %s"
BY_WORD_SQL = """
    SELECT sp.classification, count(*) FROM opencivicdata_billsponsorship sp
    JOIN opencivicdata_bill b ON b.id = sp.bill_id
    JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
    WHERE s.jurisdiction_id = ANY(%s) GROUP BY 1
"""
# the rows of every table this tool must not change, for the states given (jurisdictions passed as one array)
COUNT_SQL = {
    "bills": "SELECT count(*) FROM opencivicdata_bill b JOIN opencivicdata_legislativesession s "
             "ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
    "sponsorships": "SELECT count(*) FROM opencivicdata_billsponsorship sp JOIN opencivicdata_bill b ON b.id = sp.bill_id "
                    "JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
    "versions": "SELECT count(*) FROM opencivicdata_billversion v JOIN opencivicdata_bill b ON b.id = v.bill_id "
                "JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
    "actions": "SELECT count(*) FROM opencivicdata_billaction a JOIN opencivicdata_bill b ON b.id = a.bill_id "
               "JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
    "vote events": "SELECT count(*) FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession s "
                   "ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
    "person votes": "SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id "
                    "JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id WHERE s.jurisdiction_id = ANY(%s)",
}


def load_rule():
    """core's own rule (the importer runs the same function): never a copy here."""
    try:
        from openstates.utils.sponsor_words import normalize_sponsorship
    except ImportError as err:
        sys.exit(f"aborted, nothing written: openstates-core with OPEN-1791's openstates/utils/sponsor_words.py is not importable "
                 f"here ({err}); the map is imported from core, never copied")
    return normalize_sponsorship


def counts(cur, jurisdictions):
    """({table: rows}, Counter of sponsorship rows by word) for the jurisdictions."""
    out = {}
    for name, sql in COUNT_SQL.items():
        cur.execute(sql, (jurisdictions,))
        out[name] = cur.fetchone()[0]
    cur.execute(BY_WORD_SQL, (jurisdictions,))
    return out, Counter(dict(cur.fetchall()))


def plan(rows, rule):
    """[(id, bill_id, name, old word, primary, new word, state)] for the rows the rule changes, and the rows whose flag it would
    also change (the tool does not write the flag)."""
    changes, flag_changes = [], []
    for rid, bill_id, name, word, primary, state in rows:
        new_word, new_primary = rule(word, primary)
        if new_primary != primary:
            flag_changes.append((rid, word, primary))
        if new_word != word:
            changes.append((rid, bill_id, name, word, primary, new_word, state))
    return changes, flag_changes


def moved(changes):
    """Counter of (old word, new word) -> rows."""
    return Counter((c[3], c[5]) for c in changes)


def expected_by_word(before_by_word, changes):
    after = Counter(before_by_word)
    for (old, new), n in moved(changes).items():
        after[old] -= n
        after[new] += n
    return Counter({k: v for k, v in after.items() if v})


def compare(before, after, before_words, after_words, changes):
    """The problems (empty: none) between the counts before and after: every count equal, the word split exactly as planned."""
    problems = [f"{k}: {before[k]} -> {after[k]}" for k in before if before[k] != after[k]]
    want = expected_by_word(before_words, changes)
    if Counter({k: v for k, v in after_words.items() if v}) != want:
        problems.append(f"sponsorships by word: expected {dict(sorted(want.items()))}, found {dict(sorted(after_words.items()))}")
    return problems


def sql_text(value):
    return "'" + value.replace("'", "''") + "'"


def write_wayback(directory, changes):
    """Way-back files under `directory` (created here; the caller gives a .partial name and renames after the commit)."""
    os.makedirs(directory, exist_ok=False)
    with open(os.path.join(directory, "sponsorships_before.csv"), "x", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "bill_id", "name", "old_word", "primary"])
        w.writerows([c[0], c[1], c[2], c[3], str(c[4]).lower()] for c in changes)
    by_old_new = {}
    for c in changes:
        by_old_new.setdefault((c[3], c[5]), []).append(c[0])
    with open(os.path.join(directory, "undo.sql"), "x") as f:
        f.write("-- put each changed row's ORIGINAL word back (the words are in sponsorships_before.csv). One transaction.\n"
                "-- Run it only if nothing has rewritten these rows since.\n"
                "BEGIN;\n")
        for (old, new), ids in sorted(by_old_new.items()):
            for i in range(0, len(ids), UNDO_CHUNK):
                chunk = ", ".join(f"'{x}'" for x in ids[i:i + UNDO_CHUNK])
                f.write(f"UPDATE opencivicdata_billsponsorship SET classification = {sql_text(old)} "
                        f"WHERE classification = {sql_text(new)} AND id IN ({chunk});\n")
        f.write("COMMIT;\n")


def commit(conn, changes, jurisdictions, wayback):
    """One transaction: lock the rows, re-check them as planned, update classification only, check every stop-rule count."""
    ids = [c[0] for c in changes]
    partial = f"{wayback}.partial"
    with conn.cursor() as cur:
        cur.execute(LOCK_SQL, (ids,))
        now = {r[0]: r[1:] for r in cur.fetchall()}
        for c in changes:
            if now.get(c[0]) != (c[1], c[2], c[3], c[4]):
                conn.rollback()
                sys.exit(f"aborted, nothing written: sponsorship row {c[0]} changed or vanished since the plan")
        before, before_words = counts(cur, jurisdictions)
        by_pair = {}
        for c in changes:
            by_pair.setdefault((c[3], c[5]), []).append(c[0])
        for (old, new), pair_ids in sorted(by_pair.items()):
            cur.execute(UPDATE_SQL, (new, pair_ids, old))
            if cur.rowcount != len(pair_ids):
                conn.rollback()
                sys.exit(f"aborted, nothing written: {old!r} -> {new!r} updated {cur.rowcount} rows, planned {len(pair_ids)}")
        after, after_words = counts(cur, jurisdictions)
        problems = compare(before, after, before_words, after_words, changes)
        if problems:
            conn.rollback()
            sys.exit("aborted, nothing written (before the commit): " + "; ".join(problems) +
                     f"\n  counts before: {before} {dict(sorted(before_words.items()))}\n  counts after:  {after} "
                     f"{dict(sorted(after_words.items()))}")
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
    return before, before_words


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--states", required=True, help="comma-separated state codes, e.g. CA,IN,CO,NV")
    ap.add_argument("--commit", action="store_true", help="write (without it: a trial, nothing written)")
    ap.add_argument("--max-rows", type=int, help="cap on rows changed (required with --commit)")
    ap.add_argument("--expect-rows", type=int, help="the rows to change that the trial printed (required with --commit)")
    ap.add_argument("--confirm-db", help="the database name this run prints (required with --commit)")
    ap.add_argument("--list", dest="wayback", help="way-back directory (new; required with --commit)")
    args = ap.parse_args(argv)
    states = [s.strip().upper() for s in args.states.split(",") if s.strip()]
    if not states or any(not re.fullmatch(r"[A-Z]{2}", s) for s in states):
        ap.error("--states takes two-letter state codes, e.g. CA,IN,CO,NV")
    if args.commit:
        missing = [n for n, v in (("--max-rows", args.max_rows), ("--expect-rows", args.expect_rows),
                                  ("--confirm-db", args.confirm_db), ("--list", args.wayback)) if v is None]
        if missing:
            ap.error(f"--commit needs {', '.join(missing)}")
    if args.wayback and (os.path.exists(args.wayback) or os.path.exists(f"{args.wayback}.partial")):
        ap.error(f"{args.wayback} already exists; an earlier way-back is never overwritten")

    rule = load_rule()
    jurisdictions = [JURISDICTION.format(s.lower()) for s in states]
    conn = None
    try:
        conn = psycopg2.connect(base.DATABASE_URL) if base.DATABASE_URL else psycopg2.connect(**base.DB_CONFIG)
        dsn = conn.get_dsn_parameters()
        print(f"database: host={dsn.get('host')} dbname={dsn.get('dbname')}")
        if args.commit and args.confirm_db != dsn.get("dbname"):
            sys.exit(f"aborted, nothing written: --confirm-db {args.confirm_db!r} is not the database this run reached")
        conn.autocommit = False
        conn.set_session(readonly=True)  # planning never holds a write transaction
        with conn.cursor() as cur:
            cur.execute(ROWS_SQL, (jurisdictions,))
            rows = cur.fetchall()
            before, before_words = counts(cur, jurisdictions)
        conn.rollback()
        changes, flag_changes = plan(rows, rule)
        print("stored now: " + ", ".join(f"{k} {v}" for k, v in before.items())
              + "; sponsorships by word " + ", ".join(f"{k} {v}" for k, v in sorted(before_words.items())))
        by_state = Counter((c[6], c[3], c[4], c[5]) for c in changes)
        for (state, word, primary, new), rows_n in sorted(by_state.items()):
            print(f"  {state}: {word!r} (primary {str(primary).lower()}) -> {new!r}: {rows_n}")
        n = len(changes)
        print(f"rows to change: {n} (classification only; primary and bills.updated_at untouched)")
        if flag_changes:
            sys.exit(f"aborted, nothing written: {len(flag_changes)} rows hold a word whose rule would also change the primary flag "
                     f"(first: {flag_changes[0]}); this tool writes the word only: a decision for the owner")
        if args.commit:
            if args.expect_rows != n:
                sys.exit(f"aborted, nothing written: {n} rows to change, --expect-rows {args.expect_rows}")
            if n > args.max_rows:
                sys.exit(f"aborted, nothing written: {n} rows to change, over --max-rows {args.max_rows}")
            if not n:
                # a no-op way-back (header-only csv, an undo.sql with nothing in it) so the task runner, which requires undo.sql
                # of a commit run that reports success, ends this idempotent second run green too
                write_wayback(args.wayback, [])
                print("nothing to change (already standard): nothing written to the database")
                return
            conn.set_session(readonly=False, isolation_level="READ COMMITTED")
            before, before_words = commit(conn, changes, jurisdictions, args.wayback)
            with conn.cursor() as cur:  # a fresh read after the commit: the same stop rules, now loud rather than preventive
                after, after_words = counts(cur, jurisdictions)
            conn.rollback()
            problems = compare(before, after, before_words, after_words, changes)
            if problems:
                print("STOP: " + "; ".join(problems), file=sys.stderr)
                sys.exit(1)
            print(f"updated {n} rows; sponsorships by word now " + ", ".join(f"{k} {v}" for k, v in sorted(after_words.items()))
                  + f"; every other count equal ({after}); way back: {args.wayback}")
        else:
            print("Trial: nothing written.")
    except psycopg2.Error as err:
        sys.exit(f"database error: {str(err).strip()}; rolled back, nothing written")
    finally:
        if conn is not None:
            conn.close()


if __name__ == "__main__":
    main()
