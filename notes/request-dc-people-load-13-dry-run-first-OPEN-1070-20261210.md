# REQUEST (NOT A GO): D.C. people load, dry run first (13 council members). OPEN-1070 (epic OPEN-146). 2026-12-10, Research Questions session [345cd1], Ramon asleep

**NOT A GO. This holds for Ramon's own go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words from your own session. Part 0 and the first-pass trial's read-only baselines are the only things you may do without a go. Ramon's relayed 12-10 request is for a D.C. full scrape (see `request-dc-full-scrape-and-bill-totals-evaluation-OPEN-1070-20261210.md`, ddp-sync, commit bc17d49); this is its step 6 (people before the scrape: ddp-sync answers 409 for a `scraping` state with 0 legislators). It does not depend on the manifest rollout and the manifest rollout does not depend on it.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming D.C. and this trial:** `os-people to-database dc --safe` at the exact commit below; paste the exact lines; do NOT do the real load.
3. **Part B real load, only under a SECOND go that names the real load,** after I have verified the trial and posted `reply-verified-dc-people-trial`.
4. A short report note after each part, then stop.

## Why (plain words)
The Mac replica holds no D.C. legislators (0 people with a D.C. membership, 0 people whose current jurisdiction is D.C.). The D.C. state jurisdiction row and its two organizations (executive, legislature) exist (Mac replica 12-10). The first scrape matches sponsors and voters to legislators, so they must be loaded first, otherwise votes and sponsors store names with no person. D.C. is unicameral: all 13 members sit in the one `legislature` organization (no upper or lower).

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`5290c6886265da753298288f8432d785e2954f10`** (my fetch of the dev people checkout, remote `ddp`, 12-10). The last commit touching `data/dc` person folders is `835c85b3c1` (2026-10-22, "Merge PR #4185 ... legislators update dc"; the 12-08 `3fba536f` named in the earlier note has identical `data/dc`). **`git diff --name-only 5290c688 <new main> -- data/dc` must be empty at the time of the go**; if not, I re-write this note; you load the one named commit, not a newer main. There is NO unmerged PR in the path: the D.C. files are already on the fork's main. (`gh pr list --repo Digital-Democracy-Project/people --search District --state all` shows no D.C. PR, open or closed; the only people-fork D.C. content PR is the upstream catch-up #18, merged.)
* **File counts under `data/dc/` at that commit (my `git ls-tree`):** legislature **13**, retired **21**, executive **1** (Mayor Muriel Bowser), committees 10 (not loaded as people), no municipalities folder. **Person files: 13 + 21 + 1 = 35**, so the trial's "processed" number should be about **35** (my derivation, as for Vermont's 537; the trial's number is the real figure). "13 people" in the request is the legislature folder (12 seats plus the Chairman: 8 ward, 4 at-large, 1 Chairman).
* **`os-people lint dc`** on a scratch copy of `data/dc` plus `settings.yml` at `5290c688` (dev venv, my run 12-10): **exit 0, no warnings**.

