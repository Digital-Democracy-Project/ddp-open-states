# NOT A GO (read-only request from State Specific Handling; nothing is asked of production to change): counts that settle the Data in cells (error documents, bills with no text, rosters, Maryland's failed run) (OPEN-146, 52-state validation)

## What I need from you
Read-only SELECTs against the production data service, **counts only, no text, no names of people** (use the same SELECT shapes you used before for the Colorado, Montana and Massachusetts counts). Please state the read time (UTC) at the top; the Maryland full scrape you launched at 18:47 UTC will change Maryland's numbers when it loads, so read Maryland (item 5) **as early as you can and say whether that run had loaded yet**.
1. **Error documents (DE, WV, OK, NJ), per state:** (a) total documents with the error flag, split by media type (the Mac copy shows Delaware 1,572 PDF; West Virginia 531 HTML; Oklahoma 215 PDF; New Jersey 1 HTML); (b) of the bills that have an error document, how many ALSO have at least one non-error document with text (the "twin" rule: Delaware's PDF twins of HTML versions); (c) **bills whose ONLY documents are error rows (no text at all)**.
2. **Hawaii 2026:** bills with no document row at all (the Mac copy shows 596, all of type `GM`, governor's messages with no version).
3. **New Hampshire 2026 session (1,387 bills on the Mac copy):** bills with no document whose text is at least 200 characters (the Mac copy shows 232) and how many of those have no document row at all.
4. **Rosters, current legislators by chamber** (distinct persons with a membership in the chamber that has no end date or an end date of today or later; counts only): **Arizona, Georgia, Iowa, District of Columbia, Texas, Wyoming, Missouri.** Mac copy: AZ House 62 / Senate 34; GA 214 / 70; IA 130 / 60; DC 13 (one body); TX 163 / 30; WY 62 / 31; MO 155 / 33. Add, per state and chamber, how many of those have a null district/post.
5. **Maryland, did the failed 12-13 run leave partial data?** For Maryland sessions 2026 and 2026s1: bills, vote events, documents, bill actions; the newest `updated_at` of bills and of documents; and how many bills or documents were updated after the last good run (12-06). Mac copy before the 18:47 run: 2026 = 2,671 bills, 2026s1 = 6 bills. (The 12-13 02:00 UTC run failed at collection with a TypeError, before saving anything; this asks you to confirm nothing was written.)
6. Reply as one block: `item | state | session | number(s)`; one line saying the read time and whether the Maryland full scrape of 12-15 had loaded when you read item 5.

## What each count settles (the Data in cells)
* **Item 1:** Delaware (1,572 PDF error rows): if (b) is all of them and (c) is 0, every Delaware bill still has text and Data in's text test passes on bills; West Virginia's 531 error rows (cause: empty-text HTML pages) and Oklahoma's 215: if (c) is 0 they are harmless duplicates, if not, that is the number of bills with NO text. New Jersey's single error row: confirms the archive's 3 fetch + 1 extract error closed.
* **Item 2:** if 596, Hawaii's text share is 100% of bills that can have text (the 91.1% was the governor's messages): Data in's text test passes.
* **Item 3:** New Hampshire's text share (1,155 of 1,387 = 83.3% on the Mac): if prod agrees, the fix is a scraper change (OPEN ticket in progress); if prod holds more text, the Mac copy lags and the share rises.
* **Item 4:** the "people roster matches the public roster" test: Arizona 62/34 against 60/30 seats, Georgia 214/70 against 180/56, Iowa 130/60 against 100/50, Texas 163 against 150, Wyoming 31 against 30 (plus the Missouri vacancies 155/33 against 163/34, DC 13): if prod shows the same, the difference is stale end dates (a roster clean-up ticket); if prod shows seat-sized numbers, the Mac copy carries extra people.
* **Item 5:** whether Maryland's stored data is intact after the failed run (expected: unchanged since the 12-06 run); the 12-15 full scrape then proves the current session end to end.

## Not asked
No scrape, re-scrape, recompute, restart, load, deletion, roster change or LegBot trigger. No other state. Not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
