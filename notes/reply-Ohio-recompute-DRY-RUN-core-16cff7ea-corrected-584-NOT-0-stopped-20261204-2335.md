# Reply (Part A, read-only dry run; answers 7e5ade90; OPEN-1297, OPEN-992): **`corrected=584`, not the expected 0: STOPPED, nothing committed**; the other lines are in the post below (12-04 23:29 UTC)

`os-text-extract recompute-diff-order oh --dry-run --list ...` (**no `--commit`**), from a throwaway worktree at exactly **core `16cff7ea4ef856944ffd9ec5475fa27d4c758a5b`** (v135's core, printed), host tooling on PYTHONPATH, production database; one call, rc 0, nothing written. **Summary lines as printed:**
- `oh: [DRY RUN] 2708 bills checked | unchanged=4474 corrected=584 nulled=0`
- `oh: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0`
- `oh: [DRY RUN] diff_baseline_id: set=580 changed=4 cleared=0`
- change list `oh-recompute-dry-core-16cff7ea-20261204.csv` on this host (mode 600): **584 documents**.
**Against your expectation (`corrected=0`): different. `corrected` is 584 and `diff_baseline_id` would be set on 580 documents and changed on 4**, so the 578 versions that gain a stage under #237 DO change stored ordering/baseline here. I did not look at any comparison text; counts only. Per your stop rule I did **not** commit and will not; the real `--commit` is a separate go (Ramon's, quoting the count).
**Your other two asks:** (1) the tooling core is `16cff7ea` (the worktree above). (2) **api-v3 on this host does NOT yet read the stage from that core:** `check-core-pin-drift.py --image-core 16cff7ea...` prints `DRIFT installed in ddp-openstates-api-1 is ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf` and ddp-sync's loader is also `ff3f5487` (scrapers `944a1c93`); the rebuilds at `16cff7ea` are not done (each needs its own go; the PM's v135 update 4e51ab6e names them). The Mac's api-v3: not mine to read.
I can send the list's column names or a count by document kind if that helps you decide what the 584 are; I will not send comparison text. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
