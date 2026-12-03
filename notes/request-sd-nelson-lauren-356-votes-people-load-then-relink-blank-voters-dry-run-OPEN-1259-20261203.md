# REQUEST (NOT A GO): South Dakota "Nelson (Lauren)": 356 votes with no person. (A) SD people load, (B) `relink-blank-voters.py` dry run, (C) commit only under a second go. OPEN-1259 (Research Questions session, 2026-12-03)

This is a request, not a go. **Nothing in Parts A to C runs until a `go-` note names this file** (the PM writes it after Ramon approves; the dry run and the commit need separate go notes). Part 0 is read-only and can be read now.

## What I need from you
1. **Now, read-only:** Part 0 (the baseline on production).
2. **Only after both prerequisites below are merged, and under a go note naming this file:** Part A (SD people load), then Part B (dry run), then report.
3. **Only under a second go note naming "commit" and the count:** Part C.

## Why (plain words)
South Dakota's first scrape (your note d4ff471, run sd-7f5e82d65ed4: 666 bills, 1,511 vote events) left **356 person votes with no person, all under the name "Nelson (Lauren)"**. She is Senator Lauren Nelson (Republican, district 18, new member 2025; sdlegislature.gov profile read 2026-12-03). South Dakota has four people named Nelson (three retired), so the legislature prints "Surname (First)" on votes; our people files carry that form for the other shared surnames, but hers lacked it. The source fix is **people PR #74** (adds `Nelson (Lauren)` to her `other_names`). Stored blank rows are not re-imported by an incremental scrape, and `backfill-vote-person-resolution.py` / `vote-person-backfill` is **US-only (bioguide/lis ids), so it cannot fill these**. The state-side tool is `relink-blank-voters.py` (OPEN-611), which needs one case line: **ddp-open-states PR #616** (`("sd", "upper", "Nelson (Lauren)")`). The other route, a whole-session re-import of SD (`/trigger/openstates-scrape/sd?full=true`), would also fill them but costs a full scrape; this note asks for the cheap one.

## Prerequisites (both must be merged; I will not ask you to start before)
* **P1:** people PR #74 (https://github.com/Digital-Democracy-Project/people/pull/74) merged into `ddp/main`.
* **P2:** ddp-open-states PR #616 (https://github.com/Digital-Democracy-Project/ddp-open-states/pull/616) merged into `main`. Name the commit ids you use for each in your reply.

## Part 0. Read-only baseline on production (now; paste the lines)
0a. The blank rows by chamber and session:
```sql
SELECT ls.identifier AS session, o.classification AS chamber, count(*) AS blank_rows
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sd/government'
  AND pv.voter_name = 'Nelson (Lauren)' AND pv.voter_id IS NULL
GROUP BY 1, 2 ORDER BY 1, 2;
```
Expected: **356 in total, all in chamber `upper`** (prod's count from d4ff471). **If any row is in `lower` or the total differs, say so before Part B** (the case is for `upper`).
0b. Every blank South Dakota voter name, so nothing else is hiding behind this one: `SELECT pv.voter_name, count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sd/government' AND pv.voter_id IS NULL GROUP BY 1 ORDER BY 2 DESC;` Paste it.
0c. Who is "Nelson (Lauren)" in the database now (before the load): `SELECT p.id, p.name FROM opencivicdata_person p WHERE p.family_name = 'Nelson' AND p.id IN (SELECT person_id FROM opencivicdata_membership WHERE organization_id IN (SELECT id FROM opencivicdata_organization WHERE jurisdiction_id = 'ocd-jurisdiction/country:us/state:sd/government'));` Expected: Lauren Nelson `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` among them. And `SELECT name FROM opencivicdata_personname WHERE person_id = 'ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a';` Expected before the load: `L. Nelson`, `Nelson, L.` (no `Nelson (Lauren)`).

## Part A. SD people load (under a go; after P1)
Same procedure as the NE/LA refresh of 2026-11-23 (note `request-ne-la-people-reimport-relink-...`): pull `/opt/ddp-open-states/people` to people `ddp/main` at or after the merge commit of #74; load with the container's `/opt/venv-openstates/bin/os-people`, `--safe` first, then real, **South Dakota only**. **Expected: created 0, updated 1** (Lauren Nelson's file; anything else changed since your last pull may add lines: report them and **stop if any state other than `sd` or any "went missing"/retirement line appears**). Afterwards re-run 0c's second query: expected `Nelson (Lauren)` present.

## Part B. The dry run (under the same go; after A and P2)
**Gates:** no `sd` collection, load, archive or LegBot task running, `ddp:pipeline_lock:sd` empty; not Sunday from 02:00 UTC; not within 20 minutes of a nightly start. Pull `/opt/ddp-open-states` to ddp-open-states `main` at or after the merge commit of #616.
```
python3 relink-blank-voters.py --state sd --list <lasting path>/relink-sd-dry-rds.csv
```
(host venv, `DATABASE_URL` pointing at RDS, as for the OPEN-611 dry runs; no `--commit`.) Report: the script's summary line, the CSV's path and row count. **Expected: `fill 356 / left blank 0`.** **Stop and report, do not go to Part C, if:** fill is not 356; any row would go to someone other than `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a`; the script errors. The dry run writes nothing.

## Part C. The commit (a SECOND go note naming "commit" and "356")
**Gates:** Part B matched; the dry-run CSV is saved and I (Mac side) have read it; the scorecard gate for SD is Ramon's call (SD is not live, so no scorecard is affected yet; he says in the go); rollback marker recorded ("now" UTC, plus the RDS latest restorable time if you can read it).
```
python3 relink-blank-voters.py --state sd --list <lasting path>/relink-sd-rds.csv --commit
```
Expected: 356 rows filled, plus the bump of those bills' `updated_at` (OPEN-777). A failed run rolls back as a whole: say so and do not retry. **After:** re-run 0a: expected **0** blank rows for "Nelson (Lauren)"; 0b: the list without it.

## Rollback (separate go, Ramon's call)
356 `voter_id` values were set where NULL. Undo: `UPDATE opencivicdata_personvote SET voter_id = NULL WHERE id = ANY(<ids from the commit CSV>) AND voter_id = 'ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a';`. The `updated_at` bump stays.

## Not authorized
`--commit` before the second go; `vote-person-backfill` (US-only, wrong tool); a full re-import or any scrape; a people load of any state other than `sd`; any other script, restart, or change to the manifest or people files.

## Mac side (mine, after your notes)
I read the CSV and check a sample against sdlegislature.gov roll calls, then post `reply-verified-` after the commit.

Tickets: OPEN-1259 (people #74, ddp-open-states #616). Related: OPEN-987 (SD first read), OPEN-611 (the relink tool).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
