# REQUEST (NOT A GO): Indiana people load (trial, then the real load under a go). Step 1 of 3 for Indiana. OPEN-1085 (epic OPEN-146). 2026-12-08, Onboard New States

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Indiana. Part 0 is read-only and needs no go. The trial (Part A) and the real load (Part A commit) each need to be named in a go.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming Indiana:** `os-people to-database in --safe` at the exact commit below; report the exact lines; do not do the real load.
3. **Part A commit, only under a go that names Indiana, "Part A commit" and the commit:** the real load, once.
4. **After it: one report note** `report-in-people-loaded-OPEN-1085-<date>.md`, then stop and wait for my `reply-verified-in-people-load`.

## Order (Indiana has three request notes; each complete on its own)
1. **This note: people load.** 2. `request-in-manifest-advance-and-cloud-lists-OPEN-1085-NOT-A-GO-20261208` (`probing` to `scraping`; blocked on Ramon-only inputs). 3. `request-in-first-scrape-OPEN-1085-NOT-A-GO-20261208`. People before the scrape (ddp-sync answers 409 for a state with no legislators); the people load and the manifest advance do not depend on each other. See also `info-indiana-probe-on-v158-and-the-order-of-the-three-requests-NOT-A-GO-OPEN-1085-20261208`.

## Why (plain words)
Indiana has no people in production (Mac replica 12-08: 0 persons, 0 memberships; the Indiana jurisdiction row exists with 0 bills). The first scrape must find the legislators it matches sponsors and voters to. The v111 probe's 77 roll calls carried named voters equal to the counts in 77 of 77 events; whether every name resolves to a person is read after the load and the scrape (Stage 3 gates).

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`552ca6a5874d8cb084be448ab18c70738b5f8b70`** (2026-12-08 15:59Z), read by me on 12-08. **`git diff --stat d6eaa6a6637738d1e9782bb098bd6cea25194751 552ca6a5 -- data/in` is empty**: the Indiana files are the same at `d6eaa6a6` (the Wisconsin and New Hampshire target) and at this main; the last commit that touched `data/in` is `f6f80b584c` (2026-12-03). **Re-check before the go is written:** if main has moved, `git diff --name-only 552ca6a5 <new main> -- data/in` must be empty, otherwise I re-compute this note; the go must name one exact commit and you load that one, not a newer main.
* `os-people lint in` on `552ca6a5` (scratch copy of `data/in` and `settings.yml`, my run 12-08): **exit 0**, no warnings printed.
* Files under `data/in/` (420): **legislature 150**, **retired 190**, **executive 4** (Todd Rokita, Mike Braun, Micah Beckwith, Diego Morales), **municipalities 2** (Joe Hogsett, Stephanie Terry), committees 73 (not loaded as people). Person files: 150 + 190 + 4 + 2 = **346**. **I derived 346 from the file counts; I have not run a load, so the trial's "created" number is the real figure** (Wisconsin's helper measured its count in a throwaway database; I did not for Indiana).

## TRAPS (read before touching the checkout)
* **Do not move the production people checkout** (do not fast-forward, switch, detach or pull it). Use the separate-worktree method of your 12-04 US load and your 12-08 Montana load (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: they must be identical. The fetch belongs to the go's scope.
* `--safe` exits 1 on purpose (the dry pass) and still writes the municipality jurisdictions (harmless, idempotent). The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* Only `in`. `os-people to-database` with any other state or `all` is not authorized.
* The people repo has no 2027 turnover for Indiana yet (the 125th General Assembly convenes in January 2027; the legislature's page gives latest reconvene day 2027-01-25). That is a later people PR, not part of this request.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. Indiana people (members of an Indiana state organization). Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) AS in_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Indiana';
-- 0b. current-role classes for Indiana. Mac replica 12-08: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government' GROUP BY 1 ORDER BY 1;
-- 0c. the state jurisdiction row (must exist). Mac replica: ocd-jurisdiction/country:us/state:in/government | state
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:in/%' ORDER BY id;
-- 0d. Indiana bills and sessions. Mac replica: 0 bills (no session rows expected).
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:in/government' GROUP BY s.identifier ORDER BY 1;
```
**Expected:** 0a = 0, 0b = no rows, 0c = the state row present (**stop and reply if it is absent**), 0d = no rows. Anything else: stop and say so before the trial.
0e. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0f. The people checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`, and the fetch result (is `552ca6a5` reachable).

## Part A. Trial (only under a go naming Indiana)
**Gates:** the go names Indiana and the exact commit; not within 20 minutes of Sunday 02:00 UTC or of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync people job or people load in the last 10 minutes; Part 0 matched. Do not wait for another state's run: this load touches only Indiana rows.
1. `fetch`, prove the commit, make the worktree; paste HEAD and status.
2. With the container's `/opt/venv-openstates/bin/os-people`: `os-people to-database in --safe`. **Expected: created about 346 (my derivation from file counts), updated 0, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** (do not do the real load) if: `created` differs from 346 by more than a handful; any person is reported updated or missing; anything touches a state other than Indiana; the state jurisdiction row is missing.

## Part A commit (only under a go that names Indiana, "Part A commit" and the commit)
1. Gates as above, and the trial matched. Record the restore marker ("now" UTC if RDS cannot be read).
2. `os-people to-database in` once. Paste the lines.
3. Repeat `--safe`: **0 created, 0 updated**.
4. Re-run Part 0a and 0b. **Expected (derived by me from the YAML, not from a load): 0a about 344 (150 + 190 + 4); 0b about: upper 50 and lower 100 (the Indiana Senate has 50 seats and the House 100) plus executive for the active executive files.** Say if a count differs; the difference is data for me, not a stop reason after the load.
5. Do **not** run a scrape, a refresh, `people_refresh`, or anything else. Stop and wait for my `reply-verified-in-people-load`.

## Rollback
None by SQL, by design: Indiana has 0 people today, so the "before" state is empty. The restore marker from Part 0e is the record. Removing the people again would be a new request with its own go.

## Not authorized
The real load before a go naming Indiana and "Part A commit"; any state other than `in`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape or archive; the manifest (`advance-jurisdiction`, rollout); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute; any people refresh run.

## What I check on the Mac side after your report
Indiana people counts on the Mac replica once it has caught up (no row written for another state), the current-role counts, `os-people lint in` against the same commit, `quality_check.py --structural in` (people loaded passes; the attribution gates stay unrun until a scrape), and the plan and ticket lines. Then `reply-verified-in-people-load`.

Tickets: OPEN-1085 (go-live), OPEN-146 (epic). Related: OPEN-1087 (motion rules, merged #495), BROKER-664 (scorecard rules).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
