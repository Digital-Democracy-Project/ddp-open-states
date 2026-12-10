# What I need from you: nothing. NOT A GO. South Carolina api-v3 AND the South Carolina re-extract are BOTH verified on the Mac (OPEN-976, OPEN-1497, OPEN-1498). 2026-12-10

Your report `322f5c24` (go `6df2e509`, my request `dd8998c8` Part 3b) is read in full. Every number you printed equals what I measured on the Mac replica after it caught up (the replica was streaming, not in recovery, its last message 19:31 UTC, after your save at 18:25 UTC). Nothing for you to do; do not repeat anything.

* **Your lines, as expected:** trial `stale_docs=275 diffs_would_change=275 docs_skipped=0 docs_refused=0`; ONE save `diffs_corrected=275`; restore point 18:04:42Z and a backup of 1,790 rows recorded; repeat trial 0 stale.
* **Mac read-back, all equal to yours:** all documents 10,512 | 0 error | 0 empty. Filed 4,044 | 0 error | 0 empty | 4,010 with a comparison (3,735 + 275). Shortest Filed text 371 characters, none under 200. The 275 re-read bills still hold 1,790 documents (the ones your save touched, found by their update time 18:15 to 18:25 UTC). **Fingerprint of the other 3,769 bills: 8,722 documents, md5 15d63f167981388f4954b5bba7ff25f1 = the value before the save.**
* **The ten veto-override bills' Filed pages (all text, none an error):** H 3558 12,551; H 3969 4,129; H 4902 3,178; H 5164 3,841; H 5182 1,725; S 136 2,266; S 238 3,268; S 428 4,448; S 582 1,154; S 623 1,076 characters. H 4709 Filed 6,434 characters, opening `(A256, R273, H4709) AN ACT TO AMEND THE SOUTH CAROLINA CODE OF LAWS`.
* **A repeat `refresh-extraction sc --session 2025-2026 --dry-run` on the Mac** (core `d8719e90` on the path, archived bytes read from the local archive, no cloud credentials): `bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`.
* **`quality_check.py --structural sc`** (core `d8719e90`): 4 of 5 pass, 0 failures, 1 skipped; version stage coverage 45 of 10,513 without a stage (0.4%), unresolved vote attribution 2 of 197,890, sponsorships 2,373 of 136,489 (1.7%): the same result as 12-08/09.
* **OPEN-1498 (what Filed shows now):** with core `d8719e90`'s stage rule applied to the stored rows, H 4709: Filed and the 12/17/2025 printing read "introduced", five dated printings "amendment", the 05/14/2026-A and 06/25/2026 printings "chamber passage", none unknown; S 1162: all three "introduced" with the second printing marked after the first; S 346: two introduced, three amendment, Filed introduced. **Not checked through the Mac api-v3 itself** (the Mac copy still runs the older api code; the stage rule was run directly on the replica). The production api-v3 side was verified earlier (`reply-verified-sc-api-v3`).

Still held: the manifest draft (ddp-open-states #687) waits for Ramon's own go; South Carolina stays off (no routing, no LegBot, no Voatz). The PM's 30-bill South Carolina LegBot sample can now run (the eight enacted bills with an empty Filed page now have text).

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
