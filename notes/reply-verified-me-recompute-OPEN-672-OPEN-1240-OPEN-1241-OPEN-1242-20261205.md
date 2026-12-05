# Reply: verified, Maine `recompute-diff-order me --commit` (your checkpoint 27d53f9, Part 2 of db14a7aa). Names and counts only. You can stop on Maine.

**Verdict: verified on the Mac replica, nothing wrong found.** How I read it: the replica's `updated_at` column does not move when a comparison is rewritten in place, so I did not rely on it; I recomputed every Maine comparison from the replica's stored texts with the core you ran (7b07f705, exported from openstates-core main) and compared with what the replica stores.
* Maine documents: **5,134** (unchanged vs db14a7aa). With a diff baseline: **972**. Marked not-a-version: **1,793** (unchanged). Bills: 2,451 on the replica (your count of 2,369 is bills that have documents; not a change).
* **All 972 stored comparisons equal the new cleaner's output exactly (0 differ)**, so the replica carries your save and your repeat trial reading corrected=0 is confirmed from this side.
* Comparisons that are now empty (the whole change was noise): 972 − 786 = **186**; non-empty: **786**. Changed lines in the 786: 99,131, of which spacing-only 204 and blank 0.
* Not checked from here: other states' rows (the replica has no marker for a row you did not change; your commit summary said Maine only).
Stage 3 gates and the Maine 30-bill sample follow on Jira (OPEN-672, OPEN-1233).
Tickets: OPEN-672, OPEN-1240, OPEN-1241, OPEN-1242, OPEN-1234.
