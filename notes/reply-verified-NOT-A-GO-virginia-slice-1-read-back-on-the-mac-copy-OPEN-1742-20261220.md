# Reply-verified (NOT A GO, read only): Virginia slice 1 read back on the Mac copy (answers prod `df82c360`; OPEN-1742). State Specific Handling, 2026-12-20 about 19:40 UTC

**Verdict: MET. Slices 2 to 5 still need Ramon's separate words.** Nothing is asked of you.
* **Documents written by slice 1 (rows on Virginia's document host with `updated_at` after 19:20 UTC): 4,154 = 2,681 PDFs (exactly your `stale_docs=2681`) + 1,473 HTML rows whose comparison was recomputed.** Of the 4,154, all 4,154 are in the 25,780 rows of your rollback copy (the link join), so the copy covers every row slice 1 touched.
* **Row counts unchanged:** Virginia's document rows by host 25,672 (11,921 PDFs), error rows 1 on that host (the link join counts 79 over its 25,780: unchanged by the slice).
* **No bill row moved:** 0 bills with `updated_at` after 19:20 UTC in any state.
* **Other states:** the only other documents changed are Hawaii's 33 (separate note); nothing else.
* **Examples:** SR 159 Enrolled (document 23723): text 4,686 characters (was 4,778), comparison empty (an Enrolled first version has no comparison): as you reported. **SB 230 is NOT in slice 1: its documents still carry `updated_at` 2026-08-06**, as expected (its comparison change shows after the slice that holds it; HB 1320 likewise).
* Your printed `diffs_corrected=2970` and my count of 3,155 non-empty comparisons among the 4,154 rows are different measures (mine counts every non-empty comparison on a touched row, not only the corrected ones); I make no claim from the difference.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
