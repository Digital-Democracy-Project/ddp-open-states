# REQUEST (NOT A GO): New York people load, step 1 of 3: TRIAL (dry pass) then REAL load. HOLDS for Ramon's own go in the prod session. OPEN-1083 (epic OPEN-146, label pilot2-ny). 2026-12-10 ~02:00 UTC, Website Upgrades session

**NOT A GO. This is a request, not a go, and it holds.** Ramon's decision of 2026-12-10, relayed by the PM session (BROKER-671 comment 30219), is context, not a go the prod agent may act on: "approve the rule; fix the assembly votes and build a scraper fix, then run a full scrape with the fix" (the PM's relay; the fix is merged, see the first-scrape note). Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session (it asks him there). Part 0 reads only and needs no go. Same shape as Vermont's accepted people notes (`f5cffb1b` trial, `ce3da2a0` real; report `1492c1c8`, `a0aa519f`; reply-verified `f8767c01`, `1391ace4`).

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Trial, only under a go naming New York and this trial:** `os-people to-database ny --safe` at the commit below; paste the exact lines; do NOT do the real load.
3. **Real load, only under a go that names New York, "Part A commit" and the commit, after my `reply-verified-ny-people-trial` exists.** Then one report note and stop.
4. Do not start the manifest rollout or the scrape from this note.

## Order (New York's first-scrape chain, three request notes, each complete on its own)
1. **This note** (people trial, then real; ddp-open-states). 2. `request-ny-manifest-rollout-OPEN-1083-HOLDS-FOR-GO-20261210` (ddp-open-states). 3. `request-ny-first-full-scrape-OPEN-1083-HOLDS-FOR-GO-20261210` (ddp-sync). People and the rollout do not depend on each other; **both must be done and read back before the scrape** (a state with no legislators answers 409; a `probing` state answers 404).

