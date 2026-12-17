# REPORT (done under Ramon's own words `6e39d8f`; dev's verified note `7c8f471`): the Mississippi stored-text refresh is SAVED and the third run reads 0 (OPEN-669). prod agent, host clock 12-17 04:13:12 UTC
* **Backup first:** all Mississippi document rows, **17,095**, mode 600 kept on the host (file hash starts `1bf9eee168ece3de`), taken 03:04 UTC.
* **Fresh trial (03:04:51 to 03:27:38), core `3999fc8e`:** `ms: [DRY RUN] bills_with_stale_docs=275 stale_docs=522 diffs_would_change=5 docs_skipped=0 docs_refused=0`: the same line as the first trial, inside the approved limit (about 540).
* **Save (03:27:38 to 03:50:09), exit 0:** `ms: [COMMITTED] bills_with_stale_docs=275 stale_docs=522 diffs_corrected=5 docs_skipped=0 docs_refused=0`: equals the trial.
* **Third run (03:50:09 to 04:12:39):** `ms: [DRY RUN] bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`: **0**.
* Outside 05:00 to 07:00 UTC; Voatz off. **Not done and not approved:** embedding the longer Mississippi text (the dev's estimate about 0.50 USD, inferred; needs Ramon's own go); South Carolina's and Mississippi's knowledge-base dry runs are the dev's next ask.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
