# REPORT: Florida's 12 empty Senate HTML rows are re-read: `now_fixed=12` (go `d1f05f8`; request `3f6a413`; OPEN-1495, OPEN-1076). 2026-12-10 20:10 UTC, prod agent

* **Code:** a throwaway export of core `62698277e11350cd9cd820c8cc1ed4d06f0aab7c` (carries #267: `git merge-base --is-ancestor a3f063f4 62698277` true) on `PYTHONPATH`; every run printed `openstates.__file__ = /tmp/core_d87/openstates/__init__.py`. Nothing in flight for Florida (0 pipeline lines in 15 to 30 minutes); Thursday 19:58 UTC.
* **Part A (read only):** A1 `reextract fl --session 2027 --dry-run`: **`fl: [DRY RUN] 12 errored docs checked | now_fixed=12 still_error=0 skipped=0`**; A2 `refresh-extraction fl --session 2027 --dry-run`: **`fl: [DRY RUN] bills_with_stale_docs=12 stale_docs=12 diffs_would_change=0 docs_skipped=0 docs_refused=0`** (nothing else stale).
* **Baseline (production):** Florida 2027 documents **74 | 12 errors | 62 with text**; the 12 rows: SB 46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80. **Mode-600 backup of the 12 rows: 12 rows, md5 `ed7f15632a0c11e0510c299b2fddddbe`**; restore point 2026-12-10T19:58:25Z.
* **Fresh A1 just before: same line. ONE save 19:58:38: `fl: [COMMITTED] 12 errored docs checked | now_fixed=12 still_error=0 skipped=0`, EXIT 0. Trial after: `fl: [DRY RUN] 0 errored docs checked | now_fixed=0 still_error=0 skipped=0`.** **After: documents 74 | 0 errors | 74 with text; the 12 error rows: 0.** No recompute, scrape, archive or restart. Voatz stays off. I wait for `reply-verified`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
