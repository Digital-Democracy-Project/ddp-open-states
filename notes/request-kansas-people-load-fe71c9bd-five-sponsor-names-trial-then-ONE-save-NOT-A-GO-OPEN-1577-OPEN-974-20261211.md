# REQUEST (NOT A GO; Part 0 read only, Parts 1 and 2 HOLD for Ramon's own words in the prod session): Kansas people load of five more sponsor-name spellings, trial then ONE save, at people commit fe71c9bd (OPEN-1577, OPEN-974). 2026-12-11, Onboard New States session

**This is a request, not a go. Nothing below that writes runs until a `go-` note (or Ramon's own words in your session) names Kansas, "people load" and the commit. A note is never a go.** The re-import that makes the load count is a separate request on ddp-sync (`request-kansas-load-only-rerun-of-saved-ks-69e32ea05be7-...-20261211`); it must run AFTER this load.

## What I need from you
1. **Part 0, read only, now:** the gates and baselines below (paste the lines).
2. **Part 1, only under a go naming Kansas, "trial" and the commit:** `os-people to-database ks --safe` at exactly that commit. Paste the exact lines. Do not do the real run.
3. **Part 2, only under a go naming Kansas, "people load" and the commit, and only if the trial read as expected:** `os-people to-database ks` once, then `os-people to-database ks --safe` (expect `0 created, 0 updated`). Paste both outputs.
4. **After it: one report note, then stop** and wait for my `reply-verified` (I check on the Mac replica).

## What this does and why (plain words)
Kansas's first scrape (`ks-69e32ea05be7`, your report `4b7c826`; my Mac check `a4cb95c7`) loaded 1,483 bills, but **165 of 3,422 sponsorships (4.8%) have no person; the Stage 3 limit is 4.7%**. Twelve names are involved. People PR #162 (merged, OPEN-1577) adds **five alternate names to five EXISTING Kansas members**, matching how the legislature prints them (99 sponsor rows): Angelina Roeser, Bradley Barrett, TJ Rose, William Clifford, Joseph Claeys. Data only: no person is created, no role, party or seat changes, no line is removed. The other seven names (66 rows) already match their files; they fail for a different reason (the stored session's end date, OPEN-1576), which is the re-import request's concern, not this load's.

## The exact code
* People fork `Digital-Democracy-Project/people`, branch `main`, merge commit of #162: **`fe71c9bdfcf84009dc1a745a3db73ed3a5ec2c4e`** (merged 2026-12-11 07:19 UTC). If main has moved before your go, re-check `git diff --name-only fe71c9bd <new main> -- data/ks` and say so.
* **MEASURED by me:** `git diff --name-only 60d6121dab7a17f302824a307201a7510e95146e fe71c9bd -- data/ks` (60d6121d is the commit of the earlier Kansas load, your report `e36d70a1`) prints exactly five files, all under `data/ks/legislature/`, each **1 insertion, 0 deletions**, the inserted line a single `- name:` under `other_names`: Angel Roeser's file (adds `Angelina Roeser`), Brad Barrett's (`Bradley Barrett`), T.J. Rose's (`TJ Rose`), Bill Clifford's (`William Clifford`), Joe Claeys's (`Joseph Claeys`). No file added, removed or renamed. Please also paste `git diff --stat <the commit of your last Kansas load> fe71c9bd -- data/ks` from the host: if it shows anything else, say so before the trial.
* Use a separate worktree at the exact commit with `OS_PEOPLE_DIRECTORY` pointing at it (the Kansas, Texas, D.C. and Alabama method). Do not move the production people checkout (its automatic pull is at 03:00 UTC).

