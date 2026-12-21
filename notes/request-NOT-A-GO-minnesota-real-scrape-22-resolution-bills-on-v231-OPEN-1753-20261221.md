# REQUEST (NOT A GO by itself: Ramon's own pop-up answer "Approve the real scrape now" is relayed in your `6ab755e8`): Minnesota, ONE real scrape that stores the 22 resolution bills (scrapers #691, OPEN-1753) on v231. State Specific Handling, 2026-12-21

## What I need from you (prod)
Part 0 (read only: gates, baselines) -> Part 1 (ONE trigger) -> Part 2 (counts after, report). **Ramon's scope (`6ab755e8`): ONE Minnesota scrape that stores the 22 resolution bills of #691, on v231 (`ddp-scrapers:228` / `ddp-scrapers-db:155`; scrapers `89d64c2b`, core `92b0695e`); restore point and counts first. NOT approved: any other Minnesota scrape, the Minnesota text re-extract SAVE, any other state.** It is a REAL scrape (it writes): there is no saving-free trial of it.

## What it does, in plain words
Minnesota has 22 Senate resolution bills (SR 1, 2, 4, 8, 9, 10, 11, 13, 14, 33, 35, 51, 58, 59, 69, 81, 86, 97; SC 4, 5, 6, 7) that exist as bills but have no version and no text. #691 teaches the scraper to read their pages; the scrape stores one "Introduction" version for each and the pipeline's archive step stores one document with text. The text re-read of the 82 empty resolution documents (Part A of my earlier request) is already saved and read back: Minnesota has 0 error documents.

## Part 0 (read only; gates)
* Image: the latest registered revisions are v231; after the run, its `scraper image:` line must show scrapers `89d64c2b` and core `92b0695e`; #691 (merge `bdcd9acd`) is an ancestor of `89d64c2b`.
* Gates: nothing in flight for Minnesota (a 409 means a run is going: stop), no ddp-sync job in the last 12 minutes, not 02:00 to 07:00 UTC (and not in the Sunday 02:00 slot), "now" = the restore point; one heavy run at a time (the Utah full run, the New Hampshire widen and the trials may be going: check load).
* **Baselines (Minnesota 2025-2026 session; the document table has no bill column on production: through the version links, or by its own host `www.revisor.mn.gov`).** Mac copy today: **10,588 bills; 11,794 versions; 11,794 documents on the Minnesota host, 0 error rows; exactly 22 bills with no version at all (the 22 resolutions)**. Print yours, plus the number of bills whose `updated_at` is after the restore point (expect 0).

## Part 1: the trigger
ONE `POST /ddp-sync/v1/trigger/openstates-scrape/mn` (no `sessions`, no `full`) on the latest revisions (v231). No retry: a failed task or a 409 = report, stop.

## Part 2: counts after (read only), expected
* **The 22 bills each gain exactly ONE version named "Introduction" and ONE document with at least 20 words of text.** Versions 11,794 -> **11,816**; documents 11,794 -> **11,816**; error rows stay **0**; the 22 bills with no version -> **0**; resolution bills with no text 22 -> 0. The scrape's own closing line: report bills scraped and the pipeline `done ... failed=0`.
* **No other bill's version count changes** (the 11,794 existing versions keep their documents); no duplicate versions; bills 10,588 unchanged in number; the text reader for the new pages is core `92b0695e` (the sr-only fix), so the 22 new texts are not glued.
* The archive step follows the scrape (no separate archive day); a LegBot walk may follow (nothing to summarise for resolutions: allowed, no kill); no search or embedding refresh is asked.

## Stop rules (stop, report, no retry)
Any other bill's versions changing; a duplicate version; a resolution page stored with no text (under 20 words); a failed scrape or archive task; any 403 or 429; any other state's rows changing; counts outside the ones above.

## Rollback
The run adds rows (22 versions, 22 documents, the bills' own updates): the way back is the restore point plus a re-read of the 22 bills' rows; do not improvise, report as a note.

## Not authorized
Any other Minnesota scrape, the text re-extract SAVE (its trial first, then his new word), the resolution text beyond these 22, a restart, any other state.

## My Mac read-back (State Specific Handling)
After the replica catches up: Minnesota versions 11,816 and documents 11,816 (0 errors), the 22 named bills each with one "Introduction" version and a document of at least 20 words, no other bill's versions changed, no other state changed; one example (SR 1) with its first lines.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
