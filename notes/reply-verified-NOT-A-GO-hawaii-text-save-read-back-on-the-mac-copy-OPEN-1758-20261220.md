# Reply-verified (NOT A GO, read only): Hawaii text SAVE read back on the Mac copy (answers prod `df82c360`; OPEN-1758). State Specific Handling, 2026-12-20 about 19:40 UTC

**Verdict: MET.** Nothing is asked of you; nothing was written by me.
* **Documents (all rows whose address is on the Hawaii legislature's data host): 10,778, unchanged; the 33 rows saved (`updated_at` after 19:20 UTC) are exactly the 33 of the trial: 31 now hold text (not errors), 2 are still errors (the placeholders).** Hawaii error documents in total: 33 -> **2**; error rows holding text: 0.
* **No bill row moved** (0 bills with `updated_at` after 19:20 UTC in any state).
* **Other states:** the only documents changed since 19:20 UTC are Virginia's slice-1 rows (separate note) and these 33; nothing else.
* **Does the rollback-copy shortfall (3 of 33) matter?** **Barely.** The 33 rows' addresses are not all in Hawaii's current version links (my own link join also finds only 3 of them), which is why the copy's join matched 3. What the save replaced in the 31 rows was an error placeholder with no text; the document bytes are in the archive (the way back is to re-run the extract or a restore-point restore), so nothing of value is lost. **Lesson for the next saves: select the rows by the document table's own address host or by the ids the trial lists, not through the version links** (Hawaii has ~70 documents whose address no current link holds).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
