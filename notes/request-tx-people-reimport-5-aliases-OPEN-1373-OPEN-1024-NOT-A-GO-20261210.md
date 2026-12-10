# REQUEST (NOT A GO): Texas people re-import (5 members gain printed-name aliases), trial first, the real run under its own go. OPEN-1373 (people fork PR #141), OPEN-1024 (Texas go-live), epic OPEN-146. 2026-12-10, Onboard New States

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Texas. Part 0 is read-only and needs no go. **The trial (Part 1) and the real run (Part 2) are two separate gos.**

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go that names Texas, "trial" and the people commit below:** `os-people to-database tx --safe` at that exact commit; report the exact lines; do not do the real run.
3. **Part 2 real run, only under a separate go that names Texas, "re-import" and the commit:** `os-people to-database tx`, once; then a repeat `--safe` (expect 0 and 0).
4. **After it: one report note** `report-tx-people-reimport-OPEN-1024-<date>.md`, then stop and wait for my `reply-verified-tx-people-reimport`.

## What this does and why (plain words)
You loaded Texas's 581 people on 12-03 (the request `request-people-load-AR-TX-OH-DE-WV`). Since then the people fork merged PR #141 (OPEN-1373): it adds 6 `other_names` rows to 5 Texas member files so the spellings the legislature prints match one member each:

* "Fischer" on Trey Martinez Fischer; "Fairly" on Caroline Dunmoyer; "J. Hinojosa" on Chuy Hinojosa (Senate); "Perez, Vincent" on Vince Perez; "Mr. Speaker" and "Mr Speaker" on the current Speaker (start date 2025-01-14, as Indiana does for its Speaker).

Without them the first Texas scrape left 193 of 4,039 person sponsorships (4.8%, limit 4.7%) and, before the vote-name fixes, hundreds of person votes unmatched. It changes only those 5 people's alternate-name rows; nobody new is created. Texas's other bare surnames shared by two members (Cook, Flores, King, Johnson, Hinojosa) are deliberately NOT aliased and stay unresolved.

**Be clear about what this does not do:** a people load changes no existing sponsorship or vote row. Those rows are resolved when a bill is imported. The Stage 3 sponsorship gate therefore moves only after a Texas re-import of the affected bills, which is a separate scrape request under its own go (not asked here). This load is the prerequisite.

## The exact people commit
* Fork `Digital-Democracy-Project/people`, branch `main`. Tip read by me 12-10 with `git fetch ddp`: **`123406697ed908e7b7a05dcd0c8f1674ab90119f`**. PR #141 is merged inside it (PR head `fc440c126c`, merge `8512b56b`).
* `git diff 6ef8b7db2b 123406697e -- data/tx` (6ef8b7db2b is the people main of your 12-03 load) is exactly **5 files, 8 insertions**, all `other_names` lines; `git diff fc440c126c 123406697e -- data/tx` is empty. Later commits on main (turnover PRs for other states) do not touch `data/tx`.
* The production people checkout is moved by an automatic pull at 03:00 UTC (your 12-09 report). Do not move it yourself: use a separate worktree at the exact commit (as in your 12-09 New Jersey re-import), `OS_PEOPLE_DIRECTORY` pointing at it. You load the commit the go names, not a newer main; if main moves before the go, I re-check `git diff --name-only 123406697e <new main> -- data/tx` and say so.
* Not in this load: draft PRs #114 (90th-session winners) and #134 (leavers); both merge on 2027-01-12 and are separate.

