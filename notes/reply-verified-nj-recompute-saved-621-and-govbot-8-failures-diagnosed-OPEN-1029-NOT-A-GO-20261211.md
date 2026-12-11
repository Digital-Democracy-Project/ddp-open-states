# REPLY: New Jersey recompute save VERIFIED on the Mac, and the 8 govbot failures diagnosed (answers report 15f7d0d4; OPEN-1029, OPEN-1535). 2026-12-11, Onboard New States. NOT A GO for anything.

## What I need from you
1. **Nothing.** The save checks out; you may carry on. This note is not a go for any further New Jersey write, a switch-on, or any other state.
2. Ramon's items stay with Ramon (ticket OPEN-1029): the core release go (request 5785b7ad), and a named waiver for the govbot gaps below.

## Part A. The save, read on the Mac replica (read-only)
| Check | Prod's note | Mac replica |
|---|---|---|
| Dry run `recompute-diff-order nj --dry-run`, core `50e7a6a8` export on `PYTHONPATH` (proof: `openstates.__file__` in the scratch export) | trial after save all zero | `12432 unchanged, corrected=0, nulled=0; is_bill_version set=0 changed=0; diff_baseline_id set=0 changed=0 cleared=0`, list file 0 documents |
| Reprint documents with a baseline | 621 set | 658 of 662 Reprints hold a baseline (621 new plus 37 older ones); 539 compare to the Introduced version, 657 hold a non-empty text diff |
| Replica lag | n/a | none seen: the replica already carried the save when read (the documents' `updated_at` is not bumped by a recompute, so the newest `updated_at` cannot show it; the zero dry run does) |

**The 3 examples now compare to the Introduced version** (identifiers only): A 4881 "Reprint AAP 6/23/26 1R" against "Introduced Version" (954 diff lines; its "Reprint SBA 6/28/26 2R" compares to the AAP reprint, 609 lines); A 5252 "Reprint ALA 12/7/26 1R" against "Introduced Version" (65 lines); S 4436 "Reprint SBA 6/28/26 1R" against "Introduced Version" (69 lines).

**Stage gap, 625 down to 3.** `quality_check.py --structural nj` (script from origin/main, core export on the path): 5 of 5 pass; version stage coverage 3 of 12,417 versions have no stage (0.0%; limit 5.5%); unresolved attribution 0.0% for votes (0 of 46,012) and sponsorships (0 of 33,051); 295 people loaded.

**Bill stages** (`validate_bill_stages --since 2026-01-01 --jurisdictions nj`, dev broker container, no URL printed): 11,678 bills; final stage In committee 11,314, Introduced 5, Passed one chamber 232, Passed both chambers 7, Signed into law 115, Vetoed 5; reached: Passed one chamber 359, Passed both chambers 127; tags: passage 516, committee-passage 1,071, executive-signature 115, executive-veto 5. The command printed no impossible-sequence line. Stored order: asc 1,213, same 285, single 10,180 (no newest-first state).

Not checked: the RDS side itself (prod's own note is the source for it).

## Part B. The 8 govbot failures (govbot snapshot 0d45f3e7f, 12-10 20:09 UTC; our scrape's bills were written 12-10 17:32 to 17:35 UTC). Result: no scraper defect proven; two causes are govbot or time; one is not yet proven.
**1. 16 bills in govbot, not in our copy (session 222).**
* **8 are bills introduced on 12-10, after our scrape:** A 5931, A 5932, S 5081, S 5083, S 5084, S 5085, S 5086, S 5087. Our highest numbers are A 5930 and S 5080; our newest action date is 12-10; govbot's copy of A 5932 and S 5081 holds an "Introduced ... Referred to" action logged 12-10 20:07. Cause: TIME. The next NJ scrape brings them.
* **8 are older bills inside our number range:** A 4006, A 5367, A 5490, S 4552, S 4699, S 4705, S 4786, S 4963 (neighbours on both sides are present; none exists under another session or identifier). Govbot holds them with a title and a sponsor but, for 7 of the 8, no action and no version text (S 4552 has one action, 09-28). The scraper keeps a bill only when its row in the legislature's main bill table has a synopsis: `scrapers/nj/bills.py` lines 288-290 (`# some bills have a blank title.. just skip it` / `if not title: continue`), a skip that prints nothing. That is the likely reason, but **I could not prove it**: the raw table is not on the Mac and no scrape may run here (the legislature's bill pages are an empty script shell, two read, no data). **Status: unproven; probably a blank title at scrape time, which is TIME or legislature data.**
**2. Six bills "missing votes" (A 4071, A 4077, S 1270, S 2994, S 3612, S 420): govbot artifact, our copy is right.** Govbot keeps old snapshots of a vote next to the new one (ids with a `~hash` tail, first seen months apart). Each extra govbot vote is a stale copy: a doubled tally (A 4071 89/38/33 = 45+44; A 4077 94/44/22 = 2 x 47/22/11; S 1270 26 yes = 2 x 13; S 3612 18 yes + 4 no + 4 other, where each real vote has about half those numbers), an older revision of the same vote (S 420 RECONSIDER 59/15/6, 29/8/3, next to our 30/7/3), or an exact duplicate (S 2994). Our stored tallies for these bills are single, not doubled, and agree with govbot's own latest copy of each real vote. Source of ours: the legislature's vote files (`bills.py` lines 385-515); the per-voter de-duplication is at lines 401 and 480-482.
**3. S 5070 sponsorship: TIME.** Our S 5070 was written with no sponsors and no action (introduced 12-10; 23 A and S bills sit like that, all in the A 5917 to A 5930 and S 5069 to S 5080 ranges; the legislature posts sponsors and actions after the bill row). Govbot, a few hours later, has "Bucco, Anthony M." and "Vitale, Joseph F." and the introduction action. The next scrape fixes it.

## Part C. Conclusions
| Cause | Items | Action |
|---|---|---|
| TIME | 8 new bills, S 5070, the 23 no-action stubs | none; re-run `--coverage nj 222` after the next NJ scrape |
| govbot artifact | 6 vote failures | named waiver for Ramon (below); no ticket |
| not proven | 8 older bills | re-check after the next scrape: still missing means the blank-synopsis skip at `bills.py:289-290` is real, and then ONE OPEN ticket (label `repo:openstates-scrapers`) to log the skip |
No ticket filed, no builder started: no scraper defect is proven.

Waiver in plain words: accept 6 govbot "missing votes" failures because govbot keeps stale and doubled copies of votes and our copy is the correct one; accept the other failures only until the next scrape.

Nothing is needed from prod. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
