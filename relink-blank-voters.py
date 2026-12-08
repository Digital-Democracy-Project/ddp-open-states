#!/usr/bin/env python3
"""
Fill voter_id on stored state roll-call votes that were imported before the person they name was in the database,
only where exactly one legislator could have cast them (OPEN-611).

Why: a vote row whose voter could not be matched at import is stored with voter_id NULL, and an incremental scrape
never re-imports an old roll call, so the row stays blank after the people data is fixed (an `other_names` entry, a
term) even though a new import would link it. Such a vote drops out of the legislator's page and scorecard.

How (copied from archive/person-matching-fixes/fix-open116-blank-voter-id-same-surname-backfill.py, as PRIMITIVES.md
says to): for every blank row of a case, the people who match the roll call's name -- by name, other name or family
name, case-insensitive, as core's resolve_person() matches -- AND held a seat in that chamber of that state ON THE
VOTE'S OWN DATE are read straight from the membership table. The row is filled only if there is exactly one such
person and that person is not already a voter on the same roll call. Anything else is left blank and reported. It
never touches a row that has a voter, never deletes, and never guesses from who holds the seat now.

Cases (OPEN-611, read on the production replica 2026-11-17):
  wa lower "Hunt"            673  Victoria Hunt; her House term reached the database (2026-10-25) after the votes
  ma lower "Garcia"            8  Judith García; her "Garcia" other name loaded after the votes (2026-08-23)
  mi lower "Myers-Phillips"   11  Tonya Phillips; the "Myers-Phillips" other name (2026-08-26) loaded after the votes
  fl lower "Garcia"          469  Alina García; needs people #27 ("Garcia" other name) loaded first, else 0 fill
  nc lower "Helfrich"        807  Beth Gardner Helfrich (House since 2025-01-01; 2025: 802, 2025E1: 5); needs people #22
                                  (OPEN-233, "Helfrich" other name) loaded first, else 0 fill. Added 2026-11-17 (Ramon:
                                  "Fold into OPEN-611")
  nc upper "Tillett"           5  Jerry Tillett (Senate since 2026-09-03; the 2026-11-17 votes of session 2025). No
                                  people change: his family name matches. The import skipped him because session
                                  2025's stored end date (2026-07-01) is before his start; the source fix is that
                                  date (OPEN-765). Commit only after OPEN-765 is live: a re-import under the old date
                                  blanks them again. Added 2026-11-22 (Ramon: "Yes, build it", "Yes, fix the end date")
  sd upper "Nelson (Lauren)" 356  Lauren Nelson (Senate district 18, since 2025-01-14); needs people #74 (OPEN-1259,
                                  the "Nelson (Lauren)" other name) loaded first, else 0 fill. SD's first scrape stored
                                  the 356 rows blank because her file lacked that form (the legislature prints
                                  "Surname (First)" where a surname is shared; four Nelsons). Added 2026-12-03
  nd lower "Michael Motschenbacher" 1174  Mike Motschenbacher (House district 47; 69: 1157, 69S1: 12, 69S2: 5); needs
                                  people #136 (OPEN-1332, the "Michael Motschenbacher" other name) loaded first, else 0
                                  fill. ND's roll calls print his legal first name, his file carried only "Mike".
                                  Added 2026-12-06
  ak lower "Rauscher"        297  George Rauscher (House until 2025-11-29, then Senate); needs people #139 (OPEN-1336,
                                  House roles that cover 2025) loaded first, else 0 fill: the old roles ended 2023-01-16.
                                  Session 34, 297 roll calls, 87 bills (shared with Tilton). Added 2026-12-06
  ak lower "Tilton"          297  Cathy Tilton, same cause and same people load as Rauscher. Added 2026-12-06
  fl lower "Campbell, Daryl" 823  Daryl Campbell (House district 99; 2023: 175, 2024: 167, 2025: 228, 2025B: 1, 2026: 252);
                                  needs people #144 (the "Campbell, Daryl" alias) loaded first, else 0 fill
  fl lower "Rayner-Goolsby"  466  Michele Rayner-Goolsby (House district 62; 2023: 458, 2023B: 8); needs people #144
                                  (the "Rayner-Goolsby" alias) loaded first, else 0 fill
  fl lower "Altman"           12  Altman, 2023B; a legacy duplicate person file made the bare surname ambiguous in the
                                  2023B window; needs people #145 (end-dates 6 legacy duplicate roles) loaded first
  fl lower "Bell"             11  same cause and people load as Altman (2023B)
  fl lower "Fine"             11  same cause and people load as Altman (2023B)
  fl lower "Beltran"           8  same cause and people load as Altman (2023B)
  fl upper "Powell"           11  Bobby Powell (Senate district 24; 2023B), same cause and people load as Altman
                                  Counts read on the Mac replica 2026-12-08. Florida's Robinson, Alvarez and Holley stay
                                  blank by decision (fl quality.accepted_unmatched_voters), so they are not cases.
Journal events (OPEN-1183, `--state ma --events FILE`): the 8 Massachusetts House journal vote events written on 2026-08-23
by the journal scraper hold 34 blank rows whose names are spelled as the House roll sheet prints them ("Finn *",
"Moran M.", "Mr. Speaker"). The scraper now spells them as the people data does (scrapers/ma/voter_names.py,
OPEN-474), but only the journal scraper writes these events and the manifest keeps it off, so nothing re-imports them. The
FILE lists the vote-event ids (one per line, `#` comments allowed; the ids come from a read-only SELECT, never from code),
each must be a House vote event of that state. For each blank row the stored name is respelled by the same three rules
(drop a trailing " *" and "--" marks; "Surname I." -> "Surname, I."; "Mr. Speaker" -> the manifest's
votes.house_speaker_by_session for the event's session), then the normal rule above applies: exactly one person who held a
seat that day, never twice on one roll call. Nothing outside the listed events is read or written.
US Congress votes are not here: they carry the member's id, and backfill-vote-person-resolution.py fills them.

Scorecards: a filled row starts counting on that legislator's scorecard. Each state's commit needs the scorecard gate
(PLAN-state-specific-handling section 8): this script's --list for that state, validate_scorecards and
reconcile_scorecards before and after, a sample checked against the legislature's journal, and Ramon's go.

Usage:
    python3 relink-blank-voters.py [--state wa] [--events FILE] [--list FILE] [--commit]
Without --commit it is a dry run and writes nothing. Connects via DATABASE_URL if set, otherwise the OPENSTATES_DB_*
variables (defaults: the Mac's local Postgres on :5433).
"""
import argparse
import csv
import os
import re
import sys

