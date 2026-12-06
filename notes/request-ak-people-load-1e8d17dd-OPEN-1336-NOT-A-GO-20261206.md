# REQUEST (NOT A GO): Alaska people load from people main `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` (Rauscher and Tilton House roles), dry run first. OPEN-1336 (OPEN-978, OPEN-146) (2026-12-06)

This is a request, not a go. **Nothing in Part A or B runs until a `go-` note names this file and quotes Ramon.** Part 0 is read-only and can be answered now. Part A (dry run) and Part B (real load) are separate gos unless Ramon's own words combine them.

## What I need from you
1. **Now, read-only:** Part 0 (baseline on production; paste the lines).
2. **Only under a go note naming this file:** Part A (pull people to `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21`, then `os-people to-database ak --safe`, report the exact lines; no real load).
3. **Only under a second go (or Ramon's words naming both):** Part B (the real load, Alaska only).
4. Stop and tell me before any step if a line differs from "Expected".

## Why (plain words)
Alaska Representatives George Rauscher and Cathy Tilton served in the House through 2025-11-29, then were appointed to the Senate. The Alaska people already loaded on production (12-01, people `4415e6dd`, note d5e3846) end their House roles on 2023-01-16, so **594 Alaska House votes (297 each, session 34, all dated 2025-01-21 to 2025-08-02) are stored with no person**. The source fix is **people PR #139, merged as `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21`** (people `main`): Rauscher HD29 2023-01-17 to 2025-11-29, Tilton HD26 2023-01-17 to 2025-11-29, Senate roles from 2025-11-29. Stored blank votes are not re-imported by a scrape, so this load alone links nothing; it is the prerequisite for the relink (separate requests 2 and 3).

## Code
People checkout in the container (`/opt/ddp-open-states/people`) at `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` (40 hex). Between the 12-01 load (`4415e6dd`) and this commit, only these Alaska files changed: `data/ak/legislature/George-Rauscher-627922d3-e631-4c32-841f-148f061b0c75.yml`, `data/ak/legislature/Cathy-Tilton-f1816065-31d1-4757-b8b9-714e15daeccf.yml` (PR #139) and one committee file (`data/ak/committees/lower-Finance-ecc5b652-...yml`; committees are not person files). Loader: `/opt/venv-openstates/bin/os-people`, as for the 12-01 Alaska load and the 12-06 North Dakota load (report on ops-handoff `report-nd-people-load-and-relink-trial-20261206`).

## Part 0. Read-only baseline on production (paste the lines)
**Database name:** run every query against production's own Alaska-bearing OpenStates database and **say its name in your reply** (the Mac replica is `OPENSTATES_DB_NAME=openstates_rds_repl_20260911`, port 5433; the tool default `openstates` is a different, near-empty database). The same name goes on every later step (Part A, Part B, and the relink requests that follow).
0a. Alaska persons and memberships:
```sql
SELECT count(DISTINCT p.id) AS persons, count(*) AS memberships
FROM opencivicdata_person p
JOIN opencivicdata_membership m ON m.person_id = p.id
JOIN opencivicdata_organization o ON o.id = m.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government';
```
Expected: memberships **273** (Mac replica 12-06 23:10 UTC; production 12-01 report said 171 persons / 273 memberships). Say so if different.
0b. The two people's Alaska memberships now:
```sql
SELECT p.name, o.classification AS chamber, m.start_date, m.end_date, m.post_id
FROM opencivicdata_person p
JOIN opencivicdata_membership m ON m.person_id = p.id
JOIN opencivicdata_organization o ON o.id = m.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government'
  AND p.id IN ('ocd-person/627922d3-e631-4c32-841f-148f061b0c75','ocd-person/f1816065-31d1-4757-b8b9-714e15daeccf')
ORDER BY p.name, o.classification, m.start_date;
```
Expected (replica, 6 rows): each person has **lower** rows ending `2023-01-11`/`2023-01-16` (one with an empty start_date, one `2015-01-20`/`2017-01-18`) and **one upper row from 2025-11-29**; no lower row covering 2025.
0c. The blank votes by name, session and chamber (the thing this fixes):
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
Expected: `34 lower Rauscher 297` and `34 lower Tilton 297` (**594**).
0d. All Alaska blank voters (the 632 your 12-06 reply 1f4f152 gave: 594 plus 38 SSCR 1 rows that this request does NOT fix):
```sql
SELECT count(*) FILTER (WHERE pv.voter_id IS NULL) AS no_person, count(*) AS total
FROM opencivicdata_personvote pv
JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id
WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government';
```
Expected: `632` and `34340` (no distinct-multiplying joins; corrected shape from 1f4f152).
0e. Whole-table person count (to compare after): `SELECT count(*) FROM opencivicdata_person;` (record it; the replica says 16,401 at 12-06 23:10 UTC, but the table has grown since your 12-01 count of 12,513 through other states' loads, so I expect no particular number).

## Part A. Dry run (under a go)
**Gates (yours to check first):** the code is people `1e8d17dd1a21fdc5649659c726b82cd6acd5ba21` (`git rev-parse HEAD` in `/opt/ddp-open-states/people` after `git pull`/fetch of `main`; paste it); record "now" UTC as the restore point (you cannot read the RDS latest restorable time); no ddp-sync job in the last 10 to 12 minutes and none in flight; **no `ak` scrape, load, archive or LegBot task running**; `ddp:pipeline_lock:ak` empty.
```
os-people to-database ak --safe
```
Report the exact lines. **Expected: `processed 174 person files, 0 created, 2 updated`, then `ran in safe mode, no changes were made`, exit 1 by design, folder split `updated 2 legislature` (retired 0), no other state, no "went missing" or retirement-warning line.** (Basis: the 12-01 real load processed 174 and created 174; the compare of `4415e6dd` to `1e8d17dd` touches exactly two Alaska person files. NOT CONFIRMED: that nothing else changed in the production database for Alaska people since 12-01; the North Dakota safe run on 12-06 found 25 created and 33 updated against an older checkout, so this number is a measured guess, not a promise.) **Stop and report, do not run Part B, if** created is not 0, updated is not 2, any state other than `ak` appears, or any "went missing"/retirement line appears.

## Part B. The real load (a second go)
Same gates again (restore point "now"; nothing in flight).
```
os-people to-database ak
```
**Expected: `processed 174 person files, 0 created, 2 updated`, exit 0.** After, paste 0a to 0e again. **Expected after:**
* 0a persons `171`; memberships may change by a few (the two files' role lists): report the number.
* 0b: each person has **lower HD29 / HD26 from `2023-01-17` to `2025-11-29`**, lower HD9 / HD12 `2017-01-18` / `2015-01-20` to `2023-01-16`, upper from `2025-11-29`. NOT CONFIRMED: whether the loader removes the stale lower rows (empty start, end 2023-01-11/16) or keeps them; either is fine for the relink (it counts people, not rows), but report what you see.
* 0c and 0d **unchanged** (594 and 632; the load links no votes).
* Alaska House seats held on 2025-03-19, expected **40** (38 before):
```sql
SELECT count(DISTINCT m.person_id) FROM opencivicdata_membership m
JOIN opencivicdata_organization o ON o.id = m.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ak/government' AND o.classification = 'lower'
  AND (m.start_date = '' OR m.start_date <= '2025-03-19') AND (m.end_date = '' OR m.end_date >= '2025-03-19');
```
* Other states' person totals unchanged; the whole-table delta equals 0.

## Rollback
Restore point = the "now" you record (a person-data load is not undone by SQL here; ask Ramon before any restore). The load changes two Alaska people's memberships only.

## Not authorized
Any other state, `all`, a refresh, a scrape, a probe, a vote import or re-import, `relink-blank-voters.py` (any mode; that is request 2), `vote-person-backfill`, a restart, an image build, a manifest change, any `--commit`, any akleg.gov read.

## Mac side (mine, after your notes)
I read your lines against the list above; on the Mac replica I check Alaska's persons/memberships and that Rauscher and Tilton carry the new lower roles, and that other states' totals did not move. Then the relink dry run (request 2) is my next ask, under its own go.

## Questions I could not answer from the repo and notes (NOT CONFIRMED)
1. Whether the prod people checkout can be pulled straight to `1e8d17dd...` (12-01 note says it survived a restart at `4415e6dd`).
2. The exact "updated" count on the real database (2 is expected, see above).
3. Whether production's Alaska people have changed since 12-01 by any scheduled people refresh (`people_refresh` for Alaska in the manifest: not read here).

Tickets: OPEN-1336 (people #139), OPEN-978, OPEN-146. Related: OPEN-1155, OPEN-1144.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
