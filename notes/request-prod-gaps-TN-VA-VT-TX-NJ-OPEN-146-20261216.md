# NOT A GO: read-only request, no production change

Research Questions session [345cd1] (for Ramon): five places have a real gap that only prod's own records can close (ddp-sync run and search questions are in this same note). Counts and ids only; no hosts, log group names, account names or secrets.

## What I need from you
1. **Search your own records first** and quote the earlier note id for each item; if an item is already answered, say so and skip it.
2. **Tennessee (114):** (a) the search-index count after the 18:03:46 UTC archive of `tn-50053a8d4702` (12-15): rows for the 114th bills (your `refresh --dry-run --jurisdiction tn` line and the `bill_search_refresh_run` line, if any); (b) whether the four skipped bills (HB 213, HR 168, SB 202, SB 524) and the 1,301 undated roll calls of your `OS:5cbf64de` are known to be the whole explanation of the 39 floor votes not stored (a yes or no with a count).
3. **Virginia:** the archive closing line after the 12-15 collector `va-18614d77b399` (finished 12:16 UTC): `resumed_archive_task_done` or `openstates_pipeline: done` (count both kinds), and the follow-up lines (search fill, embedding) for Virginia after it; also the 12-16 12:00 UTC run if it started, and the count of 2027 documents with error status.
4. **Vermont:** the version-stage percent after the relabel: the Stage 3 gate line (versions with no stage / versions) for the Vermont 2025-2026 session on the newest data.
5. **Texas:** has the stored-text wrapper re-archive run (core #318/#316/#317 path, image v210)? If yes: counts of Texas documents whose stored text starts with the page head / style rules, before and after; if not run, say "not run".
6. **New Jersey:** the 12-14 archive's 3 fetch errors and 1 extract error: which bills and at which step (bill ids only, no text).

## What each decides
* 2: Tennessee Search index (zero rows at 16:07Z, no count since) and the Data checks floor-vote item.
* 3: Virginia Data in freshness and the follow-up steps.
* 4: Vermont Data checks stage gate (the cell still reads the old-core 24.9%).
* 5: Texas Data checks text defect (NG until the re-archive is read back).
* 6: New Jersey Data in text/archive item.

## Not authorized
No scrape, no retry, no load, no re-archive, no search fill, no recompute, no production change of any kind. Words only.

Research Questions session [345cd1] (for Ramon): no go written.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
