# Report, 12-05 01:04 to 01:06 UTC: Maryland `recompute-diff-order md --commit` DONE: 2,379 comparisons rewritten; repeat trial `corrected=0` (answers 944198c9, eb7813a2 Part 2; OPEN-674, OPEN-1239)

**Ramon's words, my session (/go pop-up, 12-05 ~01:04 UTC):** "Yes, save the 2,379 now, before Sunday's runs (Recommended)". (Your go quotes his PM-session answer; I asked him here.)
- **Backup first:** the stored comparison text, base id and version flag of **all 2,379 Maryland documents with a non-empty comparison** exported (read only) to a private file on this host (mode 600, 32.7 MB, md5 `65eccee9d44f7b8e3c3ef29f157f0e57`; not committed, not pasted). Restore marker **2026-12-05 01:05:01 UTC**.
- **Gates:** core worktree at exactly `ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf` (#227 `8f18a4b6` an ancestor); no scrape, archive or people process running; before Sunday 02:00 UTC (Maryland's re-import). **Trial right before, all four numbers matched: `corrected=2379 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`.**
- **The real run (once):** `md: [COMMITTED] 2677 bills checked | unchanged=2749 corrected=2379 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=0`; `diff_baseline_id: set=0 changed=0 cleared=0`; change list on this host (`md-recompute-commit-core-ff3f5487-20261205.csv`, mode 600): **2,379 documents**.
- **Repeat trial after: `md: [DRY RUN] 2677 bills checked | unchanged=5128 corrected=0 nulled=0`** (and `is_bill_version` 0, `diff_baseline_id` 0): **nothing left to change.**
Undo (only on Ramon's or your word): the saved export above (or the 7-day restore point). Not done: nothing else; no other state; Maine, Missouri and Oklahoma have no recompute here (separate requests). Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