import psycopg2

DATABASE_URL = os.getenv("DATABASE_URL")
DB_CONFIG = {
    "host": os.getenv("OPENSTATES_DB_HOST", "localhost"),
    "port": int(os.getenv("OPENSTATES_DB_PORT", "5433")),
    "dbname": os.getenv("OPENSTATES_DB_NAME", "openstates"),
    "user": os.getenv("OPENSTATES_DB_USER", "openstates"),
    "password": os.getenv("OPENSTATES_DB_PASSWORD", "openstates_dev"),
}

# (state, chamber classification, the name the roll call stores in voter_name)
CASES = [
    ("wa", "lower", "Hunt"),
    ("ma", "lower", "Garcia"),
    ("mi", "lower", "Myers-Phillips"),
    ("fl", "lower", "Garcia"),
    ("nc", "lower", "Helfrich"),
    ("nc", "upper", "Tillett"),
    ("sd", "upper", "Nelson (Lauren)"),
    ("nd", "lower", "Michael Motschenbacher"),
    ("ak", "lower", "Rauscher"),
    ("ak", "lower", "Tilton"),
    ("fl", "lower", "Campbell, Daryl"),
    ("fl", "lower", "Rayner-Goolsby"),
    ("fl", "lower", "Altman"),
    ("fl", "lower", "Bell"),
    ("fl", "lower", "Fine"),
    ("fl", "lower", "Beltran"),
    ("fl", "upper", "Powell"),
]


