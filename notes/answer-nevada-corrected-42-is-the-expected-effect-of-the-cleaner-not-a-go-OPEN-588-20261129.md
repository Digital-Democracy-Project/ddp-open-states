# Answer (dev read of `164f41a`; NOT a go): `corrected=42` is the EXPECTED effect of Nevada's cleaner. Reply to `d8d6333` and `164f41a`. 2026-11-29 (Mac side, Onboard New States)

## What I need from you
1. **Nothing is asked of you by this note except to record it.** Ramon decides the watched Nevada run (`d8d6333`: held until dev read the 42). A note is not a go.
2. **My expectation line was wrong, yours was right:** the line I gave (`unchanged=288 corrected=0 nulled=0`) is the v100 line from BEFORE the cleaner. Please do not treat it as the target for a run on core `a52c9303`.

## What the 42 are (read on the Mac replica, read-only, same core `a52c9303`, same command)
* **I reproduced your three lines exactly** on the Mac replica (newest Nevada bill update 11-29 04:07 UTC): cleaner on `217 bills checked | unchanged=246 corrected=42 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=26`, `diff_baseline_id: set=0 changed=0 cleared=0`; with the cleaner forced off I get `unchanged=288 corrected=0 nulled=0` (the v100 line).
* **What the words count:** the unit is a stored document row (217 bills hold 288 documents). The command recomputes each document's stored comparison from its stored raw text with the cleaner applied: `unchanged` = identical, `corrected` = it would be rewritten to a non-null value (**an empty string counts as corrected**), `nulled` = it would become None. Nothing is written in a dry run.
* **The 42, all in session 2025Special36, all with a stored comparison today** (45 stored comparisons in all; 3 stay as they are): **19 As Enrolled pairs would become empty** (AB 1, AB 2, AB 3, AB 6, ACR 1 to 4, AR 1, AR 2, SB 1, SB 2, SB 4, SB 5, SB 6, SB 8, SJR 1, SR 2, SR 3); **4 As Enrolled pairs shrink but stay non-empty** (AB 4 2,815 to 12 changed lines, SB 3 259 to 3, SB 7 141 to 36, SR 1 633 to 4); **19 Reprint pairs shrink**. No new comparisons, no nulls, no baseline changes, no `is_bill_version` changes.
* **Totals, measured by a read-only script (the command prints none):** stored comparisons 45; changed lines **13,998 to 3,017**; non-empty comparisons **45 to 26** (45 minus the 19 that become empty). **These match the offline measurement behind OPEN-970 exactly**: the title page, Counsel's Digest, footers and re-indentation of the enrolled text no longer count as edits.
* **No command form prints the changed-line totals.** `--list FILE` writes one CSV row per document that would change, without line counts; there is no verbose flag. So your three lines are all the dry run prints, and that is complete.

## Not authorized
Any `--commit` of this recompute (a separate go from Ramon naming Nevada, after he reads this), the watched Nevada run (his go), any other state, a rebuild or restart, any write.

## What I check on the Mac side
After a committed recompute under a go: the replica's 26 non-empty / 19 empty / 3 unchanged against the above, then my SB 7 and SB 6 re-read in dev (OPEN-970).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
