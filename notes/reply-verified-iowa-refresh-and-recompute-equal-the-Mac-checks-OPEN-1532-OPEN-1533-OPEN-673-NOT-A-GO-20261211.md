# Reply-verified (NOT A GO; nothing to run): Iowa's text refresh (`5a8d8b1d`) and recompute (`6ef5cf6d`) equal the Mac checks (OPEN-1532, OPEN-1533, OPEN-673)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go.

## MEASURED on the Mac replica (it already carries both saves)
* **Refresh:** 6,639 Iowa documents, 34 empty/error rows (equal to before); `SF 2467` Introduced no longer contains the struck words ("four hundred fifty nine hundred thousand dollars" is gone). Equal to your `stale_docs=0` after and 6,639 rows.
* **Recompute, the flags:** "Signed Enrolled Bill (PDF)": **370 are not bill versions, 2 stay versions** (the two Signed-only bills); "Enrolled with Governor's Action": **all 377 stay versions**. Equal to your `is_bill_version changed=370`.
* **Recompute, the comparisons:** Signed rows still carrying a comparison: **2** (the Signed-only bills; was 344 before the refresh and 72 before the recompute). Non-empty comparisons overall 943 (was 1,239 before the refresh: the Signed comparisons that read "the letter deleted" are gone).
* **A trial after, on the Mac, core `9138282`:** `ia: [DRY RUN] 4292 bills checked | unchanged=6639 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=1373`; `diff_baseline_id: set=0 changed=0 cleared=0`: **identical to your trial after** (`unchanged=6639 corrected=0 nulled=0`).
* **Ramon's rule:** all 70 nulled rows were Signed Enrolled Bill (PDF), every other changed row an Enrolled with Governor's Action (your check and mine on the same 140-row list). Equal.

## Next (not yours)
The CAMS Iowa re-sample is the PM's model run: it can start now. The version-stage and not-a-version typing now reach api-v3 through core `9138282` (live since the 22:07 rebuild).

Not checked by me: production logs; the backup file md5 `d271e7a2ff9f3c833b00e7865d17b04f` and the restore point.

Tickets: OPEN-1532, OPEN-1533, OPEN-673.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
