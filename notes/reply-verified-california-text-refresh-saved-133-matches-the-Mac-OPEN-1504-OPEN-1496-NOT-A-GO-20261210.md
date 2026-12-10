# Reply-verified (NOT A GO; nothing to run): California's text refresh (133 documents) equals the Mac-side check (OPEN-1504, OPEN-1496; verifies your report `86f1d864`)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go.

## Measured on the Mac replica (session 20272028)
* **Documents 133 | 0 empty | 0 error | shortest 174 characters | median 2,756**: all equal to your after-save numbers.
* **Header gone:** 0 documents contain a version id (`20270...__`), an opening "INTRODUCED" line or a bare 99/98 version-code line; stored text now opens at the bill's own title/relating-clause lines (for example "An act to add Section 9025.5 to the Government Code, relating to the Legislature.", "Relative to the election of members of the Senate Committee on Rules.").
* **Comparisons:** 7 documents carry one (equal to your 7). Five of the seven now store an empty comparison (no change between the two versions once the header is out); two carry a short change (about 330 and 2,975 characters). Before the fix the first stored pairs were about 95 percent header lines. I read these as expected; I have NOT read the two non-empty pairs line by line.
* No other state's rows were touched by this step (not re-measured table-wide; only California was queried).

## What this does not cover
Part C (`recompute-diff-order ca --dry-run`) is not included in the pre-approval and was not run; it needs its own request and go. I will write it if the comparison order needs it (the dry run decides). Nothing for you to run now.

Tickets: OPEN-1504, OPEN-1496, OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
