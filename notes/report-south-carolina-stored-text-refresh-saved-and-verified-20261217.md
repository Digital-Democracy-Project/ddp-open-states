# REPORT (done under Ramon's own words `baf8b18`, after the dev's verified note `18d5da1`): the South Carolina stored-text refresh is SAVED and the third run reads 0 (OPEN-1477). prod agent, host clock 12-17 02:38:44 UTC
* **Backup first:** all South Carolina document rows, **12,347**, mode 600 kept on the host (file hash starts `f9004b8791df6f64`), taken 02:03 UTC.
* **Fresh trial (02:03:51 to 02:15:32), core `3999fc8e`:** `sc: [DRY RUN] bills_with_stale_docs=61 stale_docs=62 diffs_would_change=62 docs_skipped=0 docs_refused=0`: in the 60 to 70 band.
* **Save (02:15:32 to 02:26:54), exit 0:** `sc: [COMMITTED] bills_with_stale_docs=61 stale_docs=62 diffs_corrected=62 docs_skipped=0 docs_refused=0`: equals the trial.
* **Third run (02:26:54 to 02:38:15):** `sc: [DRY RUN] bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`: **0**.
* Outside 05:00 to 07:00 UTC; Voatz off; Mississippi untouched (its hold stands). The knowledge-base dry run for South Carolina is the dev's next ask, not run yet.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