def jurisdiction_id(state):
    return f"ocd-jurisdiction/country:us/state:{state}/government"


FETCH_BLANK_ROWS_SQL = """
    SELECT pv.id, ve.id, ve.start_date::date, left(ve.motion_text, 120), coalesce(b.identifier, ''),
           ls.identifier, pv.option
    FROM opencivicdata_personvote pv
    JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
    JOIN opencivicdata_organization o ON o.id = ve.organization_id
    JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
    LEFT JOIN opencivicdata_bill b ON b.id = ve.bill_id
    WHERE ls.jurisdiction_id = %s
      AND o.classification = %s
      AND pv.voter_name = %s
      AND pv.voter_id IS NULL
    ORDER BY ve.start_date, pv.id
"""

# Who matches the name (as resolve_person() matches it) and held a seat in this chamber ON THIS DATE.
CANDIDATES_ON_DATE_SQL = """
    SELECT DISTINCT p.id, p.name
    FROM opencivicdata_person p
    JOIN opencivicdata_membership m ON m.person_id = p.id
    JOIN opencivicdata_organization o ON o.id = m.organization_id
    WHERE (lower(p.name) = lower(%(name)s)
           OR lower(p.family_name) = lower(%(name)s)
           OR EXISTS (SELECT 1 FROM opencivicdata_personname n
                      WHERE n.person_id = p.id AND lower(n.name) = lower(%(name)s)))
      AND o.classification = %(chamber)s
      AND o.jurisdiction_id = %(jid)s
      AND (m.start_date = '' OR m.start_date <= %(day)s)
      AND (m.end_date = '' OR m.end_date >= %(day)s)
"""

DUPLICATE_CHECK_SQL = """
    SELECT 1 FROM opencivicdata_personvote other
    WHERE other.vote_event_id = %s AND other.voter_id = %s
"""

UPDATE_SQL = """
    UPDATE opencivicdata_personvote SET voter_id = %s
    WHERE id = %s AND voter_id IS NULL
"""

# OPEN-777: a filled voter changes neither the bill's nor the vote event's timestamp, so the broker's after-scrape fetch
# (api-v3 `updated_since` / `vote_updated_since`) would never read it once the nightly chain stops (2027-01-01). The
# bills of the filled roll calls are moved, in the same transaction, as fix-open433 does for its deletes. With
# clock_timestamp(), not now(): now() is the transaction's start, before the planning, and a broker fetch that began
# meanwhile would miss it.
BUMP_BILLS_SQL = """
    UPDATE opencivicdata_bill SET updated_at = clock_timestamp()
    WHERE id IN (SELECT bill_id FROM opencivicdata_voteevent WHERE id = ANY(%(events)s))
"""

LIST_COLUMNS = [
    "state", "session", "vote_event", "bill", "date", "motion", "option", "voter_name", "person_id", "person_name"
]


FETCH_EVENT_BLANK_ROWS_SQL = """
    SELECT pv.id, ve.id, ve.start_date::date, left(ve.motion_text, 120), coalesce(b.identifier, ''),
           ls.identifier, pv.option, pv.voter_name
    FROM opencivicdata_personvote pv
    JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
    JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
    LEFT JOIN opencivicdata_bill b ON b.id = ve.bill_id
    WHERE ve.id = ANY(%(events)s) AND pv.voter_id IS NULL
    ORDER BY ve.start_date, ve.id, pv.id
"""

CHECK_EVENTS_SQL = """
    SELECT ve.id FROM opencivicdata_voteevent ve
    JOIN opencivicdata_organization o ON o.id = ve.organization_id
    JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
    WHERE ve.id = ANY(%(events)s) AND ls.jurisdiction_id = %(jid)s AND o.classification = 'lower'
"""

