# REQUEST (NOT A GO): Wisconsin people load (trial, then the real load under a go). Step 1 of 3 for Wisconsin. OPEN-1025 (epic OPEN-146). 2026-12-08, Onboard New States (ONS) helper

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Wisconsin. Ramon's 12-08 decision (PM relay): "Yes, prepare the requests (Recommended)". That is a decision to PREPARE these notes; it is not a go for any step in them. The dry run (Part A trial) and the real load (Part A commit) each need to be named in a go; Part 0 is read-only and needs none.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming Wisconsin:** `os-people to-database wi --safe` at the exact commit below; report the exact lines; do not do the real load.
3. **Part A commit, only under a go that names Wisconsin and "Part A commit" and the commit:** the real load, once.
4. **After it: one report note** `report-wi-people-loaded-OPEN-1025-<date>.md`, then stop and wait for my `reply-verified-wi-people-load`.

## Order (Wisconsin has three request notes; each is complete on its own)
1. **This note: people load.** 2. `request-wi-manifest-advance-and-cloud-lists-OPEN-1025-NOT-A-GO-20261208` (manifest `probing` to `scraping`). 3. `request-wi-first-scrape-OPEN-1025-NOT-A-GO-20261208` (one scrape). The only real order rules: people before the scrape (ddp-sync answers 409 for a state with no legislators), the manifest before the scrape (ddp-sync does not know a `probing` state). The people load and the manifest advance do not depend on each other; Ramon's go names the order.

## Why (plain words)
Wisconsin has no people in production (Mac replica: 0). The first scrape must find the legislators it matches sponsors and voters to. The probe on image v156 (revision 153, core `1db97f92`, 12-08, OPEN-1025 comment 29031) is YELLOW with no blocking gate failed; its Mac half read 0 of 229 stored roll-call voter rows unresolved when the people files are loaded into a throwaway database.