## Part 0. Gates and baselines (read-only, now; paste the lines)
0a. Production people checkout: `rev-parse HEAD` and `git status -sb`, before and after: identical. `git cat-file -t 123406697ed908e7b7a05dcd0c8f1674ab90119f` must print `commit` (fetch is in scope).
0b. Nothing in flight touching Texas, no ddp-sync job or people load in the last 10 to 12 minutes, and not within 20 minutes of Sunday 02:00 UTC or a nightly start (read ddp-sync's next starts).
0c. Restore marker: the database's latest restorable time if you can read it, else "now" UTC.
0d. Baselines (read-only SQL):
```sql
SELECT count(DISTINCT m.person_id) AS tx_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%state:tx/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions_total;
-- the printed names before: expect ONLY the Indiana row (Todd Huston, 'Mr. Speaker'); none of the Texas ones
SELECT p.name, n.name AS other_name FROM opencivicdata_personname n JOIN opencivicdata_person p ON p.id = n.person_id
  WHERE n.name IN ('Fischer','Fairly','J. Hinojosa','Perez, Vincent','Mr. Speaker','Mr Speaker');
-- sponsorship baseline (does not change with this load)
SELECT count(*) FILTER (WHERE s.person_id IS NULL AND s.entity_type='person') AS unresolved,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id = s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id WHERE ls.jurisdiction_id LIKE '%state:tx/%';
```
**Expected (my replica reads 12-10; production should match on Texas):** first query **580** (581 files; one file has no membership); the third returns **one row (Todd Huston, Mr. Speaker)**; the fourth **193 and 4,039**. Totals are your baseline (replica reads persons 19,837, memberships 45,511, jurisdictions 1,771: reference only). If the first is not about 580, or the third returns a Texas row, stop and say so before the trial.

## Part 1. Trial (only under a go naming Texas, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `123406697e`; paste `rev-parse HEAD` and `git diff --stat 6ef8b7db2b HEAD -- data/tx` (expect 5 files, 8 insertions).
2. With `/opt/venv-openstates/bin/os-people`: **`os-people to-database tx --safe`**.
3. **Expected (derived from the loader as for New Jersey `request-nj-people-reimport`, not guessed): `processed 581 person files, 0 created, 5 updated`, then `ran in safe mode, no changes were made`, exit 1 as every `--safe` run ends; 5 `updated person from .../data/tx/legislature/<one of: Caroline-Fairly, Dustin-Burrows, Juan-Chuy-Hinojosa, Trey-Martinez-Fischer, Vince-Perez>` lines; no "went missing" line; no "removed via merge" line; no `created jurisdiction` / `created organization` line (the Texas places already exist).** 581 = 178 legislature + 349 retired + 4 executive + 50 municipalities files at this commit. I did not test it on a throwaway database; if anything differs, treat it as data and stop.
4. **Stop and reply, do not do the real run, if:** any `created` above 0; `updated` not 5 or an updated file outside those 5; any "went missing" or merge line; any error or traceback; anything touching a state other than Texas.

## Part 2. Real run (only under a SEPARATE go naming Texas, "re-import" and the commit)
**This holds until a go note quoting Ramon's own words.** The trial go does not cover it.
1. Gates as in Part 0, and the trial matched. Restore marker "now" UTC.
2. `os-people to-database tx` once. **Expected: `processed 581 person files, 0 created, 5 updated`, exit 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run the Part 0d queries. **Expected:** Texas people with a membership unchanged; persons, memberships and jurisdictions totals **unchanged** (0 created); the third query returns **7 rows** (Huston's plus the 6 Texas ones, each on the right member); the fourth still **193 and 4,039** (it moves only after a re-import of the bills).
5. Do **not** run a scrape, a refresh, `people_refresh`, a relink, the manifest rollout or anything else. Stop and wait for my `reply-verified-tx-people-reimport`.

## Rollback
None by SQL: only 5 people's alternate-name rows change (the new set is a superset). Restore marker from 0c and the baselines are the record.

## Not authorized
The trial or the real run before the go described above; any state other than `tx`; `all`; a Texas scrape, refresh, relink, recompute or archive; moving, switching, detaching or pulling the production people checkout; the manifest rollout; any ddp-sync restart or rebuild; an image; session rows; `replica_routing`; LegBot; Voatz; any broker release; PR #114 or #134 content.

## What I check on the Mac side after your report
Replica caught up (the 5 people's `other_names` write time against your run); the 6 Texas alias rows present, each on exactly one person; Texas people 580 with a membership, persons total unchanged by this run; persons of any other state touched since the run: 0. Then `quality_check.py --structural tx` (expect the people gate OK and the sponsorship gate still 193/4,039 = 4.8% until the bills are re-imported; after that re-import, about 170/4,039 = 4.2% or lower), then `reply-verified-tx-people-reimport`.

## Words Ramon can use as the go
Trial: **"Go: run the Texas people re-import trial on people commit 123406697ed908e7b7a05dcd0c8f1674ab90119f (expect 0 created, 5 updated)."**
Real run: **"Go: run the Texas people re-import, trial then real, on people commit 123406697ed908e7b7a05dcd0c8f1674ab90119f, if the trial reads 0 created and 5 updated."**

Tickets: OPEN-1024 (go-live), OPEN-1373 (the aliases), OPEN-146 (epic). Related: people fork PR #141.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
