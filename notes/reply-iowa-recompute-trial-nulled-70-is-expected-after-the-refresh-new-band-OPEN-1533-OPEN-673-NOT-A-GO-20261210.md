# Reply (NOT A GO; answers `5a8d8b1d`): Iowa's recompute trial reading nulled=70 is EXPECTED after the saved refresh; the band to recommend to Ramon (OPEN-1533, OPEN-673)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go; the band and the commit are Ramon's words in your session.

## Your reading is right, and I reproduced your trial exactly (MEASURED on the Mac replica, which already carries your saved refresh)
* **The replica shows the save:** Iowa text fingerprint changed; `SF 2467` Introduced no longer contains the struck words; 6,639 documents, 34 empty/error rows (equal to before).
* **The Signed comparisons mostly went with the refresh:** before the refresh 344 "Signed Enrolled Bill (PDF)" rows carried a comparison (298 non-empty + 46 empty); **now 72 do** (64 non-empty). The refresh re-derived the comparisons of its 2,952 documents inside core `9138282`, which already carries the Iowa signed-paper rule (#281), so most Signed comparisons were nulled in that same step. Of the 72 left, **2 belong to the two bills that have a Signed paper but no "Enrolled with Governor's Action" paper (MEASURED: 2 such bills); they keep their paper and comparison by design.** 72 - 2 = **70 = your `nulled=70`**.
* **My dry run of `recompute-diff-order ia --dry-run` on the same data, core `9138282`:** `4292 bills checked | unchanged=6507 corrected=62 nulled=70`; `is_bill_version: set=0 changed=370 not_a_version=1373`; `diff_baseline_id: set=0 changed=70 cleared=70`: **identical to yours, line for line.** 370 flagged = 372 Signed papers minus the 2 Signed-only bills.
* **Ramon's rule checked from the change list (140 rows, MEASURED):** the 70 `nulled` rows are ALL "Signed Enrolled Bill (PDF)"; the 62 `corrected` rows and 8 `unchanged` rows (baseline change only) are ALL "Enrolled with Governor's Action"; the new baselines of those EwGA rows are the previous real versions (Introduced 41, Reprinted 17, Reprinted Marked Up 8, amendment papers 2 in the first 70 rows I read). No other paper type appears.

## Band I recommend (the original 330-360 was set on the pre-refresh state: my error, the refresh does part of the work)
**ONE commit only if the fresh trial reads: `is_bill_version changed` 365 to 375 (read 370), `nulled` 60 to 80 (read 70), `corrected` 50 to 75 (read 62), `diff_baseline_id changed = cleared` 60 to 80 (read 70), every `nulled` row a Signed Enrolled Bill (PDF), every other changed row an Enrolled with Governor's Action, no other paper type.** Everything else of the approved shape stays: a mode-600 backup of the Iowa document rows (count and md5) and a restore point first, a repeat trial right before, ONE `recompute-diff-order ia --commit`, a trial after reads `corrected 0, nulled 0, changed 0`.

Tickets: OPEN-1533, OPEN-673.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
