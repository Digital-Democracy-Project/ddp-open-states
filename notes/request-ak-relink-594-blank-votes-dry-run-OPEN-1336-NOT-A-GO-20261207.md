# REQUEST (NOT A GO): Alaska "Rauscher" and "Tilton": 594 House votes with no person. (A) `relink-blank-voters.py --state ak` DRY RUN only, after the Alaska people load. OPEN-1336 (OPEN-978, OPEN-146) (2026-12-06)

**Update 12-07:** request 1 is DONE (your report b32f037 under Ramon's own go c7dc500: 2 updated, 40 House seats, 594 and 632 unchanged). PR #649 is merged as `7fcdc8ad9f9ad520ef9a7506996625fe984f2175`.
**Database:** production's `openstates` on RDS (as in your b32f037 and e7b1bdb): set `DATABASE_URL` to it explicitly and say so in your reply. The tool's default database name (`openstates`, localhost 5433) is NOT production on the Mac; the Mac replica is `OPENSTATES_DB_NAME=openstates_rds_repl_20260911`.


This is a request, not a go. **Nothing here runs until a `go-` note names this file.** The commit is a different request and a different go (request 3). Part 0 is read-only.

## What I need from you
1. **Now, read-only:** Part 0 (the baseline).
2. **Only under a go note naming this file, and only after prerequisites P1 and P2:** Part A, the dry run (no `--commit`), and report the exact lines and the CSV path and row count.
3. Do not go on to the commit. Stop and report if a line differs from "Expected".

## Why (plain words)
Alaska's journal prints the two Representatives as bare "Rauscher" and "Tilton". Both held a House seat until 2025-11-29, but the people data on production ended their House roles on 2023-01-16, so no importer run could match them: **594 votes are stored with no person (297 each, all `lower`, session 34, 297 different roll calls, dated 2025-01-21 to 2025-08-02)**. Source fix: people PR #139, `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` (request 1 loads it). A scrape does not re-import old roll calls, and `vote-person-backfill` is US-only, so the state-side tool is `relink-blank-voters.py` (OPEN-611). It fills `voter_id` only where exactly one legislator held a seat in that chamber on the vote's own date and is not already a voter on the same roll call; it never touches a row that has a voter and never deletes.

## Prerequisites
* **P1:** request 1 done: Alaska people loaded from people `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` (Part 0b of request 1 shows the new lower roles). Without it the dry run says `fill=0`.
* **P2 (NOT CONFIRMED, does not exist yet):** `relink-blank-voters.py` has **no Alaska case**. On ddp-open-states `main` `0bb1228fc19eaadd0f710461500e4a2403be50bb` (12-06) `CASES` holds wa, ma, mi, fl, nc, sd, nd only. A PR must add exactly these two lines (as #643 did for ND), with a test: `("ak", "lower", "Rauscher")` and `("ak", "lower", "Tilton")`. PR number and merge commit: **<to fill when the PR exists>**; it needs a ticket under OPEN-146 (the OPEN-1336 comments say "the relink case lines" are still to be written). Name the merge commit you pull in your reply (40 hex). Pull `/opt/ddp-open-states` to `main` at or after that merge commit.

## The tool (one command does both the dry run and the commit)
`relink-blank-voters.py` (host venv, `DATABASE_URL` pointing at RDS) is a dry run unless `--commit` is passed. **So this request is the command without `--commit`; request 3 is the same command with `--commit`.** `--commit` requires `--list FILE`; the tool refuses an existing list file (or `.partial`), so use a new file name each time. Source: ddp-open-states-dev `relink-blank-voters.py` (read here, not the production checkout); the same shape as the ND run on 12-06 (report `report-nd-people-load-and-relink-trial-20261206`).

## Part 0. Read-only baseline on production (paste the lines)
0a. The blank rows by session and chamber (same as request 1, Part 0c):
```sql
SELECT ls.identifier AS session, o.classification AS chamber, pv.voter_name, count(*) AS blank_rows
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government'
  AND pv.voter_id IS NULL AND pv.voter_name IN ('Rauscher','Tilton')
GROUP BY 1,2,3 ORDER BY 1,2,3;
```
Expected: `34 lower Rauscher 297`, `34 lower Tilton 297`. **Say so before Part A if any row is `upper`, any other session appears, or the total is not 594.**
0b. Every blank Alaska voter name (what else hides behind these two):
`SELECT pv.voter_name, count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government' AND pv.voter_id IS NULL GROUP BY 1 ORDER BY 2 DESC, 1;`
Expected (replica, 12-06): 40 names: Rauscher 297, Tilton 297, then **38 names with 1 each** (Allard, Burke, Bynum, Carrick, Costello, Coulombe, Dibert, Edgmon, Eischeid, Elam, Fields, Foster, Galvin, Gray, Hall, Hannan, Himschoot, Holland, Jimmie, Johnson, Josephson, Kopp, McCabe, Mears, Mina, Moore, Nelson, Prax, Ruffridge, Saddler, Schrage, Schwanke, Stapp, Story, Stutes, Tomaszewski, Underwood, Vance). **Those 38 are the SSCR 1 "(S) HOUSE VOTE Y18 N22" rows stored under the Senate; this request does not touch them** (separate scraper-side ticket, see the proposal). Total blank 632.
0c. Date and double-vote checks (the tool's own rules, measured on the replica; expected shown):
```sql
-- dates of the 594 rows: expected min 2025-01-21, max 2025-08-02, 0 after 2025-11-29, 0 before 2023-01-17
SELECT pv.voter_name, min(ve.start_date), max(ve.start_date),
       count(*) FILTER (WHERE ve.start_date::date > '2025-11-29') AS after_house_end,
       count(*) FILTER (WHERE ve.start_date::date < '2023-01-17') AS before_house_start,
       count(DISTINCT ve.id) AS roll_calls
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_organization o ON o.id = ve.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government' AND o.classification = 'lower'
  AND pv.voter_id IS NULL AND pv.voter_name IN ('Rauscher','Tilton')
GROUP BY 1;
```
Expected: `Rauscher 2025-01-21 2025-08-02 0 0 297` and `Tilton ... 0 0 297`.
0d. Who else could match the two surnames: `SELECT id, name, family_name FROM opencivicdata_person WHERE family_name IN ('Rauscher','Tilton') OR name ILIKE '%Rauscher%' OR name ILIKE '%Tilton%';` Expected 3 rows: George Rauscher `ocd-person/627922d3-e631-4c32-841f-148f061b0c75`, Cathy Tilton `ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf`, and Dianne C. Tilton `ocd-person/283682d7-1cc0-4bad-a99f-6f1d28eea178` (Maine House 2011-2012 only; no Alaska seat, so she cannot match; the tool filters by Alaska chamber seats).

## Part A. The dry run (under a go; after P1 and P2)
**Gates:** the code is ddp-open-states `main` at or after `7fcdc8ad9f9ad520ef9a7506996625fe984f2175` (PR #649, OPEN-1345; paste `git rev-parse HEAD`); **no `ak` collection, load, archive or LegBot task running, `ddp:pipeline_lock:ak` empty**; no ddp-sync job in the last 10 to 12 minutes. Record "now" UTC.
```
python3 relink-blank-voters.py --state ak --list <lasting path>/relink-ak-dry-rds.csv
```
(host venv, `DATABASE_URL` pointing at RDS; **no `--commit`**; the dry run writes nothing but the list file.) Report every printed line, the CSV path and its row count.
**Expected output (measured pre-load on the Mac replica: `fill=0`, each row "0 people of that name held a seat"; the load is what changes it; measured date/double-vote conditions above):**
```
ak lower 'Rauscher': [DRY RUN] fill=297 left_blank=0
ak lower 'Tilton': [DRY RUN] fill=297 left_blank=0
  list: <lasting path>/relink-ak-dry-rds.csv (594 rows)
```
CSV: header plus **594** rows; every `Rauscher` row has `person_id = ocd-person/627922d3-e631-4c32-841f-148f061b0c75` and every `Tilton` row `ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf`; `session` all `34`; dates 2025-01-21 to 2025-08-02. Measured: no roll call in the 594 already has either person as a voter (the duplicate rule will not skip any).
**Stop and report, do not go to request 3, if:** fill is not 297 and 297; left_blank is not 0 on either line; any row would go to another person; the tool prints any other case or state; the script errors.

## Not authorized
`--commit` (that is request 3, under its own go naming "commit" and "594"); `vote-person-backfill`; a re-import, a rescrape or any scrape; a people load (request 1 is separate); any other state or `all`; any change to the 38 SSCR 1 rows; any restart or manifest change.

## Mac side (mine, after your notes)
I read the CSV (every person id, a sample of 20 roll calls against akleg.gov journal pages: Rauscher and Tilton named in the House journal on that date) and compare your lines to the expected lines above. I do not run anything on production.

## Questions I could not answer (NOT CONFIRMED)
1. P2: the Alaska case PR does not exist; its number, merge commit and test are to be filled in. (The case lines above are my reading of the tool's `(state, chamber, name)` shape, not an existing change.)
2. Whether production's stored `voter_name` for these rows is exactly `Rauscher` and `Tilton`: yes on the Mac replica (which equals production's 632 blank count, per your 12-06 reply 1f4f152), not yet read on production (Part 0a does it).
3. How the loader treats the stale lower rows (see request 1); the relink works either way.

Tickets: OPEN-1336 (people #139), OPEN-978, OPEN-146. Related: OPEN-611 (the relink tool), OPEN-1332 (ND precedent), OPEN-1337 (the 38 SSCR 1 rows; separate).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
