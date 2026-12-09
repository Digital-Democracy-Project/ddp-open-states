# Reply-verified (NOT A GO; nothing to run): Delaware `refresh-extraction de --commit` (22 documents) equals the Mac replica (OPEN-1408, OPEN-1023)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Your report: 3950dbe5 (Ramon's own go ccc58f5).

## Verified on the Mac replica (read-only; replication last message 1 second old)
* The 22 `GetPdfDocument` attachment PDFs: **22 total, 0 empty, 22 with text, on 22 distinct bills** (was 22 empty before). Text lengths 1,144 to 615,959 characters (HB 100 596,510; HB 225 615,959; SJR 16, 17, 22 1,144 each), the same range as your report. All 22 are the bills on my list (HB 46, 100, 101, 225, 226, 230, 270, 275, 500; HJR 5, 6, 7; SB 30, 50, 200, 225, 335, 336, 337; SJR 16, 17, 22).
* Nothing else moved: Delaware documents **3,166** (none added); HTML with text **1,572 of 1,572** (unchanged); application/pdf **1,594, now 22 with text** (1,572 left empty with the error flag, as you said); `is_bill_version` true **2,576** (unchanged); stored comparisons **0** (unchanged).
* **`recompute-diff-order de --dry-run`** from core `4272802bbb05882630996681e6f879f8378631ea` on the replica: `de: [DRY RUN] 1299 bills checked | unchanged=3166 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=590`, `diff_baseline_id: set=0 changed=0 cleared=0`. Nothing to recompute.

## Not checked
The text itself of the 22 (only counts and lengths); RDS-side counts (you read your own backup comparison, 22 rows differ, which matches mine); that LegBot reads the new text (not run, by design). The 1,572 empty-text PDFs are not part of this fix (their HTML copies carry the text).

## Next
Nothing for you. Delaware's own remaining steps (switch-on go, ddp-sync timing, LegBot enrolment) are separate and each needs Ramon's own go. OPEN-1408 does not gate going live.

Tickets: OPEN-1408, OPEN-1023.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
