# REQUEST (NOT A GO): Alaska relink COMMIT: fill 594 blank House votes (297 "Rauscher", 297 "Tilton") with `relink-blank-voters.py --state ak --commit`. OPEN-1336 (OPEN-978, OPEN-146) (2026-12-06)

**Database:** production's `openstates` on RDS, as in your b32f037 and 18b3b6d; say so in your reply. Code: `/opt/ddp-open-states` at `7fcdc8ad9f9ad520ef9a7506996625fe984f2175` (pulled under go 8b52164).

**This commit HOLDS until a `go-` note that names this file, the word "commit" and the number "594", and quotes Ramon.** It is the same command as request 2 with `--commit` added: the tool does the dry run and the commit in one script, and `--commit` is the only difference. Part 0 is read-only and can be read at any time.

## What I need from you
1. **Now, read-only:** Part 0 (baseline; you can paste it again right before the commit).
2. **Only under a go note naming "commit" and "594", and only after request 2's dry run matched and I have read its CSV:** Part C, the commit.
3. After it: the read-back (Part D) and your report.

## Why (plain words)
Same as request 2: 594 Alaska House votes (session 34, 2025-01-21 to 2025-08-02) have no person because the people data ended Rauscher's and Tilton's House roles in 2023. After request 1's load they have a House seat on every one of those dates, and the dry run (request 2) shows each row would go to the one right person. The commit writes `voter_id` on those rows and nothing else (plus a timestamp bump on the bills, OPEN-777). From then on the votes appear on the two legislators' pages and in their scorecards (Alaska is not live; the scorecard gate is Ramon's call, below).

## Prerequisites
* Requests 1 and 2 done: Alaska people loaded from people `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21`; the Alaska case lines merged in ddp-open-states (PR #649, merge commit `7fcdc8ad9f9ad520ef9a7506996625fe984f2175`); the dry run printed `fill=297 left_blank=0` twice and a 594-row list (your report 18b3b6d, 12-07 01:12:35Z, under Ramon's own go 8b52164; I read it: every Rauscher row to `ocd-person/627922d3-e631-4c32-841f-148f061b0c75` (297), every Tilton row to `ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf` (297), session 34, 297 roll calls, 2025-01-21 to 2025-08-02, equal to expected). This note is my verification of that report.
* **Scorecard gate (Ramon's call in the go):** Alaska is `status: scraping`, not live. State in the go note whether `validate_scorecards` and `reconcile_scorecards` for Alaska are to run before and after (PLAN-state-specific-handling section 8; the tool's header says each state's commit needs this gate). NOT CONFIRMED: whether Ramon wants it for a not-live state; the go must say.

## Part 0. Baseline on production (paste the lines; read-only)
Same SQL as request 2, 0a to 0c. Expected the day of the commit: `34 lower Rauscher 297`, `34 lower Tilton 297`; Alaska blank total **632** (594 plus the 38 SSCR 1 rows, which stay blank after this commit).
0d. The bills the commit will bump (OPEN-777), read-only: 
```sql
SELECT count(DISTINCT ve.bill_id) AS bills, count(DISTINCT ve.id) AS roll_calls
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government' AND o.classification = 'lower'
  AND pv.voter_id IS NULL AND pv.voter_name IN ('Rauscher','Tilton');
```
Expected `87` bills, `297` roll calls (replica).

## Part C. The commit (under the go)
**Gates (yours to check first):** Part B of request 2 matched (fill 297 + 297, nothing to anyone else) and its CSV is saved; the code is the same ddp-open-states `main` commit you used for the dry run (paste it); rollback marker recorded ("now" UTC, plus the RDS latest restorable time if you can read it); **no `ak` collection, load, archive or LegBot task running, `ddp:pipeline_lock:ak` empty**; no ddp-sync job in the last 10 to 12 minutes; scorecard gate as Ramon wrote it in the go (validate/reconcile before, if he asked).
```
python3 relink-blank-voters.py --state ak --list <lasting path>/relink-ak-rds.csv --commit
```
(a NEW list name; the dry-run file stays; the tool refuses an existing file.)
**Expected:**
```
ak lower 'Rauscher': [COMMITTED] fill=297 left_blank=0
ak lower 'Tilton': [COMMITTED] fill=297 left_blank=0
  bills marked updated: 87
  list: <lasting path>/relink-ak-rds.csv (594 rows)
```
(`87` measured on the replica as distinct bills of the 297 roll calls; the number is the same bill set for both names. NOT CONFIRMED: that production's bills match the replica's; say the real number.) **A failed run rolls back whole** ("aborted, nothing written"): say so and do not retry. If the tool reports "commit raised" or "COMMITTED ... list could not take its name", keep the `.partial` file and do not run again; tell me.

## Part D. Read-back (right after; paste)
* 0a and the Alaska blank total again. **Expected: no `Rauscher`/`Tilton` blank rows; Alaska blank total `38`** (the SSCR 1 rows; those wait for the re-import ticket). Per-name blank list = the 38 one-row names only.
* The filled rows:
```sql
SELECT p.name, o.classification AS chamber, count(*) AS votes, min(ve.start_date), max(ve.start_date)
FROM opencivicdata_personvote pv
JOIN opencivicdata_person p ON p.id = pv.voter_id
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government'
  AND p.id IN ('ocd-person/627922d3-e631-4c32-841f-148f061b0c75','ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf')
GROUP BY 1,2 ORDER BY 1,2;
```
Expected (replica today + the 594): `George Rauscher lower 297`, `George Rauscher upper 235`, `Cathy Tilton lower 297`, `Cathy Tilton upper 235` (the 235 upper rows are linked already: 233 Senate votes after 2025-11-29 plus 2 on SSCR 1 that sit under the wrong chamber until the re-import).
* If the scorecard gate was asked: `validate_scorecards` and `reconcile_scorecards` lines for Alaska.

## Rollback (separate go, Ramon's call)
```sql
UPDATE opencivicdata_personvote SET voter_id = NULL
WHERE id = ANY(<personvote ids of the committed rows; the list CSV holds person ids and vote events, so also record the 594 pv ids before the commit, e.g. SELECT pv.id ... with Part 0's filter>)
  AND voter_id IN ('ocd-person/627922d3-e631-4c32-841f-148f061b0c75','ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf');
```
The bill `updated_at` bump stays. NOT CONFIRMED: the list CSV's columns are `state, session, vote_event, bill, date, motion, option, voter_name, person_id, person_name` (no personvote id), so to roll back by id the personvote ids must be saved first: please run `SELECT pv.id FROM ... (Part 0a filter) ` into a file before the commit. (In the ND request the rollback named "ids from the commit CSV"; this tool's list does not carry them.) Alternative rollback key: `voter_name IN ('Rauscher','Tilton') AND vote_event_id IN (<vote_event column of the CSV>) AND voter_id = <the person>`; the two SSCR 1 rows are linked already and are in the upper event, so a vote-event filter on the lower events excludes them.

## Not authorized
A second `--commit`; `--commit` without its go; any other state or `all`; `vote-person-backfill`; any re-import or rescrape (including SSCR 1); a people load; any change to the 38 SSCR 1 rows; any other script, restart, manifest change or scorecard action beyond what the go names.

## Mac side (mine, after your notes)
I read the commit CSV, check a sample of rows against the Alaska House journal, compare your read-back to the expected lines, read the Mac replica once it catches up (Alaska blank total 38; Rauscher and Tilton lower counts 297 each), and post `reply-verified-`. Then Alaska's scorecard and go-live ticket lines (OPEN-978) are updated.

## Questions I could not answer (NOT CONFIRMED)
1. The Alaska case PR (number, merge commit): does not exist.
2. Whether the scorecard gate applies before Alaska goes live (Ramon decides in the go).
3. Rollback by personvote id: the tool's list has no pv id (see Rollback).
4. Whether any new Alaska scrape between the dry run and the commit changes the 594 (an incremental scrape does not re-import old roll calls; Part 0 and the tool's own "a row changed underneath" abort cover it).

Tickets: OPEN-1336, OPEN-978, OPEN-146. Related: OPEN-611, OPEN-1332 (ND precedent), OPEN-777 (bill timestamp bump).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