## TRAPS (same as the Vermont, Indiana and Montana loads)
* **Do not move the production people checkout.** Use the separate-worktree method (`git -C /opt/ddp-open-states/people fetch`, `git cat-file -t <commit>` prints `commit`, a worktree `.wt-<short>/` excluded via `.git/info/exclude`, `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` and `git status -sb` of the checkout before and after: identical.
* `--safe` exits 1 on purpose (the dry pass). The real load exits 0. A repeat `--safe` after the real load must show 0 created and 0 updated.
* **Only `dc`.** Any other state or `all` is not authorized. A "went missing" line: paste it and stop (Florida's appeared with an older version too; read it, do not guess).
* D.C. ward and council files for the map are a separate step (BROKER-686); the Delegate id mismatch is BROKER-744. Not part of this load.

## Part 0. Read-only baselines on production (now; paste the lines)
```sql
-- 0a. D.C. people (members of a D.C. organization). Mac replica 12-10: 0.
SELECT count(DISTINCT p.id) FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/district:dc/government';
-- 0b. people whose current jurisdiction is D.C. Mac replica: 0.
SELECT count(*) FROM opencivicdata_person
  WHERE current_jurisdiction_id = 'ocd-jurisdiction/country:us/district:dc/government';
-- 0c. the D.C. jurisdiction row (must exist). Mac replica: ocd-jurisdiction/country:us/district:dc/government | state
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%district:dc/%';
-- 0d. D.C. organizations. Mac replica: executive 1, legislature 1.
SELECT classification, count(*) FROM opencivicdata_organization
  WHERE jurisdiction_id = 'ocd-jurisdiction/country:us/district:dc/government' GROUP BY 1 ORDER BY 1;
-- 0e. D.C. sessions and bills. Mac replica: no rows.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/district:dc/government' GROUP BY 1 ORDER BY 1;
-- 0f. whole-table totals. Mac replica 12-10 19:30 local: persons 19300, memberships 44273, jurisdictions 1770 (other loads may have moved them: not a stop reason).
SELECT (SELECT count(*) FROM opencivicdata_person), (SELECT count(*) FROM opencivicdata_membership), (SELECT count(*) FROM opencivicdata_jurisdiction);
```
**Expected:** 0a = 0, 0b = 0, 0c = the row present (**stop and reply if absent**), 0d = executive 1 and legislature 1, 0e = no rows. 0g: the restore marker (RDS latest restorable time if you can read it, else "now" UTC). 0h: the people checkout `rev-parse HEAD`, `git status -sb`, and whether `5290c688` is reachable after the fetch.

## Part A. Trial (only under a go naming D.C. and this trial)
**Code:** people fork `5290c6886265da753298288f8432d785e2954f10`; `os-people` from the container's `/opt/venv-openstates/bin/os-people`.
**Gates:** the go names D.C. and the commit; not within 20 minutes of Sunday 02:00 UTC or a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC); no ddp-sync people job or people load in the last 10 minutes; Part 0 matched.
1. Fetch, prove the commit, make the worktree; paste HEAD and status of the checkout.
2. `os-people to-database dc --safe`. **Expected: processed about 35 person files, created about 35, updated 0, no "went missing" line.** Paste the exact lines.
3. **Stop and reply** if: `created` differs from 35 by more than a handful; any person is reported updated or missing; anything touches a state other than D.C.; the D.C. jurisdiction row is missing.

## Part B. Real load (HOLDS until a go note names the real load, after my `reply-verified-dc-people-trial`)
Same commit and worktree; `os-people to-database dc` (no `--safe`), exit 0; then a repeat `--safe` must show 0 created and 0 updated. After: paste the counts of 0a and 0b (expected 13 current legislators in the D.C. legislature organization, plus retired members and the mayor), and 0f.

## Rollback
Part A commits no person rows (`--safe`). Part B: the restore marker (0g); any rollback is your call and Ramon's, not part of this request.

## Not authorized
The real load before its own go; any state other than `dc`; `all`; moving, switching, detaching or pulling the production people checkout; any scrape, refresh or archive; the manifest rollout (`advance-jurisdiction`, rollout script); any ddp-sync change or restart; session rows; `replica_routing`; LegBot; Voatz; any broker release or `onboard_jurisdiction`; any recompute; `status: live`.

## What I check on the Mac side afterwards
After the trial: the Mac replica stays at 0 D.C. people (I confirm). After the real load: counts of D.C. people and memberships on the replica against yours (the replica follows RDS with lag: I say what I could not check), other states unchanged, whole-table totals. Then `reply-verified-dc-people-...`.

Tickets: OPEN-1070 (go-live), OPEN-146 (epic). Related: OPEN-1480 (manifest to `scraping`, held draft PR), BROKER-686, BROKER-744.

Research Questions session [345cd1]

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