## Target (the go note names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`d6eaa6a6637738d1e9782bb098bd6cea25194751`** (PR #143 merge, 2026-12-08 00:23Z), read by me on 12-08 with `git ls-remote` and `git fetch ddp`. **Re-check before the go is written:** if main has moved, `git diff --name-only d6eaa6a6 <new main> -- data/wi` must be empty, otherwise I re-compute this note; the go must name one exact commit and you load that one, not a newer main.
* The last commit that touched `data/wi` is `f6f80b584c` (2026-12-03). **`git diff --stat 8512b56b65 d6eaa6a6 -- data/wi` is empty** (8512b56b is the production people checkout's HEAD per your 12-08 Part 0d for Montana, `ed15fa8`), so the Wisconsin files are the same at both commits. The commits between them touch only `data/mt` (83 files, #107) and one `data/me` file (#143).
* `os-people lint wi` on `d6eaa6a6` (scratch copy, my run 12-08): **exit 0**, 461 WI files, **5 warnings, all "no active roles"**: Meagan-Wolfe, Justin-M--Nickels, McBride-McBride, John-Martin-Antaramian, Dan-Toland (election administrator, municipal and executive files, not legislators). Nothing blocks the load.
* Files under `data/wi/`: **legislature 132** (33 Senate + 99 Assembly), **retired 233**, **executive 4**, **municipalities 11** (+ `municipalities.yml`), committees 80 (not loaded as people). 132 + 233 + 4 + 11 = **380 person files**; the helper's throwaway-database load of this data created **380, updated 0**.

## TRAPS (read before touching the checkout)
* **The production people checkout is NOT at the target** (it was at `8512b56b`, clean, on `main`, per your 12-08 note). Do **not** fast-forward, switch, detach or pull it on your own. Use the **separate-worktree method of your 12-04 US load** (`report-US-people-loaded-OK-stopped-Tedford-went-missing-vote-trial-14-of-14-20261204-0745.md`) and of the 12-08 Montana load: `git -C /opt/ddp-open-states/people fetch` (adds objects only; this fetch belongs to the go's scope), `git cat-file -t d6eaa6a6637738d1e9782bb098bd6cea25194751` prints `commit`, then a worktree `.wt-d6eaa6a6/` inside the people folder (excluded via `.git/info/exclude`) with `OS_PEOPLE_DIRECTORY` pointing at it. Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: they must be identical.
* `--safe` exits 1 on purpose (it is the dry pass) and still writes the municipality jurisdictions (harmless, idempotent). The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* Only `wi`. `os-people to-database` with any other state or `all` is not authorized.
* After the real load, **Wisconsin's legislators with future-dated roles do not exist**: the people repo has no 2027 turnover for Wisconsin yet (the 2027-28 legislature convenes 2027-01-04). That is a later people PR, not part of this request.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. Wisconsin people (members of a Wisconsin state organization). Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) AS wi_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Wisconsin';
-- 0b. current-role classes for Wisconsin. Mac replica 12-08: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:wi/government' GROUP BY 1 ORDER BY 1;
-- 0c. the state jurisdiction row (must exist). Mac replica: ocd-jurisdiction/country:us/state:wi/government | state
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:wi/%' ORDER BY id;
-- 0d. Wisconsin bills and sessions. Mac replica: no session rows at all (same as Tennessee before its load).
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:wi/government' GROUP BY s.identifier ORDER BY 1;
```
**Expected:** 0a = 0, 0b = no rows, 0c = the state row present (**stop and reply if it is absent**), 0d = no rows. Anything else: stop and say so before the trial.
0e. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0f. The people checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`, and the fetch result (is `d6eaa6a6` reachable).

## Part A. Trial (only under a go naming Wisconsin)
**Gates:** the go names Wisconsin and the exact commit; not within 20 minutes of Sunday 02:00 UTC or of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync people job or people load in the last 10 minutes; Part 0 matched. Do not wait for another state's run: this load touches only Wisconsin rows.
1. `fetch`, prove the commit, make the `.wt-d6eaa6a6` worktree; paste HEAD and status.
2. With the container's `/opt/venv-openstates/bin/os-people`: `os-people to-database wi --safe`. **Expected: created 380, updated 0, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** (do not do the real load) if: `created` differs from 380 by more than a handful; any person is reported updated or missing; anything touches a state other than Wisconsin; the state jurisdiction row is missing.

## Part A commit (only under a go that names Wisconsin, "Part A commit" and the commit)
1. Gates as above, and the trial matched. Record the restore marker ("now" UTC if RDS cannot be read).
2. `os-people to-database wi` once. **Expected: created 380, updated 0.** Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run Part 0a and 0b. **Expected (derived by me from the YAML on 12-08, not yet from a load): 0a about 369 (132 + 233 + 4); 0b: upper 33, lower 99, executive 3** (the three executive files with an active role: governor, lieutenant governor, attorney general); the rest no current role. Say if a count differs.
5. Do **not** run a scrape, a refresh, `people_refresh`, or anything else. Stop and wait for my `reply-verified-wi-people-load`.

## Rollback
None by SQL, by design: Wisconsin has 0 people today, so the "before" state is empty. The restore marker from Part 0e is the record. Removing the people again would be a new request with its own go.

## Not authorized
The real load before a go naming Wisconsin and "Part A commit"; any state other than `wi`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape or archive; the manifest (`advance-jurisdiction`, rollout); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute; any people refresh run.

## What I check on the Mac side after your report
Wisconsin people counts on the Mac replica once it has caught up (expect +369 state people and 11 municipality people; no row written for another state), the current-role counts above, `os-people lint wi` against the same commit, `quality_check.py --structural wi` (people loaded passes; the attribution gates stay unrun until a scrape), and the plan and ticket lines. Then `reply-verified-wi-people-load`.

Tickets: OPEN-1025 (go-live), OPEN-146 (epic). Related: OPEN-1253 and BROKER-694 (need Wisconsin votes, so need the scrape), OPEN-1377 (2027 session entry).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
