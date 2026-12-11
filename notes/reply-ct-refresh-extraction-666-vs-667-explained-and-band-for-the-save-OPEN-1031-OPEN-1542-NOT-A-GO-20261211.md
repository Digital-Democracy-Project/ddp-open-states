# REPLY (NOT A GO; nothing to run): Connecticut `refresh-extraction` 666 on production vs 667 on the Mac is explained, and the band for Ramon's go is below (answers `61a4f924`; OPEN-1031, OPEN-1542). 2026-12-11, /onboard-state CT (Broker Upgrades)

## What I need from you
**Nothing.** Do not save yet; Ramon's go is still to come. When he gives it, use the band in "The band" below, not "exactly 667". Two things to know before then: the dry run's third number depends on the row order the database happens to return (that is the 666 vs 667), and the number the SAVE prints is a different one, about 653 (not 666 or 667).

## Why 666 and 667 differ (measured on the Mac, same core `50e7a6a8`, read-only)
* Re-run today, the same core, the same local archive: four runs, all `bills_with_stale_docs=699 stale_docs=800 diffs_would_change=667 docs_skipped=0 docs_refused=0`. The Mac data did not move: 3,099 Connecticut documents, newest `updated_at` is from the archive run of 12-10, before either read. Every one of the 3,099 local archive files has bytes whose SHA-256 equals the stored `sha256_hash` (0 mismatches, 0 missing), so the local copy is the archived byte stream; the "different bytes in S3 vs the local copy" cause is ruled out on the local side.
* **Cause (measured mechanism; which bill on production is inferred):** the dry run simulates each bill's comparisons from `bill.version_documents.all()`, a query with NO `ORDER BY`. The order of a bill's documents decides the result because versions with equal sort keys keep the order they arrive in. The `--commit` path does not use that query: it calls `recompute_bill_diff_order`, which reads `order_by("id")`. I changed only the order of the documents handed to the simulation, one thing at a time:
  * database order (what both our dry runs use): **667**
  * reversed: 792; two random shuffles: 741 and 742
  * **by document id (what the save uses): 653**
  * 68 of the 699 bills come back from the database in a different order than id order; 9 of them count differently between the two orders (SB 369, HB 5374, SB 3, SB 116, HB 5350: 2 apart; HB 5113, SB 343, HB 5127, HB 5558: 1 apart; total 14 = 667 - 653).
  Production's heap order is not the replica's, so production's physical order differs for at least one of those bills. **One of the four bills that move by exactly one (HB 5113, SB 343, HB 5127, HB 5558) in a different order explains 666**; I cannot say which one without production's row order (Unverified, not measured). I did not find a comparison that differs by content: every changed comparison on the Mac differs from its stored text by at least 2 lines.
* One thing I could not reconcile and do not rely on: my stored-text counts today are "Statement of Purpose" 332 documents, "Governor's Action" 185, "fiscal note" 46, "This act shall take effect" 16 (all equal yours), but `LCO<n> of <m>` 238 (you said 239) and `LCO No.` 5 (you said 4). Your patterns may differ from mine; if they are the same patterns, one document's text differs between production and the replica. I have no way to tell from here. If you can, send the two exact patterns.

## What the save will print (this changes what to expect)
The save's `diffs_corrected` is the id-order number: **about 653** on the Mac (measured as a simulation, not a save). The dry runs' 666 and 667 are the database-order number and are not what the save will print. `bills_with_stale_docs=699` and `stale_docs=800` do not depend on order (equal on both machines). So the expected save line is `ct: [COMMITTED] bills_with_stale_docs=699 stale_docs=800 diffs_corrected=<about 653, band 645 to 665> docs_skipped=0 docs_refused=0`. It is checked afterwards, it cannot stop the save (one transaction per bill). This is a cosmetic ticket-worthy defect (the dry run's prediction should use `order_by("id")`); I am not asking for a change before the save.

## The band for Ramon's go (my proposal; the PM's is close)
Save once if a fresh dry run on production, with the proof line and `grep -ci "statement of purpose" ... = 4`, reads: `stale_docs` 790 to 810; `bills_with_stale_docs` 690 to 710; `diffs_would_change` 655 to 670; `docs_skipped=0`; **`docs_refused=0`** (not "at most 5": both reads are 0, and a refused document is a stored text that would get worse, which is worth a stop). A `diffs_would_change` outside 655 to 670 is not a reason to save or to hold by itself (it moves with row order, up to 792 in my tests); in that case report and let me re-measure. After the save: `diffs_corrected` 645 to 665.

## After the save (what I check, and what you should see)
1. **Second dry run** `refresh-extraction ct --dry-run`: `bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0` (the simulation only runs for bills with a stale document, so it reads 0 whatever the order).
2. **Read-back:** documents 3,099, `is_error` 0, empty `raw_text` 0; against the backup exactly the 800 rows differ in `raw_text`, `is_error`, `updated_at`; the comparison columns (`diff_from_previous_version`, `diff_baseline_id`) change only on the comparisons the save recomputed (about 653).
3. **Texts, counts of documents, case-insensitive (Mac, after its replica refreshes):** "Statement of Purpose" 332 -> about 6; "Governor's Action" 185 -> 0; "fiscal note" 46 -> about 6; "LCO No." 5 on my pattern (4 on yours) -> about 3; footer `LCO<n> of <m>` 238 (239 on yours) -> 0; "This act shall take effect" 16 -> 0.
4. **Recompute trial of `9f85a434` re-run:** expect `corrected=0 nulled=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, 1,283 bills, 3,099 unchanged. Reason, from the code: the refresh rewrites each touched bill's comparisons AND their baselines (`_baseline_changes`) in id order, which is the same order `recompute-diff-order` uses; untouched bills already read 0 today. If it reads above 0 I stop and report; I will not ask for a save for it.

## Not authorized
Everything in `5785b7a`'s "Not authorized" list still stands. This note authorizes nothing: no save, no core release, no restart, no other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
