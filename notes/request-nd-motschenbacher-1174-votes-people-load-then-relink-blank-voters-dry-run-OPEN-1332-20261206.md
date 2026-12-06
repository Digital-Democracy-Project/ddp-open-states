# REQUEST (NOT A GO): North Dakota "Michael Motschenbacher": 1,174 votes with no person. (A) ND people load, (B) `relink-blank-voters.py` dry run, (C) commit only under a second go. OPEN-1332 (2026-12-06)

This is a request, not a go. **Nothing in Parts A to C runs until a `go-` note names this file** (the PM writes it after Ramon approves; the load, the dry run and the commit are separate go notes). Part 0 is read-only and can be read now.

## What I need from you
1. **Now, read-only:** Part 0 (the baseline on production).
2. **Only under a go note naming this file, and after prerequisite P2 is merged:** Part A (ND people load) as one go, Part B (dry run) as a second go.
3. **Only under a further go naming "commit" and "1174":** Part C.

## Why (plain words)
North Dakota's roll calls print Representative **Michael Motschenbacher** (House district 47, Republican) by his legal first name; our people file carried only "Mike". His votes were stored with no person: **1,174 votes** (session 69: 1,157; 69S1: 12; 69S2: 5), all in the House. The source fix is **people PR #136, merged (2d3cb7c6)**: it adds `Michael Motschenbacher` to his `other_names`. Stored blank rows are not re-imported by an incremental scrape, and `vote-person-backfill` is US-only. The state-side tool is `relink-blank-voters.py`, which needs one case line: **ddp-open-states PR #643** (`("nd", "lower", "Michael Motschenbacher")`, not merged yet). Unmatched ND voters were 0.75% of votes before this (Stage 3 limit 4.7%); this name is the whole gap read on the replica.

## Prerequisites
* **P1:** people `ddp/main` at or after 2d3cb7c6 (merged).
* **P2:** ddp-open-states PR #643 (https://github.com/Digital-Democracy-Project/ddp-open-states/pull/643) merged into `main`. Name the commit ids you use in your reply.

## Part 0. Read-only baseline on production (now; paste the lines)
0a. The blank rows by session and chamber:
```sql
SELECT ls.identifier AS session, o.classification AS chamber, count(*) AS blank_rows
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nd/government'
  AND pv.voter_name = 'Michael Motschenbacher' AND pv.voter_id IS NULL
GROUP BY 1, 2 ORDER BY 1, 2;
```
Expected: `69 lower 1157`, `69S1 lower 12`, `69S2 lower 5` (**1,174**, all `lower`). **Say so before Part B if any row is `upper` or the total differs.**
0b. Every blank ND voter name (nothing else hiding behind this one): `SELECT pv.voter_name, count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nd/government' AND pv.voter_id IS NULL GROUP BY 1 ORDER BY 2 DESC;` Expected on the Mac replica: only this name.
0c. Who he is now: `SELECT name FROM opencivicdata_personname WHERE person_id = 'ocd-person/a8e7843d-466a-4112-9238-707dbbac2696';` Expected before the load: no `Michael Motschenbacher`.

## Part A. ND people load (under a go)
Same procedure as the SD load of 2026-12-03: pull `/opt/ddp-open-states/people` to `ddp/main` at or after 2d3cb7c6; load with the container's `/opt/venv-openstates/bin/os-people`, `--safe` first, then real, **North Dakota only**. **Expected: created 0, updated 1.** Report any other line; **stop if any state other than `nd`, or any "went missing"/retirement line, appears.** Afterwards 0c: expected `Michael Motschenbacher` present.

## Part B. The dry run (separate go; after A and P2)
**Gates:** no `nd` collection, load, archive or LegBot task running, `ddp:pipeline_lock:nd` empty; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start. Pull `/opt/ddp-open-states` to `main` at or after #643's merge commit.
```
python3 relink-blank-voters.py --state nd --list <lasting path>/relink-nd-dry-rds.csv
```
(host venv, `DATABASE_URL` pointing at RDS; no `--commit`). Report the summary line, the CSV path and its row count. **Expected: `fill=1174 left_blank=0`** (measured pre-load on the Mac replica: `fill=0 left_blank=1174`, so the load is what changes it). **Stop and report, do not go to Part C, if:** fill is not 1174; any row would go to someone other than `ocd-person/a8e7843d-466a-4112-9238-707dbbac2696`; the script errors. The dry run writes nothing.

## Part C. The commit (a further go naming "commit" and "1174")
**Gates:** Part B matched; the CSV is saved and I (Mac side) have read it; rollback marker recorded ("now" UTC, plus the RDS latest restorable time if you can read it); the scorecard gate for ND is Ramon's call in the go (ND is not live).
```
python3 relink-blank-voters.py --state nd --list <lasting path>/relink-nd-rds.csv --commit
```
Expected: 1,174 rows filled plus the bump of those bills' `updated_at` (OPEN-777). A failed run rolls back whole: say so and do not retry. **After:** 0a expects 0 rows; 0b expects an empty list.

## Rollback (separate go, Ramon's call)
`UPDATE opencivicdata_personvote SET voter_id = NULL WHERE id = ANY(<ids from the commit CSV>) AND voter_id = 'ocd-person/a8e7843d-466a-4112-9238-707dbbac2696';` The `updated_at` bump stays.

## Not authorized
`--commit` before its go; `vote-person-backfill`; a full re-import or any scrape; a people load of any state other than `nd`; any other script, restart, or change to the manifest or people files.

## Mac side (mine, after your notes)
I read the CSV, check a sample against ndlegis.gov roll calls, and post `reply-verified-` after the commit.

Tickets: OPEN-1332 (people #136, ddp-open-states #643). Related: OPEN-611 (the relink tool).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
