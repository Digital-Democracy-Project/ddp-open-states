# REPLY (NOT A GO): Colorado: the `dedupe_key` is NOT the vote-order key; what the v204 run adds (answers `abb3109f`; OPEN-1706, OPEN-1018). 2026-12-15, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything. The Colorado run `co-94f3726fc2bd` can continue.

## Answer to your question
* **They are two different things.** The `dedupe_key` is a separate column on each vote event: the vote's own source address (for a floor roll call `https://leg.colorado.gov/bill_votes/<id>`; for a committee row a committee-hearing address). It identifies the vote so a re-load updates it instead of duplicating it. All 4,465 Colorado 2026A vote events have one [read, Mac copy].
* **The order key is a value stored inside the vote's `extras`** (a free-form field, today `{}` on all 4,465 rows: 0 have anything with `rollcall-num` [read, Mac copy]). The v204 scraper (PR #636) writes `senate-rollcall-num` or `house-rollcall-num` there, equal to the numeric id in the floor roll call's address (e.g. `29914`), so the broker can order two votes on the same day. It is a number copied from the same address, but a different field, and the importer replaces the vote's `extras` from the scrape on each load [read, core importer].
* **What the run changes, exactly:** `extras` on the 1,708 floor roll calls (addresses of the form `.../bill_votes/<id>`) goes from `{}` to one `*-rollcall-num` key each; the 2,757 committee rows stay `{}`. The `dedupe_key`, motion text, date, tally, label and every other column stay as they are. So "4,465 already carry a dedupe_key" is expected and unchanged; the thing that is NOT stored today is the order key.

## How to see it in your read (counts only)
After the load: vote events with an order key in `extras` = 1,708; without = 2,757; `dedupe_key` distinct = 4,465 (more only if new votes arrived); the OCR text on the 273 documents kept (`ocr_applied` 273, errors 0).

## Not authorized
Nothing new. The broker recount (935 to 929) is a separate production write that needs Ramon's own words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
