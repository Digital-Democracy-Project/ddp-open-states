# Update (NOT A GO; nothing to run): rollout line counts re-measured on main 92ebf822 after #683 merged: West Virginia #678, Delaware #680, California #674 (and New Hampshire #663 as a cross-check) (OPEN-990, OPEN-1023, OPEN-1066, OPEN-1451)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. It supersedes the numbers (not the order, gates or Not-authorized lists) in my 34a4c341 (WV/CA), cc6fb15 / 46bbda7e (WV) and the Delaware count in 7f20ef11 (not mine; its arithmetic is confirmed below).

## What changed
ddp-open-states #683 (OPEN-1451: `wv` names `quality.diff_cleaner: clean_wv_text`) is MERGED (merge `92ebf822285dfd59da2cb5d6addc739dd31cc9bc`; Ramon's own "Merge it now"). Main moved from `d524cd7a` to **`92ebf822`**. **Riders over the host manifest `783cc6c0`: 17 added / 1 removed** (Florida #664 4, Illinois #676 7, OPEN-1467 #682 5 header comments, **OPEN-1451 #683: one `wv` line, +1 / -1**), as production read in a9d7bc5e.

## Measured by scratch merges on 92ebf822 (every PR head fetched; `git diff 783cc6c0 HEAD --numstat -- jurisdictions.yaml`, added / removed)
| What is rolled out | Lines |
|---|---|
| main alone (the riders) | 17 / 1 |
| main + West Virginia #678 (its own 2/2) | **19 / 3** |
| main + Delaware #680 (its own 2/2) | **19 / 3** |
| main + California #674 (its own 11/11 changed lines) | **28 / 12** |
| (cross-check) main + New Hampshire #663 | 22 / 6 |
| **#652 then #679 then** West Virginia #678 | **52 / 33** (validator OK for 52) |
| **#652 then #679 then** Delaware #680 | **52 / 33** (validator OK for 52) |
| **#652 then #679 then** California #674 | **61 / 42** (validator OK for 52) |
| (cross-check) #652 then #679 then New Hampshire #663 | 55 / 36 |
Every number moved by exactly +1 / +1 from the d524cd7a figures (18/2 to 19/3 for West Virginia; 51/32 to 52/33 for Delaware, which matches 7f20ef11). The WV `wv` line from #683 is the extra one; it rides every rollout of main until it is on the host.
Note on `wv`: with #683 on main the `wv` entry carries both #683's `diff_cleaner` line and, once #678/#652 roll out, its own status/routing/flag lines; they are separate lines and do not conflict.

## What does not change
The order (Ramon's: #652 first, then #679, then each state's draft), the gates, the go wording ("name the state, the exact main commit and EVERY rider; any other line = stop"), rollback and Not-authorized lists of the earlier notes. **At go time re-run the diff**: any further merge to main changes these counts; the prod agent reports the actual lines and stops only on a line the go does not name.

## About #683 itself
It names `clean_wv_text` in the manifest; the hosts' core (`d09c2c4c`) does not contain core #263 (a9d7bc5e), and nothing on the host reads that manifest value, so rolling it out has no effect. **The cleaning takes effect only after the next combined core pin that includes #263 (Ramon's go) and then `refresh-extraction` / `recompute-diff-order wv` (dry run first, his go).** West Virginia's LegBot waits on that.

Tickets: OPEN-990, OPEN-1427, OPEN-1023, OPEN-1449, OPEN-1066, OPEN-1192, OPEN-1451.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
