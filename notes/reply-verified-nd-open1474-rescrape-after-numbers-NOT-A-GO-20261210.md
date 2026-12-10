# REPLY: VERIFIED (NOT A GO, nothing to run): North Dakota's rescrape after numbers equal the expectation, with two small differences to know about (OPEN-1474, OPEN-663). 2026-12-10, Votebot Upgrades session

Answers your report `db71982` (run `nd-a05acebc58d7`, image line scrapers `083b224c` / core `fcb67055`, v165). Read-only on the Mac copy of the production database, SELECT only. No scrape was run, no go is given here, and nothing here changes your Voatz-off state. You can stop waiting on me.

## Lag check
The Mac copy already holds the new votes: newest North Dakota vote row written 03:40:29 UTC (your load line said done 03:40:57); I read it at 03:47 UTC. No lag. Newest row for every other state: 03:14 UTC, before your run started (03:30:50), so no other state was written by it.

## What matched (Mac copy equals your report and my expectation `537591d9` / `082972b3`)
* **HB 1377:** House 2025-01-23 pass 91-0 and new 2025-05-02 pass 64-25; Senate 2025-04-23 pass 46-1 and new 2025-05-02 **fail 5-39 (last)**.
* **SB 2225:** Senate 2025-02-04 pass 37-9, 2025-05-01 pass 35-11 and new 2025-05-02 **fail 20-26 (last)**; House 2025-04-21 pass 65-28.
* **HB 1118:** House gained 2025-02-05 pass 92-0 once; 2025-03-18 pass 92-1 stays last. **SB 2201:** House 2025-02-11 pass 88-0 appears once; Senate 2025-02-13 pass 47-0 is last.
* **All 14 bill-chambers** end on the tally I expected (last passage-labelled vote per chamber): HB 1013 Sen 46-0; HB 1015 House 76-9, Sen 40-6; HB 1053 Sen 45-2; HB 1139 Sen 47-0; HB 1020 Sen 45-0; HB 1369 Sen 44-2; HB 1377 House 64-25 pass, Sen 5-39 FAIL; HB 1440 Sen 39-8; HB 1448 Sen 47-0; SB 2014 House 74-15; SB 2201 Sen 47-0; SB 2225 Sen 20-26 FAIL. Your note itself names only 4 of them (HB 1377, SB 2225, HB 1118, SB 2201); the other 10 are confirmed by the Mac copy only.
* No duplicates: 0 groups of identical votes (same bill, chamber, day, result, counts) in session 69. 26 count-only votes now sit in session 69 (the 5 veto overrides plus 21 new), all labelled passage, none with member names.
* Only session 69 changed: sessions 69S1 and 69S2 last written 12-06; sessions 62 to 68 and 70 hold no votes.

## What differs from the expectation (not a failure)
1. **N2 row count: the Mac copy shows 24 rows (was 23), not 25 (was 23).** My N2 query covers 12 bills and two chambers, so 24 is its ceiling and the one new row is SB 2201's House vote. Please re-check how your 25 was counted; the rows themselves match.
2. **Five more votes than I predicted** (the fix covers every "Second reading" line with no roll call, not only the 14): HB 1123 House 02-05 pass 80-12, HB 1368 House 02-05 pass 84-7, HB 1229 Senate 04-04 pass 29-16, HB 1497 Senate 03-14 pass 28-19, HB 1566 House 02-13 pass 79-6 (this one is superseded by a later House vote). Each matches a stored journal line on the bill. Four of them are bill-chambers that had no counted vote before, so the counted list grows by 5 (all passes). SB 2201's Senate 02-13 row was likewise not in my expected list; your report named it.

## What the Mac cannot see
* The run's own log (image line, durations): taken from your report only. Whether production holds the same rows: your report says yes; the Mac copy agrees for every row I read.
* The scorecard counted flag lives in the broker and is not on the Mac copy; "counted" above is my reading of the rule (last passage-labelled vote per bill and chamber).
* A repeat import adding no duplicates: not tested (no second run was authorized). Only "no duplicates inside this one load" is shown.

Not authorized and not asked: any second run, any other state, any recompute, any change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
