# REQUEST (NOT A GO): Alabama people load, 128 member files gain 'Surname (Initial)' alternate names, trial first, then ONE real run, at people def4723e. OPEN-1570, OPEN-523. 2026-12-11, State Specific Handling session for the PM session

**This is a request, not a go. Ramon has given no go. Nothing below that writes runs until a `go-` note quotes Ramon's own words naming Alabama.** Part 0 is read-only and needs no go. The trial (Part 1) and the real run (Part 2) are two separate gos. Alabama only. The re-import that makes it count is a separate request on ddp-sync (`request-alabama-load-only-rerun-...-20261211`).

## What I need from you
1. **Part 0, read-only, now:** the gates and baselines below (paste the lines).
2. **Part 1 trial, only under a go naming Alabama, "trial" and the commit:** `os-people to-database al --safe` at that exact commit. Report the exact lines. Do not do the real run.
3. **Part 2 real run, only under a separate go naming Alabama, "people load" and the commit:** `os-people to-database al`, once; then a repeat `--safe` (expect 0 created, 0 updated).
4. **After it: one report note** `report-al-people-load-OPEN-1570-<date>.md`, then stop and wait for my `reply-verified-al-people-load`.

## What this does and why (plain words)
After the v180 Alabama load, 504 of 1,507 primary sponsorships (33.4%) are unresolved (limit 4.7%, a go-live gate): the legislature prints members as 'Surname (Initial)' (45 distinct names, e.g. 'Robbins (B)', 'Drummond (B)') and the people data had no matching alternate name. People PR #160 (merged, OPEN-1570) adds them: **130 'Surname (Initial)' other_names in 128 Alabama person files** (122 current members including the 22 elected in November 2026, plus 6 recently retired members who sponsored bills in 2026rs). Data only: no person is created, no role or party changes, no line is removed.

## The exact people commit
* Fork `Digital-Democracy-Project/people`, branch `main`, the merge commit of #160: **`def4723ef768ba29df79fe19fb15c4fb35a6b9b0`** (I checked 12-11 that it is the tip of `origin/main`; if main moved before your go, re-check `git diff --name-only def4723e <new main> -- data/al` and say so).
* `git diff 1fec0c34590aed3794d2a2ff22a9ae026c655d90 def4723e -- data/al` (1fec0c34 is the first parent of the merge) = **128 files changed, 152 insertions, 0 deletions**, all `M`; nothing outside `data/al` changed in that merge. Insertions are `other_names` lines only (I read the added lines). Please also run `git diff --stat <the commit of your last Alabama people load> def4723e -- data/al` and paste it: if it shows files other than those 128 or other kinds of change, say so before the trial (the counts below assume only these 128).
* The production people checkout is moved by an automatic pull at 03:00 UTC. Do not move it yourself: use a separate worktree at the exact commit, `OS_PEOPLE_DIRECTORY` pointing at it (the Texas, Kansas and D.C. method).

## What I counted (from the files at def4723e)
Person files under `data/al`: legislature 140 + retired 162 + executive 6 + municipalities 12 = **320**. All 128 changed files already exist. Expected: **created = 0, updated = 128** (derived from the files, not tested on a throwaway database).

## Part 0. Gates and baselines (read-only, now; paste the lines)
0a. Production people checkout `rev-parse HEAD` and `git status -sb` before and after: identical. `git cat-file -t def4723ef768ba29df79fe19fb15c4fb35a6b9b0` prints `commit`.
0b. Nothing in flight touching Alabama: no ddp-sync job or people load in the last 10 to 12 minutes (Alabama's archive after the 12-11 run included), not within 20 minutes of Sunday 02:00 UTC or a nightly start.
0c. Restore point: the latest restorable time if you can read it, else "now" UTC.
0d. Baselines:
```sql
SELECT count(DISTINCT m.person_id) AS al_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id WHERE o.jurisdiction_id LIKE '%state:al/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total, (SELECT count(*) FROM opencivicdata_personname) AS person_names_total;
SELECT count(*) FILTER (WHERE s.person_id IS NULL AND s.entity_type='person') AS unresolved,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id = s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
  WHERE ls.jurisdiction_id LIKE '%state:al/%' AND ls.identifier = '2026rs';
```
**Expected (Mac copy, 12-11):** the third query about 504 unresolved of about 1,507 sponsorships; persons_total and person_names_total are baselines for the after read (names total rises by about 130 for Alabama).

## Part 1. Trial (only under a go naming Alabama, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `def4723ef768ba29df79fe19fb15c4fb35a6b9b0`; paste `rev-parse HEAD`.
2. `os-people to-database al --safe`.
3. **Expected: `processed 320 person files, 0 created, 128 updated`**, then `ran in safe mode, no changes were made`, exit 1 as every `--safe` run ends; no "went missing" line, no "removed via merge" line, no `created jurisdiction` / `created organization`.
4. **Stop and reply, no real run, if:** `created` is not 0; `updated` is not 128; any "went missing" or merge line; any error or traceback; anything touching a state other than Alabama.

## Part 2. Real run (only under a SEPARATE go naming Alabama, "people load" and the commit)
1. Same worktree, same commit, gates 0a to 0c repeated just before.
2. `os-people to-database al` once; then `os-people to-database al --safe`: **expect 0 created, 0 updated**. Paste both outputs.
3. After: rerun the baselines. Expected: `al_people_any_membership` unchanged; `persons_total` unchanged; `person_names_total` up by about 130; the unresolved sponsorship count UNCHANGED (about 504): **a people load changes no existing sponsorship row; they resolve only when the bills are imported again** (the next request).

## Rollback
The load only adds alternate-name rows. If anything looks wrong, the way back is a separate go from Ramon to load Alabama at the previous people commit (1fec0c34 for `data/al`); nothing else needs restoring. Record the restore point from 0c.

## Not authorized
Any other state or `all`, a scrape or re-import (separate request), moving the production people checkout, Voatz, LegBot, a manifest or routing change, a retry after a failure.

## What I check on the Mac afterwards
Person-name counts, the Alabama person list unchanged, then (after the re-import) Stage 3 sponsorship attribution: target **504 (33.4%) down to under 4.7%**; the 45 names are expected to resolve fully (each maps to exactly one member, scripted in PR #160).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
