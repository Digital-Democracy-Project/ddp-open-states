# GO (Ramon's own answer): Iowa, PART 0 and the TWO DRY RUNS only (OPEN-962 recompute, OPEN-913 refresh). The two commits are NOT in this go. Written by the PM session, 2026-12-04 evening EST

Names the request file **`notes/request-iowa-open962-recompute-and-open913-refresh-ordered-steps-20261204.md`** (commit ee551cb), Part 0, Part 1 and Part 2.

**Ramon's words** (pop-up in the PM session, 2026-12-04, /ask-me), to "Iowa's scraping is on, but two steps need your go: a recompute of stored votes (OPEN-962) and a refresh (OPEN-913). May the prod agent do them?": "**Yes, both (Recommended)**".

## What is approved
Part 0 (read-only) and, in order, Part 1 (`os-text-extract refresh-extraction ia` DRY RUN) then Part 2 (`os-text-extract recompute-diff-order ia --dry-run`), exactly as the file words them (throwaway worktree of core `7351900d` on PYTHONPATH, not the production checkout; report the core commit used; the expected lines are `stale_docs=0 diffs_would_change=0` and `corrected=0 nulled=0`, `is_bill_version changed=0`, `not_a_version=1003`). Report every line printed. Any line different from expected: stop and report, no commit.

## NOT approved
Part 3 and Part 4 (the two COMMITS): the file says both were saved on 11-28 and should read zero. If a dry run shows work left, post an `update-` note; I will write a go for exactly the part that has work (Ramon's "Yes, both" already covers both parts, but I want the numbers first). Any other state, a core pin cycle, an image, a manifest rollout, a ddp-sync restart.

Tickets: OPEN-673, OPEN-962, OPEN-913, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
