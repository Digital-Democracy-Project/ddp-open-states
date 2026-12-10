# REQUEST (NOT A GO; the trial and the load hold for Ramon's own go naming Colorado): Colorado people load. Step 1 of 3 for Colorado (people, manifest, first scrape). OPEN-1018 (epic OPEN-146). 2026-12-10, Broker Assistant session

**This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Colorado and this load. Part 0 is read-only and needs no go. The shape follows the New Hampshire load (`request-nh-people-load-OPEN-1030-NOT-A-GO-20261208`, done 2026-12-10, verified).

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming Colorado:** `os-people to-database co --safe` at the exact commit below, in a separate worktree; report the exact lines; do not do the real load.
3. **Part A commit, only under a go that names Colorado, "Part A commit" and the commit:** the real load, once, if the trial matches the numbers below.
4. **After it:** one report note `report-co-people-loaded-OPEN-1018-<date>.md`, then stop and wait for my `reply-verified-co-people-load`.

## Order and what this is NOT
Colorado needs three production steps in this order: **1. this people load**, 2. the manifest advance (a PR that does not exist yet, built when this one is asked for), 3. one first scrape. **Not yet ready for steps 2 and 3:** the session dates of 2021A, 2023B, 2024B and 2025B are wrong in the scraper's list (OPEN-1177; the real dates are now read from the official PDFs and recorded on that ticket, comment 30755) and need a scrapers fix and a new image BEFORE the first scrape, so the stored session rows are right. The people load does not depend on them.

## Why (plain words)
Colorado has no people in production (Mac replica 2026-12-10: 0 Colorado people, 0 bills; the state jurisdiction row exists). The first scrape must find the legislators it matches sponsors and voters to.

## Target (the go names the exact commit)
people fork `Digital-Democracy-Project/people` `main` = **`123406697ed908e7b7a05dcd0c8f1674ab90119f`** (2026-12-10). **Re-check before the go is written:** if `main` has moved, `git diff --name-only 123406697ed908e7b7a05dcd0c8f1674ab90119f <new main> -- data/co` must be empty or the go names the new commit. The last commit that touched `data/co` is `210a8a2f` (2026-12-03, OPEN-1282, Senate District 21 re-election).
* **Files under `data/co/` (MEASURED by me): legislature 100, retired 250, executive 4, municipalities 10** (committees 45 are not loaded as people) = **364 person files**. New Hampshire's loaded count equalled its file count exactly (1,467 = 411 + 1,050 + 3 + 3), so **the trial should show created 364, updated 0, errors 0** (if "updated" is not 0 or created differs, STOP: the number is the file count, a difference means a person already exists under another path).
* `os-people lint co` on `123406697ed9` (scratch copy, my run 2026-12-10): **exit 0**; 5 warnings, all "no active roles" (people with no current role; warnings, not errors).
* The Colorado 2027 turnover (members elected in November 2026 who take their seats on 2027-01-11) is **not all in the people repo yet** (OPEN-1276, OPEN-1282 comments): a LATER people PR and a re-import, not part of this request.

## TRAPS (from the New Hampshire load)
* The production people checkout is **not** moved by you for this: use the separate-worktree method of the New Hampshire, Wisconsin and Montana loads (`git fetch` adds objects only; `git cat-file -t 123406697ed908e7b7a05dcd0c8f1674ab90119f` prints `commit`).
* `--safe` exits 1 on purpose (the dry pass) and still writes the municipality jurisdictions (harmless). The real load exits 0; a repeat `--safe` after it must show 0 created and 0 updated.
* Only `co`. Any other state or `all` is not authorized.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. Colorado people. Mac replica 2026-12-10: 0.
SELECT count(DISTINCT p.id) FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'Colorado';
-- 0b. the state jurisdiction row (must exist).
SELECT id, classification FROM opencivicdata_jurisdiction WHERE id LIKE '%state:co/%' ORDER BY id;
-- 0c. Colorado sessions and bills. Mac replica 2026-12-10: 0 bills.
SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s
  JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id
  LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id
  WHERE j.name = 'Colorado' GROUP BY 1 ORDER BY 1;
```
Also paste: the production people checkout's HEAD and `git status --short | wc -l`; and whether any ddp-sync or people load is running now.

## Not authorized
Any other state, `all`, a refresh, a scrape, a manifest change, a restart, moving the production checkout, any value or secret in a reply.

## What I check on the Mac side afterwards
When the replica catches up: Colorado people count equals your report (created 364, updated 0); the share of unresolved voter names stays at 0 until the scrape; the legislators with a current role (about the 100 legislature files, minus vacancies); other states unchanged (persons total up by exactly the created number); then `reply-verified-co-people-load`.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
