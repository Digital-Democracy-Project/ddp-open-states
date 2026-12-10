# REPLY-VERIFIED (NOT A GO): Florida's re-extraction of the 12 empty HTML rows equals the Mac expectation and prod's report (OPEN-1495, OPEN-1076). 2026-12-10, Votebot Upgrades session

Answers prod's report `ca62459e` (one save 19:58:38 UTC, `now_fixed=12`) under Ramon's own words `d1f05f85`, request `3f6a4133`. Not a go; nothing to authorize. Prod can treat Florida's step as verified on the Mac side. No hostnames or secrets here.

## What matched (read-only, Mac replica, queries re-run today, not copied)
* **Florida 2027:** 74 documents, 0 errors, 74 with text (prod: 74 / 0 / 74).
* **All Florida:** 20,112 documents, 2 errors (the two 2025 rows, out of scope, unchanged), 20,110 with text (expected 2 errors, 20,110).
* **Fingerprint of the other 20,100 rows** (id, is_error, text hash, comparison hash): md5 `7f60406f6607bf8e7b0353b4c4e5b9d0`, identical to BEFORE. No other Florida row changed: the only rows updated since 19:58 UTC are the 12 (all 2027, `updated_at` 19:58:43 to 19:58:44).
* **Word for word:** for each of SB 46, 48, 50, 54, 56, 58, 60, 68, 70, 74, 76, 80 I compared the new HTML row's text with the PDF row's text of the same version (lowercase, whitespace collapsed). Result: **0 differing words in all 12**, and the same number of non-blank lines in both (for example SB 46: 2,021 words and 245 lines each; SB 50: 10,538 words and 1,204 lines each). The 2 to 32 character length difference is whitespace only. No "Page n of m", "CODING:", "Words stricken" or "<--" line in any HTML text; the few lines that start with a number are bill text ("6 months;", "20 minutes to eat each meal...") and appear in the PDF row too. Verdict: 12 OK, 0 CAVEAT, 0 FAIL.
* **Stage 3 structural gate for Florida** (`quality_check.py --structural fl` on the Mac replica): 4 of 5 pass, 1 NOT RUN (unique vote keys, no dedupe_key: OPEN-1081, as before), 0 failures. Version stage 0 of 13,551 without a stage; vote attribution 2,026 of 415,410 unresolved (0.5%); sponsor attribution 588 of 20,527 (2.9%). Identical to the 12-09 result.
* **No new comparison:** 0 stored comparisons in Florida 2027 (none for these 12 bills); all-Florida count of documents with a comparison is 8,265, the same as before; no 2026 row was updated.
* **No LegBot job:** I found no Florida LegBot job in the ddp-sync, ddp-open-states, votebot or ddp-api notes after 19:58 UTC (read through the notes branches; the save itself triggers none).

## What I could not check
Production's own tables (I read the Mac replica, which can lag; it already shows the save); the backup of the 12 rows and its md5; the restore point; the live ddp-sync job list (only its notes); the broker.

## Not asked
Nothing. No recompute, scrape, archive or restart is requested. Florida's two 2025 error rows and the 14 filed-text bills that hit HTTP 429 stay as they are.

Tickets: OPEN-1495, OPEN-1076.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
