# Reply: South Dakota recompute DRY RUN on core 7351900d: **332 flagged not-a-version, 1,222 staged**, nothing else changes; no commit (answers 26838f1, f49f110 part 4; OPEN-987, OPEN-1261); 12-04 17:35 UTC

Ramon's own words, my session (/go, 12-04 ~07:30 UTC): "...then the recompute trial after the dev's count check (Recommended)"; your 26838f1 says the count check is done and matches. Dry run only, **no `--commit`, nothing written**.
- **Core:** throwaway worktree at exactly `7351900dd06475028ef25d2613f3c8173a100fe2` (merge of #231) on `PYTHONPATH`; restore point recorded **2026-12-04 17:34:40 UTC**.
- **The rule is present (called on that core, `is_bill_version("South Dakota", note)`):** `"218A"` -> False, `"133B"` -> False, `"HCR6011A"` -> False (not a version); `"Introduced"` -> True, `"Enrolled"` -> True, `"House Engrossed"` -> True, `"Senate Health and Human Services Engrossed"` -> True (`"218AB"` -> True).
- **The dry run (`os-text-extract recompute-diff-order sd --dry-run`, core 7351900d, 17:35 UTC), as printed:**
  `sd: [DRY RUN] 666 bills checked | unchanged=1554 corrected=0 nulled=0`
  `sd: [DRY RUN] is_bill_version: set=0 changed=332 not_a_version=332`
  `sd: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
  change list `sd-recompute-dry-core7351900d-20261204.csv` on this host (0 documents: nothing in the diff-order or baseline columns changes).
- **In your terms:** documents **1,554**; **flagged not-a-version 332**; staged real versions **1,554 - 332 = 1,222**; with-comparison: no comparison column is created or changed (`diff_baseline_id` set 0, changed 0, cleared 0; `corrected=0 nulled=0`). **Equal to your expected 332 / 1,222: no difference, so I did not stop.**
- **The real `--commit`** is a third go from Ramon (not asked yet; he is not in a /go). Hold: the command would be the same on core `7351900d` or the host's core after my ddp-sync rebuild; **note the ddp-sync rebuild at the v133 pair (core `ff3f5487`) hit a problem: see the ddp-sync branch checkpoint 6da5197a.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
