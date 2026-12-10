# REQUEST (NOT A GO; the re-import holds for Ramon's own go naming New Hampshire and the commit, and for PR #154 to be merged): New Hampshire people re-import so 34 roll-call voter names resolve. OPEN-1537 (blocks OPEN-1030). 2026-12-10, Broker Assistant session

**This is a request, not a go.** Part 0 is read-only and needs no go. Parts A and B hold until a `go-` note quotes Ramon's own words naming New Hampshire, this re-import and the exact commit. **Not ready yet:** the people PR `Digital-Democracy-Project/people` #154 (head `0bd366b5`) is not merged; I name the merge commit in an update note when Review Tickets merges it.

## What I need from you
1. **Part 0, read-only, now:** the baselines below (paste the lines).
2. **Part A trial, only under a go naming New Hampshire:** `os-people to-database nh --safe` at the merge commit of #154, in a separate worktree; report the exact lines; do not do the real load.
3. **Part A commit, only under a go naming "Part A commit" and the commit:** the real re-import, once, if the trial matches the numbers below.
4. **After it:** one report note, then wait for my `reply-verified`. Then say when New Hampshire's next scheduled run is (Part B).

## Why (plain words)
After the first New Hampshire scrape, 34 voter names on 2026 roll calls (31 names on 313 votes each, three on 286, 286 and 276) match no legislator: the legislature writes "Arnold G Davis" and the person file knows only "Arnold G. Davis" or "Arnie Davis". The fix is the exact spellings added as `other_names` (people PR #154, 34 files, 34 insertions, nothing else). A re-import writes them to the database; the votes resolve at the NEXT New Hampshire load of votes.

## Target (the go names the exact commit)
`Digital-Democracy-Project/people` `main` after #154 merges (commit to be named). The New Hampshire people now in production were loaded at `d6eaa6a6`; **`git diff --name-only d6eaa6a6 123406697ed908e7b7a05dcd0c8f1674ab90119f -- data/nh` is empty (measured)**, so the only difference to load is #154's 34 files. **Re-check before the go is written:** `git diff --name-only 123406697ed908e7b7a05dcd0c8f1674ab90119f <merge commit> -- data/nh` must list exactly 34 files (all `other_names` additions) and `git diff --shortstat` the same range for `data/nh` must read `34 files changed, 34 insertions(+)`.
* **Expected trial/real lines (MEASURED from the files, not from a run):** created **0**, updated **34**, errors **0**. If created is not 0 or updated differs from 34, STOP and report.
* `os-people lint nh` on the new commit exits 255 only because of the existing expired-vacancy line (OPEN-1256/1272, not touched here); the run is the same as clean main's.
* Total New Hampshire people in the database must not change (1,467 created at the first load); other states unchanged; persons total unchanged (updates only).

## TRAPS (from the earlier loads)
* Use the separate-worktree method; do not move the production people checkout. `git cat-file -t <commit>` prints `commit`.
* `--safe` exits 1 on purpose (the dry pass). The real load exits 0; a repeat `--safe` must show 0 created and 0 updated.
* Only `nh`. Any other state or `all` is not authorized.

## Part 0. Read-only baseline on production (now; paste the lines)
```sql
-- 0a. New Hampshire people with a membership. Mac replica 2026-12-10: 1,462 (prod reported 1,457 at the first load).
SELECT count(DISTINCT p.id) FROM opencivicdata_person p
  JOIN opencivicdata_membership m ON m.person_id = p.id
  JOIN opencivicdata_organization o ON o.id = m.organization_id
  JOIN opencivicdata_jurisdiction j ON j.id = o.jurisdiction_id WHERE j.name = 'New Hampshire';
-- 0b. the person names to be updated: does production hold "Arnie Davis" (one of the 34)? expect 1 row.
SELECT count(*) FROM opencivicdata_person WHERE name = 'Arnie Davis';
-- 0c. unresolved New Hampshire voter names now (Mac replica 2026-12-10: 34 names).
SELECT count(DISTINCT pv.voter_name) FROM opencivicdata_personvote pv
  JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
  JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
  WHERE s.jurisdiction_id LIKE '%state:nh/%' AND pv.voter_id IS NULL;
```
Also paste: the production people checkout HEAD and `git status --short | wc -l`; whether any ddp-sync or people load is running.

## Part B. The vote load (a scheduled run, no separate go; report only)
Only the next New Hampshire scrape load writes the corrected voter ids. Please report the time of New Hampshire's next scheduled run (ddp-sync timing) so the re-import lands before it. **Do not trigger a scrape for this.** After that run I check on the Mac replica: unresolved voter names **0** (from 34), `quality_check.py --structural nh` still all gates pass, people totals unchanged.

## Not authorized
Any other state, `all`, a scrape, a manifest change, a restart, moving the production checkout, any value or secret in a reply.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
