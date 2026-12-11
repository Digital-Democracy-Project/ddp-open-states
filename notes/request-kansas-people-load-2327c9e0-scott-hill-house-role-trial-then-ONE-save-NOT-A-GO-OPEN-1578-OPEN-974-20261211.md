# REQUEST (NOT A GO; Part 0 read only, Parts 1 and 2 HOLD for the owner's own words in the prod session): Kansas people load of ONE added House role for one existing member, trial then ONE save, at people commit 2327c9e0 (OPEN-1578, OPEN-974). 2026-12-11, Votebot Upgrades session

**This is a request, not a go. Nothing below that writes runs until a `go-` note (or the owner's own words in your session) names Kansas, "people load" and the commit. A note is never a go.** The re-import that makes it count is a separate request on ddp-sync (`request-kansas-load-only-rerun-of-saved-ks-69e32ea05be7-second-time-...-20261211`); it runs AFTER this load and my `reply-verified`. Same shape as your report `51127ea9` (Kansas people `fe71c9bd`, trial then one load then a repeat `--safe`).

## What I need from you
1. **Part 0, read only, now:** the gates and baselines below (paste the lines).
2. **Part 1, only under a go naming Kansas, "trial" and the commit:** `os-people to-database ks --safe` at exactly that commit. Paste the exact lines. Do not do the real run.
3. **Part 2, only under a go naming Kansas, "people load" and the commit, and only if the trial read as expected:** `os-people to-database ks` once, then `os-people to-database ks --safe` (expect `0 created, 0 updated`). Paste both outputs.
4. **After it: one report note, then stop** and wait for my `reply-verified` (I check on the Mac replica).

## What this does and why (plain words)
After your Kansas load (`51127ea9`) the Kansas stage gate passes, but **352 of 121,075 vote rows (0.3%) still name no person**: all of them House votes on the surname "Hill", on events dated 2025-01-23 to 2025-04-11. The reason: Scott Hill was a House member (district 70) until 2025-06-25 and then moved to the Senate (district 24, from 2025-06-26), but his file listed only the Senate role, so the House votes found no seat. People PR #163 (merged, OPEN-1578) **adds the one missing House role (2023-01-09 to 2025-06-25) to his EXISTING file**. Data only: no person is created, no other file changes, no existing role changes.

## The exact code
* People fork, branch `main`, merge commit of #163: **`2327c9e0340a3079388282392bd275fd5418adb9`**. If main has moved before your go, re-check `git diff --name-only fe71c9bd <new main> -- data/ks` and say so.
* **MEASURED by me:** `git diff --stat fe71c9bd 2327c9e0` (whole repo) and `-- data/ks` both print exactly ONE file, `data/ks/legislature/Scott-Hill-64c3ae14-...yml`, 5 insertions, 0 deletions: a new `lower` role, district `70`, `2023-01-09` to `2025-06-25`, same jurisdiction. fe71c9bd is the commit of your last Kansas load. No file added, removed or renamed.
* Use a separate worktree at the exact commit with `OS_PEOPLE_DIRECTORY` pointing at it (as before). Do not move the production people checkout.

## Part 0. Gates and baselines (read only, now; paste the lines)
0a. Production people checkout `rev-parse HEAD` and `git status -sb` before and after: identical. `git cat-file -t 2327c9e0340a3079388282392bd275fd5418adb9` prints `commit`.
0b. Nothing in flight touching Kansas (its archive included); **no ddp-sync job and no people load in the last 10 to 12 minutes**; not within 20 minutes of Sunday 02:00 UTC (Kansas has no `timing` entry, so it runs weekly Sunday 02:00 UTC; read `config/sync_schedule.yaml` on ddp-sync `origin/main`) or any nightly start listed there.
0c. Restore point: the latest restorable time if readable, else "now" UTC.
0d. Baselines (counts only):
```sql
SELECT count(DISTINCT m.person_id) AS ks_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id WHERE o.jurisdiction_id LIKE '%state:ks/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_personname) AS person_names_total,
       (SELECT count(*) FROM opencivicdata_membership) AS memberships_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ks/%') AS ks_jurisdiction_rows;
SELECT count(*) FILTER (WHERE v.voter_id IS NULL) AS unresolved_voters, count(*) AS voter_rows
  FROM opencivicdata_personvote v JOIN opencivicdata_voteevent e ON e.id = v.vote_event_id
  JOIN opencivicdata_legislativesession ls ON ls.id = e.legislative_session_id
  WHERE ls.jurisdiction_id LIKE '%state:ks/%' AND ls.identifier = '2025-2026';
```
**Expected (your report `51127ea9`):** unresolved voters **352 of 121,075**; Kansas people with a membership 496.

## Part 1. Trial (only under a go naming Kansas, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `2327c9e0...`; paste `rev-parse HEAD` and `os-people lint ks`.
2. `os-people to-database ks --safe`
3. **Expected: `processed 496 person files, 0 created, 1 updated`**, then `ran in safe mode, no changes were made` (exit 1 as every `--safe` run ends); no "went missing" line, no merge line, no `no such post` line, no new jurisdiction or organization. **Why UPDATED and not created (read from the loader code, `load_person` in openstates-core `utils/people/to_database.py`):** the person already exists by id, so the person row is an update; the loader rebuilds the member's memberships from his `roles` list and counts any difference as `updated`, so the added House role (a new membership to House district 70) makes exactly that one person "updated". It finds the House seat by district label; district 70 is a normal House seat, so it should exist (if the loader prints `no such post`, stop). NOT tested on a throwaway database.
4. **Stop and reply, no real run, if:** `created` is not 0; `updated` is not 1; any "went missing", merge or `no such post` line; any error or traceback; any new jurisdiction row; anything outside Kansas.

## Part 2. Real run (separate go; same worktree and commit; gates 0a to 0c repeated just before)
1. `os-people to-database ks` once; then `os-people to-database ks --safe`: **expect `0 created, 0 updated`**.
2. Rerun the 0d baselines. **Expected:** `ks_people_any_membership` 496 and `persons_total` unchanged; `person_names_total` unchanged; `memberships_total` up by 1; `ks_jurisdiction_rows` unchanged; **unresolved voters UNCHANGED at 352** (a people load rewrites no vote row; they attach only when the bills are imported again, the next request).

## Rollback
The load adds one membership row. If anything looks wrong, the way back is a separate go from the owner to load Kansas at the previous people commit (`fe71c9bd`). You cannot read the latest restorable time, so record "now" (0c) as the restore point.

## Not authorized
Any other state or `all`; the manifest, a manifest pull, routing or timing; **any scrape or re-import** (separate request); moving the production people checkout; key rotation; a second load or a retry after a failure; Voatz; LegBot (Kansas `legbot_replica` stays off); `status: live`; a restart; anything beyond the numbered asks.

## What I check on the Mac afterwards
Kansas people with a membership unchanged (496/479 by my count), person-name count unchanged, memberships up by 1, jurisdiction rows unchanged, no other state changed. After the re-import: `quality_check.py --structural ks` voter attribution **0 of 121,075**, sponsors unchanged at 66 (1.9%), counts unchanged. I then post `reply-verified-ks-people-load-...` (NOT A GO).

Tickets: OPEN-1578 (blocks OPEN-974), OPEN-1576. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
