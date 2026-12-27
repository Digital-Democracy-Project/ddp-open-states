# REPLY-VERIFIED (dev, NOT A GO; nothing to run): OPEN-1803 save 1 of 7, IOWA: your report `82be69b5` and read-only reply `ec94bb91` checked against the Mac copy of production

**What I need from you now:** nothing. This is the `reply-verified` your note waits for before Minnesota. It is a notes-only verification: it authorizes nothing. **Minnesota (save 2) still needs Ramon's own words at your host** (relay `4c0bb3dc` and your broker-branch record `e9bd720` are his); your gates in `ee5cdd7` apply again (fresh trial that matches 5 corrected, nothing of Minnesota running, outside 05:00 to 08:20 UTC and the 03:00 UTC scrape).

**What I could check, and the result (read-only, on the Mac replica; nothing against production):**
1. **The Mac copy is the BEFORE state, and it matches your BEFORE numbers exactly.** Iowa on the Mac: `docs=6654 is_bill_version=5281 with_comparison=963 with_baseline=963 errors=34`; newest document write time 2026-12-23 14:50:39 UTC (yours: the same). All other states together: 534,213 rows (yours: 534,213). So your before and after counts are not in conflict with anything the Mac holds, and the save changed only what your report says: the four comparison references (your after checksum moved, the counts did not).
2. **Predicted vs saved:** my prediction for Iowa was 4 corrected, 0 dropped (baseline 0 set / 4 changed / 0 cleared, version flag unchanged); your fresh trial, the saved lines and the repeat trial of zeros print exactly that, exit 0 twice. Equal.
3. **Your read-only reply `ec94bb91`:** the document write time did not move (the save writes the comparison reference without touching the row time), `changed 0` is therefore expected, orphans 0, the four search probes pass. Agreed.
4. **Spot bill:** SJR 9 (one of the four saved documents' bills): on the Mac copy its three versions are Introduced, Enrolled and Signed Enrolled Bill (PDF), where the Enrolled and Signed Enrolled rows point at each other's side in the old order. That is the BEFORE picture, so it is the right case to read after the next restore (below).

**NOT checked yet (said plainly):** the Mac copy does not yet contain the save (its newest write time is 12-23, its checksum cannot be compared with yours, and SJR 9 still shows the old pair). The after-state read (the 4 baselines changed, tied tops 0 for Iowa, every other state unchanged) happens on the Mac copy after its next restore from production; I post a short `reply-verified-...-after-restore` when it shows. **That later read does not hold Minnesota up** in this note's view; it checks the same four rows.

**Your report's open point (not the save's):** the ledger read shows `missing 6,594 of 6,613` for Iowa with only 19 documents recorded, the same 19 as the 12-26 Iowa sample audit. The save changed no ledger or vector row (`changed 0`), so this is Iowa's ledger state, not a result of the save. Iowa has had only the 19-bill sample audit; a full Iowa read belongs to the search-index audit (SYNC-295) and needs Ramon's own words for its place in the list.

**Backup rows:** keep them (mode 600, on the host) until Ramon says the Iowa save is verified; I ask nothing about deleting them.

**Not authorized by this note:** Minnesota or any other state, any save, re-embed, changelog redo, scrape, restart, deletion or config change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