_SURNAME_INITIAL_RE = re.compile(r"^(?P<surname>[^,]+?) (?P<initial>[A-Z]\.)$")


def journal_house_name(raw, speaker):
    """The Massachusetts House roll sheet's spelling of a voter, as the people data spells it. The same three rules as
    openstates-scrapers scrapers/ma/voter_names.py house_voter_name() (OPEN-474); `speaker` is what "Mr. Speaker"
    stands for in the vote's session (None: left as printed, so it stays blank)."""
    name = raw.rstrip(" *").replace("--", "").strip()
    if name == "Mr. Speaker":
        return speaker or name
    match = _SURNAME_INITIAL_RE.match(name)
    if match:
        return "{}, {}".format(match.group("surname"), match.group("initial"))
    return name


def _plan_row(cur, state, chamber, lookup_name, stored_name, row):
    """One blank row: (list-file dict, None) when exactly one person can be filled in, else (None, reason)."""
    pv_id, ve_id, day, motion, bill, session, option = row
    cur.execute(CANDIDATES_ON_DATE_SQL, dict(name=lookup_name, chamber=chamber, jid=jurisdiction_id(state), day=str(day)))
    candidates = cur.fetchall()
    if len(candidates) != 1:
        return None, f"{len(candidates)} people of that name held a seat on {day}"
    person_id, person_name = candidates[0]
    cur.execute(DUPLICATE_CHECK_SQL, (ve_id, person_id))
    if cur.fetchone():
        return None, f"{person_name} is already a voter on that roll call"
    return (
        dict(
            pv_id=pv_id,
            state=state,
            session=session,
            vote_event=ve_id,
            motion=motion,
            bill=bill,
            date=str(day),
            option=option,
            voter_name=stored_name,
            person_id=person_id,
            person_name=person_name,
        ),
        None,
    )


def plan_case(cur, state, chamber, name):
    """(fillable rows as list-file dicts with the personvote id, rows left blank with the reason)."""
    cur.execute(FETCH_BLANK_ROWS_SQL, (jurisdiction_id(state), chamber, name))
    fill, left = [], []
    for row in cur.fetchall():
        planned, why = _plan_row(cur, state, chamber, name, name, row)
        if planned:
            fill.append(planned)
        else:
            left.append((row[0], why))
    return fill, left


def read_event_ids(path):
    with open(path) as f:
        ids = sorted({line.split("#")[0].strip() for line in f if line.split("#")[0].strip()})
    if not ids:
        sys.exit(f"{path} lists no vote-event ids")
    return ids


def speakers_by_session(state):
    """The manifest's votes.house_speaker_by_session for the state (jurisdictions.yaml next to this script)."""
    import yaml

    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jurisdictions.yaml")) as f:
        return ((yaml.safe_load(f).get(state) or {}).get("votes") or {}).get("house_speaker_by_session") or {}


