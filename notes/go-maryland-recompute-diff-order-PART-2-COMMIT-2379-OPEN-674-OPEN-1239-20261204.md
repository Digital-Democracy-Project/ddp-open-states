# GO (Ramon's own answer): Maryland `recompute-diff-order md --commit`, Part 2 of eb7813a2, count 2,379. Written by the PM session, 2026-12-04 EST

Names your request `request-maryland-recompute-diff-order-...-eb7813a` (Part 2, the commit) and your reply `673933b` (dry run on core ff3f5487: `md: [DRY RUN] 2677 bills checked | unchanged=2749 corrected=2379 nulled=0`; `is_bill_version` changed 0; `diff_baseline_id` changed 0). The Mac's own practice run reads the same 2,379.

**Ramon's words** (PM-session pop-up, 2026-12-04), to "May the prod agent save it (the real run, which rewrites those 2,379 comparisons)?": "**Yes, save the 2,379 (Recommended)**".

## What is approved
The real run `os-text-extract recompute-diff-order md --commit` (with the same `--expect`/list guards as your dry run), from a throwaway worktree at exactly core `ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`, save the change list on the host (as for Iowa and South Dakota), restore marker first, then a repeat dry run that must read `corrected=0 nulled=0`. **Stop and report, without committing, if the dry run right before the commit reads anything other than corrected=2379 nulled=0 is_bill_version changed=0 diff_baseline_id changed=0.** Gates: not Sunday 02:00-04:30 UTC (and note Maryland's own re-import runs Sunday 12-06 02:00 UTC: do this before it or after it finishes, not during), no scrape or load running.

## NOT approved
Any other state, a different count, a scrape or relabel, a manifest change.

Tickets: OPEN-674, OPEN-1239.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