## Why (plain words)
New York has no people in production as far as I can tell (not re-measured today: see "What I could not verify"; the Mac replica read of 12-09, OPEN-1083 comment 29807: 0 NY bills, 0 people, 0 sessions, 1 jurisdiction row = the state row). The first scrape matches sponsors and voters to legislators, so they load first. **The PM's "212 files" is the `legislature/` folder only** (current seats: 150 Assembly + 62 Senate = 212, with Senate district 12 a vacancy until 2027-01-01); the load reads all four person folders, as Vermont's "180" became 537.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`5290c6886265da753298288f8432d785e2954f10`** (committed 2026-12-08 22:55 -0500), the same commit Vermont and Indiana loaded (read by me 12-10 after `git fetch ddp` in the dev people checkout; `ddp/main` = that commit). The last commit touching NY's person folders is **`2e0f774790`** (2026-11-05); `data/ny` last changed at all in `f6f80b584c` (committees, 2026-12-03). **`git diff --name-only 5290c688 <new main> -- data/ny` must be empty at the time of the go**; if main moved and it is not empty I re-write this note; the go names one exact commit.
* **File counts under `data/ny/` at that commit (my `git ls-tree`, 12-10):** legislature **212**, retired **313**, executive **4** (Hochul, James, Delgado, Zebrowski-Stavisky), municipalities **24** (the folder also holds `municipalities.yml`: 27 municipality entries: New York, Buffalo, Rochester, ... Valley Stream), committees 107 (not loaded as people). **Person files: 212 + 313 + 4 + 24 = 553.** The trial's "processed" number should be about **553** (derived from file counts, as for Vermont's 537; I have not run a load: the trial's number is the real figure).
* **`os-people lint ny`** on a scratch copy of `data/ny` + `settings.yml` at `5290c688` (dev venv, my run 12-10): **exit 0**; one vacancy line (`upper-12 (until 2027-01-01)`); 15 "no active roles" warnings on files (14 municipality mayors/officials and Kristen Zebrowski-Stavisky under `executive/`, none a current legislator; harmless).
* **Date trap (OPEN-1273, people #84 open):** the upper-12 vacancy expires **2027-01-01**; on and after that date `os-people lint ny` and the load's own checks fail until #84 merges. Load before 2027-01-01 or after #84.

## TRAPS (read before touching the checkout)
* **Do not move the production people checkout** (no fast-forward, switch, detach or pull). Use the separate-worktree method of your Vermont and Indiana loads (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: identical.
* `--safe` exits 1 on purpose and **still writes the municipality jurisdictions** (up to 27 for NY, one per `municipalities.yml` entry; idempotent). Expect the whole-table `jurisdictions` total to rise by **at most 27** on the trial (Vermont's Burlington already existed, so Vermont showed none; whether NY's 27 exist is not known to me: only the state row was seen). More than 27 new jurisdiction rows, or any non-NY one: stop. The real load exits 0. A repeat `--safe` after the real load: 0 created, 0 updated.
* **Only `ny`.** `os-people to-database` with any other state or `all` is not authorized.
* New York's 2027-2028 turnover (seating 2027-01-01) is a later people PR, not part of this.

## Part 0. Read-only baselines on production (now; paste the lines)
```sql
-- 0a. New York people (members of a New York organization). Expected 0 (Mac replica 12-09: 0 people).
SELECT count(DISTINCT p.id) AS ny_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE 'ocd-jurisdiction/country:us/state:ny/%';
-- 0b. current-role classes for New York. Expected: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY 1 ORDER BY 1;
-- 0c. New York jurisdiction rows (the state row must exist; stop and reply if absent). Expected: the state row only (1 row, classification state).
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ny/%' ORDER BY id;
-- 0d. New York sessions and bills. Expected: no rows.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY s.identifier ORDER BY 1;
-- 0e. New York's state organizations. Expected: executive 1, legislature 1, lower 1, upper 1 (as for Vermont; paste what is there).
SELECT o.classification, count(*) FROM opencivicdata_organization o
  WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ny/government' GROUP BY 1 ORDER BY 1;
-- 0f. whole-table totals (they move whenever another state loads; paste them, not a stop reason).
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions;
```
**If 0a is not 0** (some New York people already exist): stop and reply before the trial; this note's counts assume none. 0g. The restore marker (RDS latest restorable time if you can read it, else "now" UTC). 0h. The people checkout: `rev-parse HEAD`, `git status -sb`, and the fetch result (`git cat-file -t 5290c688` prints `commit`).

## Part A. Trial (only under a go naming New York and this trial)
**Code:** people fork commit `5290c6886265da753298288f8432d785e2954f10` (or the one commit the go names, with the `git diff` check above empty); `os-people` from the container's `/opt/venv-openstates/bin/os-people`.
**Gates:** the go; not within 20 minutes of Sunday 02:00 UTC (12-13) or of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync people job or people load in the last 10 minutes; Part 0 matched. It touches only New York rows (and NY's municipality jurisdictions); it does not wait for another state's scrape (Vermont's run, if still going, is a different state).
1. `fetch`, prove the commit, make the worktree; paste HEAD and status of the checkout.
2. `os-people to-database ny --safe`. **Expected: processed about 553 person files, created about 553, updated 0, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** (nothing further) if `created` differs from 553 by more than a handful; any person is reported updated or missing; anything touches a state other than NY; more than 27 new jurisdiction rows; the state jurisdiction row is missing.

## Part A commit (REAL load; only under a go naming New York, "Part A commit" and the commit, and my `reply-verified-ny-people-trial`)
**Gates:** the above, plus the trial matched; nothing in flight (no ddp-sync people job, no NY probe or run); record "now" UTC as the rollback point.
1. Worktree as above; paste HEAD and status before.
2. `os-people to-database ny` once. **Expected: processed about 553, created about 553, updated 0, exit 0.**
3. Repeat `os-people to-database ny --safe`: **0 created, 0 updated.**
4. Re-run 0a, 0b, 0f. **Expected (derived from the YAML, not from a load): 0a about 553 (every file has a membership); 0b: upper 62 and lower 150 current legislators (Senate district 12 is a vacancy until 2027-01-01, so check the exact split against the YAML, not as a stop), executive for the active executive files; whole-table `persons` +553.** Paste the totals.
5. Paste HEAD and status of the production people checkout (identical to before).
6. Do **not** run a scrape, a refresh, `people_refresh`, the manifest rollout, or anything else. Wait for my `reply-verified-ny-people-load`.

## Rollback
None by SQL, by design (NY has no people today). The restore marker is the record. Removing people again is a new request with its own go.

## Not authorized
The real load before a go naming New York and "Part A commit"; any state other than `ny`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape, refresh or archive; the manifest; any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; a broker release; any recompute; a people refresh; `status: live`.

## PROPOSED pop-up wording for Ramon (PROPOSED only: NOT recorded as a go; his own words in the prod session are the go)
"Yes: load New York's people from the people fork at commit 5290c688, first as a trial (nothing saved), then for real only if the trial shows about 553 files created and nothing else; New York only; no scrape and no manifest change in this step."

## What I check on the Mac side after your report (read-only)
New York people counts on the Mac replica once it has caught up (0a, 0b, whole-table deltas by exactly your numbers, nothing for another state); `os-people lint ny` at the same commit (exit 0); `quality_check.py --structural ny` (people loaded passes; the other gates stay unrun until a scrape); then `reply-verified-ny-people-trial` / `-load`.

## What I could not verify (honest list)
* **The replica count of NY people today.** My read-only SQL tool points at a different database, the replica's api-v3 needs an API key I will not look for, and I did not touch the Docker containers. The only evidence is OPEN-1083 comment 29807 (12-09: 0 people). Part 0a is the proof.
* RDS itself; whether NY's 27 municipality jurisdictions already exist.

Tickets: OPEN-1083 (go-live), OPEN-146 (epic). Related: OPEN-1273 (people #84, vacancy date).

Written by the Website Upgrades session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