def plan_events(cur, state, event_ids):
    """Like plan_case, for the blank rows of exactly these House vote events, each name respelled first."""
    cur.execute(CHECK_EVENTS_SQL, dict(events=event_ids, jid=jurisdiction_id(state)))
    found = {r[0] for r in cur.fetchall()}
    if found != set(event_ids):
        sys.exit(f"not {state} House vote events (or not found): {sorted(set(event_ids) - found)}; nothing planned")
    speakers = speakers_by_session(state)
    cur.execute(FETCH_EVENT_BLANK_ROWS_SQL, dict(events=event_ids))
    fill, left = [], []
    for *row, stored in cur.fetchall():
        lookup = journal_house_name(stored, speakers.get(row[5]))
        planned, why = _plan_row(cur, state, "lower", lookup, stored, tuple(row))
        if planned:
            fill.append(planned)
        else:
            left.append((row[0], why))
    return fill, left


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--state", help="only this state's case (wa, ma, mi, fl, nc)")
    parser.add_argument("--events", help="FILE of House vote-event ids whose blank rows carry the roll sheet's spelling "
                        "(needs --state ma; the CASES are not run)")
    parser.add_argument("--list", dest="list_path", help="write one CSV row per vote that is (or would be) filled")
    parser.add_argument("--commit", action="store_true", help="write; without it this is a dry run")
    args = parser.parse_args(argv)

    cases = [c for c in CASES if not args.state or c[0] == args.state.lower()]
    if args.events:
        if (args.state or "").lower() != "ma":
            parser.error("--events needs --state ma (the respelling rules are Massachusetts's)")
        cases = [("ma", "lower", None)]
    if not cases:
        parser.error(f"no case for state {args.state!r}")
    if args.commit and not args.list_path:
        parser.error("--commit needs --list FILE: that file is the record of what changed")
    if args.list_path and (os.path.exists(args.list_path) or os.path.exists(f"{args.list_path}.partial")):
        parser.error(f"{args.list_path} (or its .partial) already exists; an earlier record is never overwritten")

    conn = psycopg2.connect(DATABASE_URL) if DATABASE_URL else psycopg2.connect(**DB_CONFIG)
    conn.autocommit = False
    mode = "COMMITTED" if args.commit else "DRY RUN"
    all_fill = []
    try:
        with conn.cursor() as cur:
            for state, chamber, name in cases:
                if args.events:
                    fill, left = plan_events(cur, state, read_event_ids(args.events))
                    name = "journal events"
                else:
                    fill, left = plan_case(cur, state, chamber, name)
                all_fill.extend(fill)
                print(f"{state} {chamber} {name!r}: [{mode}] fill={len(fill)} left_blank={len(left)}")
                reasons = {}
                for _, why in left:
                    reasons[why] = reasons.get(why, 0) + 1
                for why, n in sorted(reasons.items(), key=lambda kv: -kv[1]):
                    print(f"  left blank: {n} ({why})")
            if args.commit:
                updated = 0
                for row in all_fill:
                    cur.execute(UPDATE_SQL, (row["person_id"], row["pv_id"]))
                    updated += cur.rowcount
                if updated != len(all_fill):
                    conn.rollback()
                    sys.exit(
                        f"aborted, nothing written: expected to fill {len(all_fill)} rows, {updated} matched at write "
                        "time (a row changed underneath); investigate before running again"
                    )
                cur.execute(BUMP_BILLS_SQL, dict(events=sorted({row["vote_event"] for row in all_fill})))
                print(f"  bills marked updated: {cur.rowcount}")
                # As core's relabel: the list is written aside and takes its name only after the database commit,
                # so a failed or rolled-back run leaves no list that reads as done.
                _write_list(f"{args.list_path}.partial", all_fill)
                try:
                    conn.commit()
                except Exception as e:
                    # A failed commit may still have reached the database, so the list is kept. A second run is safe:
                    # it only fills rows that are still blank, and a dry run without --list shows what is left.
                    sys.exit(
                        f"commit raised ({e!r}); the outcome is unknown. The planned changes are in "
                        f"{args.list_path}.partial (keep it). To see which rows are still blank, run this script again "
                        "without --commit and without --list"
                    )
                try:
                    os.replace(f"{args.list_path}.partial", args.list_path)
                except OSError as e:
                    sys.exit(
                        f"COMMITTED ({len(all_fill)} rows filled), but the list could not take its name ({e}); it is "
                        f"complete at {args.list_path}.partial. Do not run again: the commit is done"
                    )
            else:
                conn.rollback()
                if args.list_path:
                    _write_list(args.list_path, all_fill)
    finally:
        conn.close()
    if args.list_path:
        print(f"  list: {args.list_path} ({len(all_fill)} rows)")


def _write_list(path, rows):
    with open(path, "x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=LIST_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
