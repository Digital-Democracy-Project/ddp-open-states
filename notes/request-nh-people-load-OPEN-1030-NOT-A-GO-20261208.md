# REQUEST (NOT A GO): New Hampshire people load (read-only baseline now; trial and real load only under a go). Step 1 of 3 for New Hampshire. OPEN-1030 (epic OPEN-146). 2026-12-08, Broker Upgrades (2)

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming New Hampshire. Ramon's 12-08 pop-up decisions (PM relay): the first New Hampshire scrape is the whole session in one run, and these requests are prepared as NOT A GO notes. That is a decision to PREPARE; it is not a go for any step. Part 0 is read-only and needs no go.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming New Hampshire:** `os-people to-database nh --safe` at the exact commit below, in a separate worktree; report the exact lines; do not do the real load.
3. **Part A commit, only under a go that names New Hampshire, "Part A commit" and the commit:** the real load, once.
4. **After it: one report note** `report-nh-people-loaded-OPEN-1030-<date>.md`, then stop and wait for my `reply-verified-nh-people-load`.

## Order (three New Hampshire notes; each complete on its own)
1. **This note: people load.** 2. `request-nh-manifest-advance-OPEN-1030-NOT-A-GO-20261208` (manifest `probing` to `scraping`; the PR is ticket OPEN-1403, not merged yet). 3. `request-nh-first-scrape-OPEN-1030-NOT-A-GO-20261208` (one whole-session scrape). People and manifest are independent of each other; both come before the scrape (ddp-sync answers 409 for a state with no legislators; a `probing` state is not a scrape target).

## Why (plain words)
New Hampshire has no people in production (Mac replica 12-08: 0 people, 0 bills, no session rows). The first scrape must find the legislators it matches sponsors and voters to.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`d6eaa6a6637738d1e9782bb098bd6cea25194751`** (PR #143 merge, 2026-12-08), read by me on 12-08 with `git fetch ddp`. **Re-check before the go is written:** if main has moved, `git diff --name-only d6eaa6a6 <new main> -- data/nh` must be empty, otherwise I re-compute this note; the go names one exact commit.
* The last commit that touched `data/nh` is `963042c502` (2026-12-03). `git diff --stat 8512b56b d6eaa6a6 -- data/nh` is empty (8512b56b is the production people checkout's HEAD per your 12-08 Wisconsin note), so the New Hampshire files are the same at both commits.
* `os-people lint nh` on `d6eaa6a6` (scratch copy, my run 12-08): **exit 0**; 5 warnings, all "no active roles": Jim-Donchess, Jim-Bouley, Russell-Dean (retired-style files) and the executive files David-M-Scanlan and John-Formella (not legislators); lint also lists **13 vacancies** (House seats, until 2027-02-03). Nothing blocks the load.
* Files under `data/nh/`: **legislature 411, retired 1,050, executive 3, municipalities 3** (committees 40, not loaded as people) = **1,467 person files**. I did **not** run the throwaway-database load (I have no loaded count to promise; the trial reports it).

## TRAPS
* The production people checkout is **not** moved by you for this: use the separate-worktree method of your 12-04 US load and the 12-08 Montana and Wisconsin loads (`git fetch` adds objects only; `git cat-file -t d6eaa6a6637738d1e9782bb098bd6cea25194751` prints `commit`; a worktree `.wt-d6eaa6a6/` with `OS_PEOPLE_DIRECTORY` pointing at it). Paste `rev-parse HEAD` of the worktree.
* `--safe` exits 1 on purpose (the dry pass) and still writes the municipality jurisdictions (harmless). The real load exits 0; a repeat `--safe` after it must show 0 created and 0 updated.
* Only `nh`. Any other state or `all` is not authorized.
* New Hampshire's **2027 turnover is not in the people repo yet** (the 2027 session starts 2027-01-06): later people PR, not part of this request.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. New Hampshire people. Mac replica 12-08: 0.
SELECT count(DISTINCT p.id) FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'New Hampshire';
-- 0b. the state jurisdiction row (must exist).
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:nh/%' ORDER BY id;
-- 0c. New Hampshire sessions and bills. Mac replica 12-08: no session rows, 0 bills.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE j.name = 'New Hampshire' GROUP BY 1 ORDER BY 1;
```
Also paste: the production people checkout's HEAD (`git -C <people checkout> rev-parse HEAD`) and `git status --short | wc -l`; and whether any ddp-sync or people load is running now.

## Not authorized
Any other state, `all`, a refresh, a scrape, a manifest change, a restart, moving the production checkout, any value or secret in a reply.

## What I check on the Mac side afterwards
When the replica catches up: New Hampshire people count equals your report; 0 unresolved; the count of legislators with a current role (about the 411 legislature files, minus vacancies); other states unchanged; then `reply-verified-nh-people-load`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