## Part 0. Gates and baselines (read only, now; paste the lines)
0a. Production people checkout `rev-parse HEAD` and `git status -sb` before and after: identical. `git cat-file -t fe71c9bdfcf84009dc1a745a3db73ed3a5ec2c4e` prints `commit`.
0b. Nothing in flight touching Kansas (its archive included); **no ddp-sync job and no people load in the last 10 to 12 minutes**; not within 20 minutes of Sunday 02:00 UTC or any nightly start in ddp-sync's `openstates_scrape.timing` (wa 02:30, usa 03:00, pa 04:00; Kansas itself has no entry, so it falls to the default, **weekly Sunday 02:00 UTC**).
0c. Restore point: the latest restorable time if readable, else "now" UTC.
0d. Baselines (counts only):
```sql
SELECT count(DISTINCT m.person_id) AS ks_people_any_membership FROM opencivicdata_membership m
  JOIN opencivicdata_organization o ON o.id = m.organization_id WHERE o.jurisdiction_id LIKE '%state:ks/%';
SELECT (SELECT count(*) FROM opencivicdata_person) AS persons_total,
       (SELECT count(*) FROM opencivicdata_personname) AS person_names_total,
       (SELECT count(*) FROM opencivicdata_jurisdiction WHERE id LIKE '%state:ks/%') AS ks_jurisdiction_rows;
SELECT count(*) FILTER (WHERE s.person_id IS NULL AND s.entity_type='person') AS unresolved,
       count(*) FILTER (WHERE s.entity_type='person') AS person_sponsorships
  FROM opencivicdata_billsponsorship s JOIN opencivicdata_bill b ON b.id = s.bill_id
  JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
  WHERE ls.jurisdiction_id LIKE '%state:ks/%' AND ls.identifier = '2025-2026';
```
**Expected (Mac copy, 12-11):** 496 Kansas people with a membership per your report (my Mac read says 479 distinct; the two count differently, tell me yours); the third query **165 unresolved of 3,422**.

## Part 1. Trial (only under a go naming Kansas, "trial" and the commit)
1. Fetch, prove the commit, make (or reuse) the worktree at `fe71c9bdfcf84009dc1a745a3db73ed3a5ec2c4e`; paste `rev-parse HEAD` and `os-people lint ks` (the host's pinned tool; I ran it on the same files at 60d6121d, exit 0).
2. `os-people to-database ks --safe`
3. **Expected (derived from the diff above, not tested on a throwaway database): `processed 496 person files, 0 created, 5 updated`**, then `ran in safe mode, no changes were made` (exit 1 as every `--safe` run ends); no "went missing" line, no merge line, no `created jurisdiction` / `created organization` (the 13 place rows were written by the earlier load, so the jurisdictions total should not move). The earlier trial read `496 created, 0 updated`; this one differs only by those five edited files.
4. **Stop and reply, no real run, if:** `created` is not 0; `updated` is not 5; any "went missing" or merge line; any error or traceback; any new jurisdiction row; anything outside Kansas.

## Part 2. Real run (separate go; same worktree and commit; gates 0a to 0c repeated just before)
1. `os-people to-database ks` once; then `os-people to-database ks --safe`: **expect `0 created, 0 updated`** (as after the earlier load).
2. Rerun the 0d baselines. **Expected:** `ks_people_any_membership` and `persons_total` unchanged; `person_names_total` up by 5; `ks_jurisdiction_rows` unchanged; **unresolved sponsorships UNCHANGED at 165** (a people load rewrites no existing sponsorship row; they resolve only when the bills are imported again, the next request).

## Rollback
The load only adds five alternate-name rows. If anything looks wrong, the way back is a separate go from Ramon to load Kansas at the previous people commit (`60d6121d`); nothing else needs restoring. You cannot read the latest restorable time, so record "now" (0c) as the restore point.

## Not authorized
Any other state or `all`; the manifest, a manifest pull, routing or timing; **any scrape or re-import** (separate request); moving the production people checkout; key rotation; a second load or a retry after a failure; Voatz; LegBot (Kansas `legbot_replica` stays off); `status: live`; a restart; anything beyond the numbered asks.

## What I check on the Mac afterwards
Kansas people with a membership unchanged, person-name count up by 5, jurisdiction rows unchanged, whole-table deltas equal to Kansas's alone, no other state changed. After the re-import: `quality_check.py --structural ks` sponsor attribution under 4.7% (expected 66 of 3,422 = 1.9%), vote-voter attribution unchanged (352, all the surname "Hill", OPEN-1578). I then post `reply-verified-ks-people-load-...` (NOT A GO).

Tickets: OPEN-1577 (blocks OPEN-974), OPEN-1576. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
