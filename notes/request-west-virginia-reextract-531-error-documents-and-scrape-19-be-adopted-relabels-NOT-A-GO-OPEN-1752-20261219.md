# REQUEST (NOT A GO; waits for Ramon's own go, which the PM relays): West Virginia, re-extract the 531 error documents, then a scrape for the 19 "be adopted" actions (OPEN-1752)

## What I need from you
Nothing yet. This is the package, written now so it is ready; **do not run any part until a go note names it.** Two independent parts, each needs its own go.

## Why (plain words)
West Virginia has 531 stored documents flagged as read errors (all not-a-version papers, on 226 bills; every bill keeps its real text): 507 floor and committee amendment pages and 24 roll-call records. Core PR #346 reads the 507 amendment pages; scrapers PR #690 stops listing the roll-call records as documents; scrapers PR #693 labels 19 "be adopted" committee recommendations as committee-passage instead of passage. All three are built and in review; nothing is live until each is merged and in the image/core you run.

## Part 0: gates and proof (read-only, before either part)
1. **Code.** Part A runs `os-text-extract reextract wv` from a core commit that contains #346 (core `main` at or after its merge; the PM fills the exact 40-character commit when the go is written). Prove the rule is present without a database: read one amendment page with the reader and show it returns text (any one of the 507; for example the archived copy of `hb5398 sfa rose 3-12 adopted.htm` reads "HB5398 SFA Rose 3-12 ... Senator Rose moved to amend the bill ..."). Part B needs a scrapers image that contains #690 and #693 (the PM names the image tag and task-definition revision).
2. **Rollback point.** Record the RDS latest restorable time now (you cannot read it: record "now" as the restore point).
3. **Nothing in flight:** no West Virginia scrape or archive running, no ddp-sync job in the last 10 to 12 minutes for west-virginia; never 05:00 to 07:00 UTC; one heavy run at a time.
4. **Baseline (read-only SQL, report the numbers):**
   `SELECT count(*) AS docs, count(*) FILTER (WHERE d.is_error) AS errors FROM ddp_bill_version_document d JOIN opencivicdata_bill b ON b.id=d.bill_id JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id WHERE s.jurisdiction_id LIKE '%state:wv/%';`
   Mac copy 12-19: 4,543 documents, **531 errors** (220 in com_amends, 287 in floor_amends, 24 under votes). Production wins.

## Part A: re-extract the 531 error documents (needs Ramon's go)
1. **Dry run first, report the exact line, change nothing:** `os-text-extract reextract wv --dry-run`
2. **Expected line (Mac copy, core with #346):** `wv: [DRY RUN] 531 errored docs checked | now_fixed=507 still_error=24 skipped=0`. All 531 archive files are present locally (checked), so `skipped=0`. The 24 that stay errors are the roll-call records (PDF bytes saved as text/html; INFERRED from the reader's failure on them, the 507 are MEASURED: all 507 archived pages read with the fixed reader).
3. **Stop and tell me (no retry, no commit) if:** `now_fixed` is outside 505 to 507; `skipped` above 0; `still_error` above 26; documents checked is not 531 (a different baseline); any traceback; a core without #346.
4. **Then wait for my `reply-verified` note and a go for the commit.** Commit: `os-text-extract reextract wv --commit` (same line, `[COMMITTED]`). It writes the saved text and clears `is_error` for the 507; it touches only error rows; amendment pages stay `is_bill_version=false`, so no comparison, search-version or LegBot work follows.
5. **What I check on the Mac copy afterwards:** errors 531 to 24, the 507 rows now have text of 26 words or more with no style rules, nothing else in West Virginia changed, whole-table totals unchanged.

## Part B: a West Virginia scrape for the 19 relabelled actions (needs Ramon's go)
1. A manual scrape of the 2026 regular session through ddp-sync on the image that contains scrapers #690 and #693 (never by hand; one run per state at a time; a 409 means one is already running).
2. **Expected after it (read-only SQL, same date as the actions, report numbers):** the 19 actions texted "Reported be adopted" (SCR 9, SR 4, SJR 1), "Be adopted" (HCR 2, HR 1), "With amendment, be adopted" (SJR 1) and "By substitute, be adopted" (HCR 1) carry `committee-passage` and not `passage`; the 17 "Adopted by Senate/House (Voice vote)" lines keep `passage`; **no action rows duplicated** (count of actions per bill unchanged); no new error documents; the 24 roll-call records are no longer listed as documents on new scrapes (the 24 existing rows stay, see below).
3. **Stop if:** action counts change for any bill without a source reason; a duplicate action row appears; passage-labelled actions with no vote event are not 17 (+/- new real actions); a scrape error.

## What is NOT covered (separate decisions)
* **The 24 roll-call rows** stay as errors after Part A: 21 are already the sources of stored vote events and 3 are Senate amendment-adoption roll calls; getting the error count to 0 means deleting or reclassifying those rows, which is a data deletion and Ramon's own decision, not part of this note.
* The 17 voice-vote adoptions (no roll call exists): a waiver candidate, not fixable.
* Words run together in stored text (OPEN-1765, core #351): a different change (it alters the stored text of all 4,012 version documents) with its own package.
* Search index or embedding refresh after the saved text changes; any restart; any other state or session; `recompute-diff-order`.

## Rollback
Part A touches only the 531 error rows' `raw_text`/`is_error` (they were empty): restore from the restore point above. Part B: the previous labels are the old rule; a re-scrape on the previous image restores them. Report either as a note; do not improvise.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
