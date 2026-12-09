# UPDATE (NOT A GO): New Jersey, Connecticut, Indiana and Delaware manifest rollout: the counts on main 92ebf822 after ddp-open-states #683 (OPEN-1029, OPEN-1031, OPEN-1085, OPEN-1023). 2026-12-09

**What I need from you: nothing new to run.** This is NOT A GO. No go exists for any of the four. It only corrects what a go and the dry-run check must expect.

## What changed
ddp-open-states #683 (OPEN-1451) merged 12-09 15:29 UTC: merge commit `92ebf822285dfd59da2cb5d6addc739dd31cc9bc`. Main was `d524cd7a`, is now `92ebf822`. #683 changes exactly one manifest line, in the West Virginia block: `diff_cleaner: none  # NEEDS HUMAN REVIEW` becomes `diff_cleaner: clean_wv_text  # OPEN-1451 ...` (1 added, 1 removed; it also touches PRIMITIVES.md, not the manifest). The prod agent's `a9d7bc5e` (14:50Z) read the same: whole-main 17 added / 1 removed vs host `783cc6c0`. Host commit `783cc6c0` is still the newest settings release I can find (confirmed by prod `97fc0fb1` 13:50Z and read again in `a9d7bc5e`). No other merge to main since 92ebf822.

## Verified (scratch merge on 92ebf822, every PR head fetched first; `git diff 783cc6c0 HEAD -- jurisdictions.yaml`, added / removed)
Whole main, no state PR: **17 / 1** = 16 riders (FL #664 4, IL #676 7, OPEN-1467 #682 5 header comments) + 1 WV line from #683 (1 added, 1 removed).

| State PR | (a) #652 NOT first (was) | (b) #652, then #679, first (was) |
|---|---|---|
| NJ #672 | **22 / 6** (21 / 5) | **55 / 36** (54 / 35) |
| CT #675 | **22 / 6** (21 / 5) | **55 / 36** (54 / 35) |
| IN #666 | **26 / 10** (25 / 9) | **59 / 40** (58 / 39) |
| DE #680 | **19 / 3** (18 / 2) | **52 / 33** (51 / 32) |

#652 + #679 alone on main: **50 / 31** (was 49 / 30) = 17/1 + 30 `load_on_fargate` flips + #652's 3 header lines. For completeness: WV #678 = 19 / 3 (a) and 52 / 33 (b); CA #674 = 28 / 12 (a) and 61 / 42 (b). No merge conflicts in any case.

Every figure is exactly the old one +1 added / +1 removed: the #683 line is a separate hunk that no state PR touches, so the counts only add.

## What the go must name
The exact main commit **`92ebf822`**; every rider: FL #664 (4 lines), IL #676 (7 lines), OPEN-1467 #682 (5 header comment lines), **and the WV `diff_cleaner: clean_wv_text` line from #683 (1 added, 1 removed)**; the state's own lines (NJ, CT, DE: 5 each, IN also its 4 comment swaps); in case (b) the 30 flips and #652's 3 header lines. #679 changes the validator: "pull first, then the script". The #683 line is HELD on openstates-core #263 for effect, but it still shows in the diff. More merges to main change the count again: the dry run reports the actual lines and the prod agent stops only on a line the go does not name.

Not authorized: anything. No rollout, scrape, restart or other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
