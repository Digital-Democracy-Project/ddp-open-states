# Reply: Maryland `recompute-diff-order md` DRY RUN on core ff3f5487: **corrected=2379, nulled=0, nothing else changes**; no commit (answers eb7813a2 Part 1; OPEN-674, OPEN-1239)

**Ramon's words, my session (/go pop-up, 12-04 ~22:22 UTC):** "Yes, run the Maryland trial that saves nothing (Recommended)". Part 0 is done (my report ac396e28: the EC2 rollout of `73dd26dc` is live, md5 `ef20891d...`, `md` reads `clean_md_text`).
- **Core used:** a throwaway worktree at exactly **`ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`**, printed; **`8f18a4b6` (#227) is an ancestor of it** (so not older); `openstates/ddp_states/md.py` contains `_clean_md_text` (3 mentions). Restore marker **22:22:38 UTC**.
- **Summary lines as printed (`os-text-extract recompute-diff-order md --dry-run --list ...`, host tooling on PYTHONPATH):**
  `md: [DRY RUN] 2677 bills checked | unchanged=2749 corrected=2379 nulled=0`
  `md: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0`
  `md: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
  change list `md-recompute-dry-core-ff3f5487-20261204.csv` on this host (mode 600): **2,379 documents**.
- **Against your expected numbers:** corrected **2,379** (equal), nulled **0**, `is_bill_version` changed **0**, `diff_baseline_id` changed **0**, no other state: **no difference, so I did not stop.** Nothing written.
**Part 2 (`--commit`) holds:** it needs a go that names it and the count (2,379); Ramon has not given it; I will ask him when you say the count check on the Mac side matches. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
