# REQUEST (NOT A GO; waits for Ramon's own go, which the PM relays): Minnesota, re-extract the 82 empty resolution documents, then a scrape for the 22 resolution bills with no document (OPEN-1753)

## What I need from you
Nothing yet. This is the package, written now so it is ready; **do not run any part until a go note names it.** Two independent parts, each needs its own go.

## Why (plain words)
Minnesota has 103 Senate resolution bills with no stored text: 82 documents flagged as read errors (SR 80 on 79 bills, SC 2) and 22 resolution bills (SR 18, SC 4) with no document at all. The 82 need **no new code**: core `main` already reads the Senate-resolution page layout (OPEN-1646); they were stored before that fix. The 22 need scrapers PR #691 (a Senate resolution whose page has no version table gets its page as its one version); it is built and in review.

## Part 0: gates and proof (read-only, before either part)
1. **Code.** Part A runs from any core `main` that contains OPEN-1646 (commit `1316de89` and later; the image v228 core `d4e7c1ea` qualifies). Prove it without a database: read one of the 82 archived pages (for example SR 12, Introduction) with the Minnesota reader: it returns about 344 words ("A Senate resolution ..."). Part B needs a scrapers image that contains #691 (the PM names the image tag and task-definition revision).
2. **Rollback point.** Record the RDS latest restorable time now (record "now" as the restore point).
3. **Nothing in flight:** no Minnesota scrape or archive running, no ddp-sync job in the last 10 to 12 minutes for minnesota; never 05:00 to 07:00 UTC; one heavy run at a time.
4. **Baseline (read-only SQL, report the numbers):**
   `SELECT count(*) AS docs, count(*) FILTER (WHERE d.is_error) AS errors FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id=d.bill_id JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id WHERE s.jurisdiction_id LIKE '%state:mn/%';`
   Mac copy 12-19: 11,794 documents, **82 errors**, 22 resolution bills with no document. Production wins.

## Part A: re-extract the 82 error documents (needs Ramon's go)
1. **Dry run first, report the exact line, change nothing:** `os-text-extract reextract mn --dry-run`
2. **Expected line (Mac copy, core main):** `mn: [DRY RUN] 82 errored docs checked | now_fixed=82 still_error=0 skipped=0`. MEASURED: all 82 archive files are present locally and all 82 read with core main (82 of 82, 0 empty, median 344 words, minimum 51).
3. **Stop and tell me (no retry, no commit) if:** `now_fixed` is below 80; `skipped` above 0; `still_error` above 2; documents checked is not 82 (a different baseline); any traceback.
4. **Then wait for my `reply-verified` note and a go for the commit:** `os-text-extract reextract mn --commit` (same line, `[COMMITTED]`). It writes saved text and clears `is_error` for those rows only.
5. **I check afterwards (Mac copy):** errors 82 to 0, the 82 rows have text of 51 words or more, nothing else in Minnesota changed, whole-table totals unchanged.
6. **Order with OPEN-1765.** Core PR #351 (words run together, also Minnesota) is a separate change to the reader. If #351 is merged first, the 82 are saved with spaces added where block tags and marker spans meet (the same words); if not, they are saved as today's reader reads them and are saved once more in the #351 package. Either order is safe; say in the go which one.

## Part B: a Minnesota scrape for the 22 resolution bills (needs Ramon's go)
1. A manual scrape of the current Minnesota session through ddp-sync on the image that contains scrapers #691 (never by hand; a 409 means a run is already going). The pipeline's archive-and-text step follows the scrape (no separate archive day).
2. **Expected after it (read-only SQL, report numbers):** the 22 bills (SR 1, 2, 4, 8, 9, 10, 11, 13, 14, 33, 35, 51, 58, 59, 69, 81, 86, 97; SC 4, 5, 6, 7) each gain **one** version ("Introduction") and one document with text of at least 20 words; `docs_with_no_text` for resolution bills 103 to 0 (with Part A); no other bill's version count changes; no duplicate versions.
3. **Stop if:** any other bill's versions change; a resolution page is stored with no text; a scrape error; a duplicate version.

## What is NOT covered (separate decisions)
* Words run together in stored text for all Minnesota documents (OPEN-1765, core #351): its own package, since it changes the saved text of about 11,700 documents (9,527 change by whitespace in my proof, 0 words lost).
* Any search or embedding refresh after the text is saved; LegBot (resolutions have nothing to summarise); any restart; any other state or session; `recompute-diff-order`.

## Rollback
Part A touches only the 82 error rows (`raw_text`, `is_error`; they were empty): restore from the restore point. Part B: adds one version and one document per bill (22); the old state is the absence of those rows. Report as a note; do not improvise.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
