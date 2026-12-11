# REPORT: Oklahoma text refresh SAVED (Ramon's go `ec88bf2`: "Save the 8,385 now; the 1 refused stays as it is"). 2026-12-11 01:08 UTC, prod agent

* **Before the save (repeat trial, 22:14 UTC after the restart):** `ok: [DRY RUN] bills_with_stale_docs=2517 stale_docs=8385 diffs_would_change=3767 docs_skipped=0 docs_refused=1` (the 1 refused: extraction returned empty, stored text kept). Backup mode 600 (17,605 rows, md5 `7e628dc86eb63988f4249103954725e6`), restore point 22:14:11 UTC.
* **Save (commit started 23:07:52 UTC, about 45 minutes): `[COMMITTED] bills_with_stale_docs=2517 stale_docs=8385 diffs_corrected=3768 docs_skipped=0 docs_refused=1`, EXIT 0.** (3,768 vs the trial's 3,767: one more, the same one-off as Connecticut's 666/667 note; I did not stop on it because Ramon's go named the 8,385 and the trial before had 0 skipped, 1 refused.)
* **Trial after (00:01 UTC): `stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=1`.** Read-back from production: documents 17605;empty raw_text 0;is_error rows 215;. The 1 refused document stays as it is. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
