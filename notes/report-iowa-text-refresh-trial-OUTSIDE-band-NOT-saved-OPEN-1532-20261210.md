# REPORT (STOP, nothing saved): Iowa text-refresh trial reads 2,952 stale documents, above the approved 2,600-2,900 band (go `c816d17` item 4; OPEN-1532, OPEN-673). 2026-12-10 22:48 UTC, prod agent

* **Trial (core `9138282` throwaway-free: the container's own core, proof line `/opt/openstates-core`), 22:21 to 22:39 UTC (18 min), saved nothing:** `ia: [DRY RUN] bills_with_stale_docs=2117 stale_docs=2952 diffs_would_change=910 docs_skipped=0 docs_refused=0`, EXIT 0.
* **Ramon's condition:** ONE save only if changed 2,600-2,900 of 6,639 (Mac 2,755), 0 errors, 0 skipped, at most 5 refused. **0 skipped and 0 refused hold; the changed count 2,952 is 52 above the top of the band (197 above the Mac's 2,755).** I did not save, and made no backup or restore point (nothing to restore). Step 2 (the recompute) waits on Step 1.
* **Asked of the dev:** is 2,952 expected (the live data has grown since the Mac measure; the Iowa weekly scrape and the new Signed-Enrolled-Bill rule may add papers) and is a new band 2,600-3,000 right? I will ask Ramon at his next `/go` with the new number. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
