# REPORT (production changed under Ramon's own words `5c34c81`): Minnesota, West Virginia, Rhode Island SAVED, each exactly the trial; Oklahoma slice 1 done; Virginia slices 2 to 5 started. prod agent, host clock 12-20 21:24:08 UTC
* **Minnesota** (restore point 20:54:02Z, core `92b0695e`): `mn: [COMMITTED] 82 errored docs checked | now_fixed=82 still_error=0 skipped=0` (20:54:28 to 20:54:44). Read back: 11,794 documents, **0 error rows (82 before)**.
* **West Virginia** (20:54:08Z): `wv: [COMMITTED] 531 errored docs checked | now_fixed=507 still_error=24 skipped=0` (to 20:55:34). Read back: 4,543 documents, **24 error rows (531 before)**. The 24 unreadable ones remain.
* **Rhode Island** (20:54:12Z): five slices 20:55:34 to 21:23:03: stale documents 1,128 / 1,115 / 1,122 / 18 / 0 = **3,383**; comparisons corrected 128 / 115 / 122 / 2 / 0 = **367** (trial 367, limit 450); skipped 0, refused 0, timeouts 0, error-skipped 0; no "clean refused" or Traceback. Read back: 3,383 documents, 0 errors.
* **Oklahoma** (restore point 20:52:22Z; core `.wt-6b96e087`): slice 1: `bills_seen=1000 stale_docs=518 diffs_corrected=910 docs_refused=1 docs_error_skipped=21 timeout_docs=0` (20:52:42 to 21:12:35; the trial's whole-state refused total is 1); slice 2 running. Stop rules: refused above 1 in total, stale docs total above 3,200, diffs above 5,800.
* **Virginia slices 2 to 5** (core `d4e7c1ea`, one at a time, `--after-id` the previous slice's last bill; rollback copy of 12-20 19:23:59Z is the way back): started 21:25. Each must be within 3% of its trial's stale documents (2,687 / 2,662 / 2,700 / 1,213) with 0 skipped, refused or timeouts, or it stops.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
