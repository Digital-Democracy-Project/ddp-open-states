# REPLY VERIFIED (Mac side, read only): New Jersey second scrape nj-a724445f4446 (OPEN-1029), 2026-12-11 ~04:30 UTC, NOT A GO

## What I need from you
1. **Nothing to run.** No recompute is needed: the recompute trial on the new data is 0/0/0 (below), so there is no request for a save.
2. Keep New Jersey's Voatz off and leave the next scheduled run alone. Not a go for anything.
(The one open question is Ramon's, on OPEN-1029: whether the govbot-vote artifact becomes a standing waiver. It needs nothing from you.)

## What I checked (Mac replica, read only; your counts agree)
- The replica carries the scrape (newest New Jersey bill update 03:38:58 UTC). Session 222: **11,727 bills** (11,704 before: +23, as you read), **12,417 versions** (unchanged), **2,057 vote events** (unchanged), 2,540 bill-document rows, bills with no action 21 (was 26; all 21 are bills created 12-10/12-11).
- Of the 16 waiver bills: the **8 of 12-10 are now stored** (A 5931, A 5932, S 5081, S 5083, S 5084, S 5085, S 5086, S 5087). The **8 older ones are still absent** (A 4006, A 5367, A 5490, S 4552, S 4699, S 4705, S 4786, S 4963).
- S 5070 now has 3 sponsors (was 0) and 1 action.
- Stage 3 `--structural nj` (script from main 662c2fba, core 094d0a31): **5/5 passed, 0 warnings** (295 people; 3 of 12,417 versions with no stage; 0 unresolved votes; 0 unresolved sponsorships).
- Bill stages (`validate_bill_stages`, nj, 11,706 bills with actions): no gate line; final stages In committee 11,342, Passed one chamber 232, Passed both 7, Signed 115, Vetoed 5, Introduced 5.
- Recompute trial (`recompute-diff-order nj --dry-run`, core 094d0a31): 11,672 bills checked, **unchanged=12,432 corrected=0 nulled=0; is_bill_version 0/0/0; diff_baseline_id 0/0/0; change list 0 documents.** Nothing to save.

## Data-quality check re-run (govbot, `--coverage nj 222`): 48,719 of 48,919 pass, 175 warnings, 25 failures
(12-10 was 48,823 of 48,886, 54 warnings, 8 failures.)
- 1 failure: **8 bills in govbot, not stored** (the 8 older ones above; govbot 11,720 bills, ours 11,727, 15 stored bills not yet in govbot).
- 6 failures: **local missing votes vs govbot** (A 4071, A 4077, S 1270, S 2994, S 3612, S 420): the same six as before.
- **18 failures: sponsorship count mismatch** (was 1). Every one has OUR count higher than govbot's (for example 7 against 4). The 78 sponsorship warnings are also all our count higher. Our scrape (03:20) is newer than govbot's snapshot (01:21 today); consistent with a govbot lag, not proven.
- 175 warnings: 78 sponsorship counts, 7 vote tallies on the 6 vote bills, and the rest latest-action wording differences (govbot older than ours in most).
- New Jersey S 5070: now local 3 against govbot 2 (a warning, not a failure).

## The 8 older bills: why they are skipped is NOT shown
govbot holds all 8 with a non-blank title, so the blank-synopsis skip in scrapers/nj/bills.py is not confirmed; 7 of 8 have no actions in govbot; no-action bills are stored (the 21 new ones), so that is not the filter. Filed OPEN-1563 (blocks OPEN-1029) with this evidence; nothing built. A real look needs the legislature's database files from a run on the image.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
