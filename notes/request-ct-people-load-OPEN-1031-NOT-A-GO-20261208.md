# REQUEST (NOT A GO): Connecticut people load (trial, then the real load, each under its own go). OPEN-1031 (epic OPEN-146). 2026-12-08, PM session

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Connecticut. Part 0 is read-only and needs no go. The trial (Part A) and the real load (Part A commit) are two separate goes.

## What I need from you
1. **Part 0, read-only, now:** the baselines below, whole-table counts included (paste the lines).
2. **Part A trial, only under a go naming Connecticut and the commit:** `os-people to-database ct --safe` at the exact commit below; paste the exact lines; do not do the real load.
3. **Part A commit, only under a separate go that names Connecticut, "Part A commit" and the commit:** the real load, once.
4. **After it: one report note** `report-ct-people-loaded-OPEN-1031-<date>.md`, then stop and wait for my `reply-verified-ct-people-load`.

## Order for Connecticut (three steps; this note is step 1)
1. **People load (this note).** 2. Manifest settings (`probing` to `scraping`, cloud lists): **no draft PR exists yet for Connecticut**; it will be a separate `request-` note after Ramon accepts the inputs. 3. The first scrape: separate request, and **it is also blocked by the scraper side** (the 12-08 probe on v157 was RED, gate D `KeyError: 'comm_code'`; fix #496 is merged; a re-probe on v158 needs its own go; see `info-ct-reprobe-on-v158-OPEN-1031-OPEN-1404-NOT-A-GO-20261208`). The people load does not depend on any of that, and the first scrape needs the people loaded first (ddp-sync answers 409 for a state with no legislators).

## Why (plain words)
Connecticut has no people in production (Mac replica 12-08, 19:41Z: 0 persons with a Connecticut membership, 0 same-id persons, 0 Connecticut bills, 0 sessions, 1 jurisdiction row, the state row `ocd-jurisdiction/country:us/state:ct/government`). The first scrape matches sponsors and voters to legislators, so they must exist first.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`4d6d29b9b4fe0021e18ba6b14a6cadf147034cca`** (merge of #142, 2026-12-08 14:39 -0500), read by me on 12-08. The Connecticut person files and `municipalities.yml` have not changed since `fac05f11ea` (2026-11-03): `git diff --stat fac05f11ea 4d6d29b9 -- data/ct/legislature data/ct/executive data/ct/retired data/ct/municipalities data/ct/municipalities.yml` is empty (the later `data/ct` commit `f6f80b584c`, 11-19, touches committees only, which this load does not read). **Re-check before the go is written:** if main has moved, `git diff --name-only 4d6d29b9 <new main> -- data/ct` must be empty, otherwise I re-compute this note. The go must name one exact commit and you load that one, not a newer main. (Any older commit whose `data/ct` is identical also gives the same result, as for Indiana's trial; paste which one you used.)

**Lint (my run 12-08, scratch export of `data/ct` and `settings.yml` at 4d6d29b9, new empty directory, `python -I`, dev venv, `OS_PEOPLE_DIRECTORY` on the scratch):**
* `os-people lint ct --ignore-role-warnings`: **exit 0**, no messages.
* `os-people lint ct` (strict): **exit 0**, 5 messages, all of one kind, `no active roles`: five mayor files under `municipalities/` (Kupchick of Fairfield, O'Leary of Waterbury, Cassetti of Ansonia, Bronin of Hartford, Ganim of Bridgeport; each one mayor role ended 2023-11-07 or 2023-12-31). Stale city data, not a state-legislator problem; not a reason to hold.

## Files the load reads (my count from the YAML; `os-people to-database` walks `legislature/`, `executive/`, `municipalities/`, `retired/`; committees are not read)
| directory | files | notes |
|---|---|---|
| legislature | **187** | **151 House (lower) + 36 Senate (upper)**, every one with an open-ended seat role in the Connecticut state jurisdiction |
| executive | **4** | Ned Lamont (governor), Susan Bysiewicz (lieutenant governor), Stephanie Thomas (secretary of state), William Tong (attorney general); all roles end 2027-01-06 (so current today) |
| municipalities | **7** | one mayor each: Fairfield, Ansonia, Bridgeport, Hartford, Waterbury (all five ended 2023) and North Branford, Wallingford (end 2027-11-30, current) |
| retired | **271** | 258 state-only, 12 city-only (mayors), 1 state and city |
| **total person files = processed** | **469** | **469 distinct ids, 0 duplicate ids**; every file has at least one role |

**Expected `processed 469 person files, 469 created, 0 updated`** (derived from the files; I have not run a load, the trial's number is the real figure). The load's "processed" counts distinct person ids.

Also loaded: `municipalities.yml` has 21 lines, **20 distinct** place jurisdictions (Stratford is listed twice; harmless, idempotent). None of the 20 exists on the Mac replica today (0 `state:ct/place:` rows). **`--safe` still writes these city jurisdiction rows** (as Alaska's 12-01 practice run did; harmless).

**Same name under another id (Mac replica, counts only):** 9 persons on the replica share a name with 8 of the 469 Connecticut files (one each in FL, IN, MD, ME, MI, MN, SC, TN, US: common names, other states). Same-id matches: **0**. They are different people; nothing merges (the load matches by id). No action; stated so a "created 469" is not read as hiding a duplicate.

## TRAPS (read before touching the checkout)
* **Do not move the production people checkout** (no fast-forward, switch, detach or pull). Use the separate-worktree method of your Indiana and Illinois trials and your Montana load (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: identical. The fetch belongs to the go's scope.
* `--safe` exits 1 on purpose (the dry pass). The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* Only `ct`. `os-people to-database` with any other state or `all` is not authorized.
* **Count per jurisdiction, not per city:** the state's people are the ones with a membership in the state organization; the 20 people with a city role (7 mayors, 12 retired mayors, 1 both) are separate. Do not read "20 city people" as a state count.
* The people repo has no 2027 turnover for Connecticut yet (the January 2027 session; the executive terms end 2027-01-06). That is a later people PR, not part of this request.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. Connecticut state people. Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) AS ct_state_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%state:ct/government';
-- 0b. current-role classes for Connecticut. Mac replica 12-08: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p WHERE p.current_jurisdiction_id LIKE '%state:ct/%' GROUP BY 1 ORDER BY 1;
-- 0c. Connecticut jurisdiction rows. Mac replica: the state row only (classification state), 0 place rows.
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ct/%' ORDER BY id;
-- 0d. Connecticut sessions and bills. Mac replica: no rows.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id LIKE '%state:ct/%' GROUP BY s.identifier ORDER BY 1;
-- 0g. whole-table "before" (so the load's effect on other states is provable). Mac replica 12-08 19:41Z: persons 17767, memberships 41344, jurisdictions 1474, persons with a state-classified membership 15871, persons with a place membership 1122.
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions;
SELECT count(DISTINCT m.person_id) AS persons_state_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.classification = 'state';
SELECT count(DISTINCT m.person_id) AS persons_place_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.id LIKE '%place:%';
-- 0h. does any of the 469 ids already exist? Mac replica: 0 (a spot check is enough: the Connecticut ids are in the YAML names).
```
**Expected:** 0a = 0, 0b = no rows, 0c = the state row only (**stop and reply if the state row is absent**), 0d = no rows. Anything else: stop and say so before the trial. Whole-table numbers will differ from my Mac figures by whatever else changed; paste yours, they are the "before".
0e. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0f. The people checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`, and the fetch result (is `4d6d29b9` reachable).

## Part A. Trial (only under a go naming Connecticut)
**Gates:** the go names Connecticut and the exact commit; not within 20 minutes of Sunday 02:00 UTC or of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync job or people load in the last 10 to 12 minutes; nothing in flight; Part 0 matched. This load touches only Connecticut rows (and the 20 Connecticut city jurisdiction rows).
1. `fetch`, prove the commit, make the worktree; paste HEAD and status.
2. With the container's `/opt/venv-openstates/bin/os-people`: `os-people to-database ct --safe`. **Expected: `processed 469 person files, 469 created, 0 updated`, no "went missing" line, then `ran in safe mode, no changes were made`.** Paste the exact lines.
3. **Stop and reply** (no real load) if: `created` differs from 469 by more than a handful; any person is reported updated or missing; anything touches a state other than Connecticut; the state jurisdiction row is missing.

## Part A commit (only under a separate go that names Connecticut, "Part A commit" and the commit)
1. Gates as above, and the trial matched. Record the restore marker ("now" UTC if RDS cannot be read).
2. `os-people to-database ct` once. Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run Part 0a, 0b, 0c and 0g. **Expected (derived by me from the YAML, not from a load):**
   * **0a about 450** (state people: 187 + 4 + 258 + 1 state-only or state-and-city retired);
   * **0b about: lower 151, upper 36, executive 4** (the four executive files; the five mayors with 2023 end dates and the retired are not current);
   * **0c: the state row plus 20 place rows** (the `state:ct/place:*` jurisdictions from `municipalities.yml`);
   * **city-role people about 20** (7 + 12 + 1);
   * 0g: persons +469, other states unchanged. Say if a count differs; after the load the difference is data for me, not a stop reason.
5. Do **not** run a scrape, a refresh, `people_refresh`, or anything else. Stop and wait for my `reply-verified-ct-people-load`.

## Rollback
None by SQL, by design: Connecticut has 0 people today, so the "before" state is empty. The restore marker from Part 0e is the record. Removing the people again would be a new request with its own go.

## Not authorized
The trial before a go naming Connecticut and the commit; the real load before a separate go naming "Part A commit"; any state other than `ct`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape or archive; the manifest (`advance-jurisdiction`, rollout, cloud lists, timing); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute; any people refresh run; any probe or live read of a Connecticut site.

## What I check on the Mac side after your report
Connecticut people counts on the Mac replica once it has caught up (no row written for another state; whole-table totals equal before plus 469), current-role counts (151 / 36 / 4), the 20 place rows, `os-people lint ct` against the same commit, `quality_check.py --structural ct` (people loaded passes; the attribution gates stay unrun until a scrape), and the plan and ticket lines. Then `reply-verified-ct-people-load`.

Tickets: OPEN-1031 (go-live), OPEN-146 (epic). Related: OPEN-1404 (scraper header fix, #496 merged), OPEN-1041 (FTP, Done).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
