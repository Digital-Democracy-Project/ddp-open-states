# Ramon's own words, 12-11 ~02:30 UTC (/go pop-ups in the prod session)

1. **New Jersey recompute (OPEN-1029, OPEN-1535): "Yes, ONE save on a fresh trial of 600-640 corrected, 0 cleared (Recommended)".** `recompute-diff-order nj --commit` once on a throwaway export of core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` (Route B, no restart), only if a fresh trial reads corrected 600-640, nulled 0, `is_bill_version changed 0`, `not_a_version 0`, `diff_baseline_id changed 0 cleared 0`; mode-600 backup of NJ's diff columns + restore point first; trial after must read 0.
2. **Connecticut text re-read (OPEN-1031, OPEN-1542): "Yes, ONE save if a fresh trial reads 699 / 800 / 0 / 0 (Recommended)".** `refresh-extraction ct --commit` once on the same core export (Route B), only if a fresh trial reads `bills_with_stale_docs=699 stale_docs=800 docs_skipped=0 docs_refused=0` (`diffs_would_change` may be 660-670); expected save line `diffs_corrected` about 653 (band 645-665, checked afterwards, cannot stop the save); backup of Connecticut's document rows + restore point first; trial after must read 0 stale. NOT approved: the full core release (api-v3/ddp-sync).
3. **Illinois scrape again (OPEN-1027): "Yes, one Illinois scrape on v179 now (Recommended)".** ONE `POST .../openstates-scrape/il`, no options, no retry, image scrapers `384a293e`+; stop at the first error; quote the LegiScan line.
Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
