# REQUEST (NOT A GO): Vermont people load, step 1b of 4: the REAL load. HOLDS until a go note names it, and until I have verified the trial. OPEN-1068 (epic OPEN-146). 2026-12-10, Onboard New States

**NOT A GO. This is a request, not a go.** Ramon's decision of 2026-12-10 (quoted, relayed by the PM session, BROKER-692 comment 30218) is context, not a go the prod agent may act on: "approve the rule now. tell the prod agent to run the first scrape now." Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session (it asks Ramon for his go there). Part 0 reads only and needs no go.

Written by the Onboard New States session.

## What I need from you
1. **Do nothing from this note until a `go-` note quotes Ramon's own words naming Vermont, "Part A commit" and the people commit, AND my `reply-verified-vt-people-trial` exists** (it says the trial's numbers matched, or corrects the expectations below).
2. **Part 0, read-only, now:** the baselines below (paste the lines).
3. **Part A commit, only under that go:** the real load, once; then the repeat dry pass; then Part 0a/0b again.
4. **After it: one report note** `report-vt-people-loaded-OPEN-1068-<date>.md`, then stop and wait for my `reply-verified-vt-people-load`. **Do not start the manifest rollout or the scrape from this note.**

## Order
1a. `request-vt-people-load-TRIAL-OPEN-1068-NOT-A-GO-20261210`. 1b. **This note.** 2. `request-vt-manifest-rollout-615-HOLDS-UNTIL-MERGED-OPEN-1237-OPEN-1068-NOT-A-GO-20261210`. 3. `request-vt-first-scrape-one-run-no-retry-OPEN-1068-NOT-A-GO-20261210` (ddp-sync).

## Why (plain words)
Same as the trial note: Vermont has no people in production, and the first scrape needs them. The real load writes about 537 person rows (180 current legislators, 352 former, 4 executive, 1 mayor).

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

## Part A commit (only under a go that names Vermont, "Part A commit" and the commit)
**Code:** people fork commit `5290c6886265da753298288f8432d785e2954f10` (or the one commit the go names; if it differs, the `git diff --name-only` check above must be empty). **Gates:** the go; the trial matched (my `reply-verified-vt-people-trial`); **nothing in flight** (no ddp-sync people job or people load in the last 10 minutes, no Vermont probe, no Vermont run); not within 20 minutes of Sunday 02:00 UTC or a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); Part 0 matched; **rollback point: record "now" UTC** (you cannot read the RDS latest restorable time).
1. Worktree as in the trap above; paste HEAD and status before.
2. `os-people to-database vt` once. **Expected: processed about 537, created about 537, updated 0, exit 0.** Paste the lines.
3. Repeat `os-people to-database vt --safe`: **0 created, 0 updated.**
4. Re-run Part 0a and 0b. **Expected (derived from the YAML, not from a load): 0a about 537 people with any membership (180 + 352 + 4 state organizations = 536, plus Burlington's mayor 1; the exact split is data for me, not a stop reason after the load); 0b: upper 30, lower 150, executive for the active executive files (about 4 or fewer).** Paste the whole-table totals again.
5. Paste HEAD and status of the production people checkout (identical to before).
6. Do **not** run a scrape, a refresh, `people_refresh`, the manifest rollout, or anything else. Stop and wait for my `reply-verified-vt-people-load`.

## Rollback
None by SQL, by design: Vermont has 0 people today, so the "before" state is empty. The restore marker is the record. Removing the people again would be a new request with its own go.

## Not authorized
The real load before a go naming Vermont and "Part A commit"; any state other than `vt`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape, refresh or archive; the manifest (`advance-jurisdiction`, rollout); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release; any recompute; any people refresh run; `status: live`.

## What I check on the Mac side after your report (all read-only)
* Vermont people counts on the Mac replica once it has caught up (subscription `ddp_legbot_subscription` lag first): 0a and the current-role counts equal to your report; whole-table persons / memberships / jurisdictions moved by exactly your numbers and nothing for another state; the Vermont organizations unchanged (4).
* `os-people lint vt` against the same commit (exit 0, the one Miro-Weinberger warning).
* `quality_check.py --structural vt` on the replica (people loaded passes; the attribution gates stay unrun until a scrape).
* The plan and ticket lines; then `reply-verified-vt-people-load`. What I cannot check: RDS-side lag and RDS row counts (the Mac replica only sees the load after the commit).

Tickets: OPEN-1068 (go-live), OPEN-146 (epic). Related: OPEN-1237 (#615), BROKER-692.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
