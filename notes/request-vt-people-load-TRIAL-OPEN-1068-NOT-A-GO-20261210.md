# REQUEST (NOT A GO): Vermont people load, step 1a of 4: the TRIAL (dry pass, nothing committed). OPEN-1068 (epic OPEN-146). 2026-12-10, Onboard New States

**NOT A GO. This is a request, not a go.** Ramon's decision of 2026-12-10 (quoted, relayed by the PM session, BROKER-692 comment 30218) is context, not a go the prod agent may act on: "approve the rule now. tell the prod agent to run the first scrape now." Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session (it asks Ramon for his go there). Part 0 reads only and needs no go.

Written by the Onboard New States session.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming Vermont and this trial:** `os-people to-database vt --safe` at the exact commit below; paste the exact lines; do NOT do the real load.
3. **Then one short report note** `report-vt-people-load-trial-OPEN-1068-<date>.md` and stop. The real load is a different request (`request-vt-people-load-REAL-HOLDS-UNTIL-GO-OPEN-1068-NOT-A-GO-20261210`) that holds until a go note names it, after I have verified the trial.

## Order (Vermont's first-scrape chain, four request notes; each complete on its own)
1a. **This note: people load, trial.** 1b. `request-vt-people-load-REAL-HOLDS-UNTIL-GO-OPEN-1068-NOT-A-GO-20261210` (ddp-open-states). 2. `request-vt-manifest-rollout-615-HOLDS-UNTIL-MERGED-OPEN-1237-OPEN-1068-NOT-A-GO-20261210` (ddp-open-states; holds until PR #615 is merged and the go names the main commit). 3. `request-vt-first-scrape-one-run-no-retry-OPEN-1068-NOT-A-GO-20261210` (ddp-sync). People before the scrape (ddp-sync answers 409 for a state with no legislators; the people load and the manifest rollout do not depend on each other); the manifest before the scrape (a `probing` state answers 404, not a scrape target).

## Why (plain words)
Vermont has no people in production (Mac replica 12-10 00:30Z: 0 people with a membership; the Vermont state jurisdiction row and its four state organizations exist; 0 sessions, 0 bills, 0 vote events). The first scrape matches sponsors and voters to legislators, so they must be loaded first. The v152 probe (100 bills, 629 person votes) resolved 611 names (gate J 2.9% unresolved, limit 4.7%; bare surnames Casey 8, White 8, Long 2); the real rate is read after the load and the scrape.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`5290c6886265da753298288f8432d785e2954f10`** (committed 2026-12-08 22:55 -0500 = 12-09 03:55Z), read by me in the dev people checkout after a fetch on 12-10. The last commit that touched `data/vt` is **`f6f80b584c`** (2026-12-03); **`git diff --name-only 5290c688 <new main> -- data/vt` must be empty** at the time of the go: if main has moved and that is not empty, I re-write this note; the go names one exact commit and you load that one, not a newer main. (Indiana's re-import used the same commit.)
* **File counts under `data/vt/` at that commit (my `git ls-tree`):** legislature **180**, retired **352**, executive **4**, municipalities **1** (the Burlington mayor, Miro Weinberger; the folder also holds `municipalities.yml`), committees 50 (not loaded as people). **Person files: 180 + 352 + 4 + 1 = 537.** The Jira ticket's "180 files" is the legislature folder only (the 180 current seats: 30 Senate + 150 House); the load reads all four person folders, so the trial's "processed" number should be about **537** (my derivation from file counts, as for Indiana's 346; I have not run a load: the trial's number is the real figure).
* **`os-people lint vt`** on a scratch copy of `data/vt` + `settings.yml` at `5290c688` (dev venv, my run 12-10): **exit 0**, one warning: "no active roles" on `Miro-Weinberger-4c3d2785-3844-4d47-8e30-a5ac9a1d9d40.yml` (a mayor file under `municipalities/`; harmless, not a legislator).

## TRAPS (read before touching the checkout)
* **Do not move the production people checkout** (do not fast-forward, switch, detach or pull it). Use the separate-worktree method of your 12-08 Indiana and Montana loads and 12-09 Indiana re-import (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` inside the people folder excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: they must be identical. The fetch belongs to the go's scope.
* `--safe` exits 1 on purpose (the dry pass) and still writes the municipality jurisdictions (Burlington; harmless, idempotent). The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* **Only `vt`.** `os-people to-database` with any other state or `all` is not authorized.
* Vermont's next biennium (2027-2028) starts 2027-01-06; the people repo has no 2027 turnover yet. That is a later people PR, not part of this request.

## Part 0. Read-only baselines on production (now; paste the lines)
```sql
-- 0a. Vermont people (members of a Vermont state organization). Mac replica 12-10 00:30Z: 0.
SELECT count(DISTINCT p.id) AS vt_people FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Vermont';
-- 0b. current-role classes for Vermont. Mac replica: no rows.
SELECT p."current_role"->>'org_classification' AS oc, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/state:vt/government' GROUP BY 1 ORDER BY 1;
-- 0c. the state jurisdiction row (must exist). Mac replica: ocd-jurisdiction/country:us/state:vt/government | state
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:vt/%' ORDER BY id;
-- 0d. Vermont sessions and bills. Mac replica: no rows (no session rows, no bills).
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:vt/government' GROUP BY s.identifier ORDER BY 1;
-- 0e. Vermont's four state organizations. Mac replica: executive 1, legislature 1, lower 1, upper 1.
SELECT o.classification, count(*) FROM opencivicdata_organization o
  WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/state:vt/government' GROUP BY 1 ORDER BY 1;
-- 0f. whole-table totals. Mac replica 12-10 00:30Z: persons 19300, memberships 44273, jurisdictions 1770.
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships,
       (SELECT count(*) FROM opencivicdata_jurisdiction) AS jurisdictions;
```
**Expected:** 0a = 0, 0b = no rows, 0c = the state row present (**stop and reply if it is absent**), 0d = no rows, 0e = the four rows above. **The totals in 0f will have moved if another state's load ran after my read (Indiana, California, Connecticut and New Jersey were loaded recently): that is not a stop reason, paste them; what matters is the Vermont numbers.** Anything else for Vermont: stop and say so before the trial.
0g. The restore marker: RDS latest restorable time if you can read it, else "now" UTC.
0h. The people checkout: `git -C /opt/ddp-open-states/people rev-parse HEAD` and `git status -sb`, and the fetch result (is `5290c688` reachable; `git cat-file -t 5290c688` prints `commit`).

## Part A. Trial (only under a go naming Vermont and this trial)
**Code:** people fork commit `5290c6886265da753298288f8432d785e2954f10` (above); `os-people` from the container's `/opt/venv-openstates/bin/os-people`. No other code is involved.
**Gates:** the go names Vermont and the exact commit; not within 20 minutes of Sunday 02:00 UTC or of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync people job or people load in the last 10 minutes; Part 0 matched. This load touches only Vermont rows (and Burlington's municipality jurisdiction), so it does not wait for another state's run.
1. `fetch`, prove the commit, make the worktree; paste HEAD and status of the checkout.
2. `os-people to-database vt --safe`. **Expected: processed about 537 person files (my derivation), created about 537, updated 0, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** (do not do anything further) if: `created` differs from 537 by more than a handful; any person is reported updated or missing; anything touches a state other than Vermont (a Burlington municipality jurisdiction row is expected and harmless); the state jurisdiction row is missing.

## Rollback
None needed: the trial commits no person rows (`--safe`); it can write the Burlington municipality jurisdiction (idempotent, harmless). Record the restore marker (Part 0g).

## Not authorized
The real load (it is the next note, under its own go); any state other than `vt`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape, refresh or archive; the manifest (`advance-jurisdiction`, rollout); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute; any people refresh run; `status: live`.

## What I check on the Mac side after your report
Nothing is committed by the trial, so the Mac replica stays at 0 Vermont people (I confirm it). I compare your printed counts with my file-count derivation (537) and read the exact lines; I then decide whether the real load request needs a corrected expectation. Then I post `reply-verified-vt-people-trial` here.

Tickets: OPEN-1068 (go-live), OPEN-146 (epic). Related: OPEN-1237 (#615), BROKER-692.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
