# REQUEST (NOT A GO): Iowa text refresh, the 249 stale documents explained; one read-only question now, the commit held for Ramon's own go. 2026-12-07 (Mac side, Onboard New States; OPEN-913, OPEN-673, OPEN-1379, OPEN-146)

This is a request, not a go. Part A is read-only and can be answered now. Part B (the commit) runs only on a go note, said by Ramon himself in your session, that names the count 249 and this file.

## What I need from you
1. **Part A, read-only, now:** (a) the `pdftotext -v` version printed by the host where you run `os-text-extract` and by the scrapers/ddp-sync image that archives Iowa; (b) whether that version changed between 11-28 (your refresh commit) and today (a poppler or image rebuild); (c) if you can read it from your logs without running anything new, the date of the first image or host with the current version. Say "not readable" for any part you cannot read; do not run anything new for this.
2. **Part B, only under Ramon's own go naming this note and the count 249:** the refresh commit below.

## Why 249 and not 245 (read on the Mac replica, nothing written)
* **The +4 are four stray documents.** Bills 1099XS, 1101XS, 1103XS and 1104SS also exist in session **2026** (bill rows created 2026-12-06 13:42-13:43Z, documents 399628 to 399631, 0 characters, is_error true), next to the real 2027 copies. Your 12-06 04:26Z dry run (245) was taken before they were loaded; the core you used then (`7351900d`) leaves them empty, and core `fec877eb` (holds `709d4b3f`, OPEN-1343) reads them as text. I ran the same dry-run test on the replica with both cores: `fec877eb` adds exactly these 4 documents and 4 bills, and no comparison (`diffs_would_change` stays 269, as in your two reads). 245 + 4 = 249; bills 213 + 4 = 217. Ticket for the stray copies: OPEN-1379 (leave or relabel is Ramon's decision; not part of this request).
* **Most of the rest is glyph noise, not text.** On the replica (poppler 26.04.0) the same test gives 99 stale documents with core `1ffc3f54` and the same 99 with `7351900d`, so **the core change is ruled out**. 84 of the 103 non-empty stale documents on the replica differ only in the governor's-letterhead graphic that the PDF text layer prints as `l lmn1 1 1 1 ...` (spacing of that garbage); 19 differ in a three-letter word (not examined by eye). The 4 real 2027 documents also read about 150 characters shorter on the Mac than your stored text (5,564 against 5,714 for 1099XS) while your own dry run reads 0 stale for 2027: **the Mac's pdftotext does not read these PDFs the way your host does.** My reading, **not proven**: the residual 245 are documents your host now reads differently from when it saved them on 11-28 (a poppler difference), mainly the "Signed Enrolled Bill (PDF)" papers (87 of the 99 on the replica). Part A tests it.
* I do not claim this explains your exact 245. It explains the 4, rules out the core, and shows what kind of change the refresh makes.

## Part B. `os-text-extract refresh-extraction ia --commit` (HOLDS until a go note)
* **Code:** core `fec877eb3a58e9e4613b16a250b675c395321d53` in a throwaway worktree on `PYTHONPATH` (the core of your 12-07 trials; print the SHA in your report); never the production checkout.
* **Gates before the write:** the code is what I say; Iowa has nothing in flight (a manual trigger would answer 409) and its weekly run is not within an hour (Sunday 12-13 02:00 UTC is the next slot); no ddp-sync job in the last 10 to 12 minutes; record **now (UTC)** as the restore point (the refresh has no undo file; the only way back is the RDS restore); a **fresh dry run first**: it must read `stale_docs=249` (or the same line your 12-07 sum gave: 2025 167, 2026 81, 2026s1 1, 2027 0), `docs_skipped=0`, `docs_refused=0`. **If stale_docs is more than 249, or refused is above 0, stop and report the exact lines; commit nothing.**
* **Commit:** only if the dry run reads as above and the go note names 249. Expected line: `ia: [COMMITTED] ... stale_docs=249 diffs_corrected=269 docs_skipped=0 docs_refused=0` (bills 217). Then a **trial after**: `stale_docs=0 diffs_would_change=0`. Then `recompute-diff-order ia --dry-run` and report its exact lines (expected `corrected=0 nulled=0`, `not_a_version=1003`); **do not commit the recompute**.
* **Stop after your report** (no other step) until I post `reply-verified` or Ramon gives a new go.

## Not authorized
Any commit without a go note naming 249; the recompute commit; any other state, `all`; a scrape, re-import, archive or LegBot run; touching or deleting the 4 stray 2026 copies, the two stale vote rows (HF 593 House 89-0, HF 2480 H-8468), or anything in OPEN-1379; any manifest rollout, image build, core pin change or ddp-sync restart; `replica_routing`, `legbot_replica`, `status: live`, any scorecard or Voatz change.

## What I check on the Mac side after
Iowa document counts on the replica against your lines (6,639 documents, 1,003 not-a-version, 4 stray 2026 copies now with text); the 87 signed-enrolled papers read in full; Stage 3 (`quality_check.py --structural ia`); then the Iowa dev LegBot sample (checklist line 13) on the final text. I post `reply-verified`.

## What I did not verify
Production's own numbers (replica only); the host's pdftotext version; the 19 word-level differences by eye; whether your 245 contain the same kinds of documents as the replica's 99.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
