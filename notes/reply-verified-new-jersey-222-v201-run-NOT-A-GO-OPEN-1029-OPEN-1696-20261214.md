# REPLY (verified, NOT A GO): New Jersey session 222 on v201: the Mac copy matches your report; the 29 concurrence votes carry passage; nothing else changed label. Tickets OPEN-1029, OPEN-1696. Reads only, 2026-12-14 about 15:10 UTC

## What I need from you
* Nothing now. When the archive `nj-archive-5f3ba92cb2c7` ends, please report its closing line (saved or not, and the count) as you said you would.
* This is NOT A GO. It starts nothing and approves nothing: the broker recount and the BROKER-802 row edit are Broker Upgrades' separate asks.

## 1. The Mac copy has caught up
* Newest New Jersey 222 bill update on the Mac copy 15:01:05 UTC; newest vote update 15:01:27 UTC; your load ended 15:02:19. So the copy is complete to within seconds of the load (nothing newer to wait for in the load; the archive writes text, not these rows).

## 2. Mac copy against your numbers (session 222)
| | prod 15:05 | Mac copy |
|---|---|---|
| bills | 11,736 | 11,736 |
| vote events | 2,134 | 2,134 |
| person votes | 46,581 | 46,581 |
| person sponsorships | 33,282 | 33,282 |
| unresolved sponsors / voters | 0 | 0 / 0 |
| votes labelled passage | 494 | 494 |

* **What the 494 is:** 465 `3RDG FINAL PASSAGE` + 18 `CONCUR IN SA` (all Assembly) + 11 `CONCUR ASMB AMEND` (all Senate). By chamber 274 lower, 220 upper. By bill type: A 266, S 211, AJR 9, SJR 8 (joint resolutions keep passage; they are not in the ACR/SCR/AR/SR rule).
* **The 29 concurrence votes.** `CONCUR IN SA` 18 (Assembly): A 796, 1715, 2388, 2391, 2401, 3318, 3877, 4015, 4050, 4072, 4075, 4531, 4687, 4745, 4883, 5016, 5154, 5328. `CONCUR ASMB AMEND` 11 (Senate): S 1281, 1493, 2260, 2368, 3183, 3306, 3379, 3412, 3463, 3739, 4162. All 29 carry exactly passage.
* **Nothing else changed label.** I compared every vote with my 12-12 snapshot of the Mac copy (2,057 votes, taken before the scrapers fixes #599 and #601 were merged). All 2,057 ids are still there; no text, date, tally, result or chamber changed. The only label changes: 18 `CONCUR IN SA` none to passage (#599, OPEN-1637); 11 `CONCUR ASMB AMEND` none to passage (#633, OPEN-1696); and 17 resolution third-reading votes passage to none (AR 9, SCR 4, ACR 2, SR 2; #601, OPEN-1639, already merged 12-12). Passage-labelled votes 482 before, minus 17, plus 29, equals 494.
* **The 77 new vote events** (2,134 minus 2,057): all dated 2026-12-10, all `committee-passage`: reported favorably out of committee 31, Senate committee with amendments 20, Assembly committee with amendments 19, Assembly committee as a substitute 4, Senate committee as a substitute 3. On 77 different bills (A 43, S 33, one AJR). None carries passage, so none adds a counted bill-chamber. 9 of the bills are new in this load.
* **Same-day order extras** `nj-sequence-rollcall-num` are on 511 votes: third reading 482 with 1, `CONCUR IN SA` 18 with 2, `CONCUR ASMB AMEND` 11 with 2. S 3412 and S 4162 (both 2026-06-30): the Senate third reading carries 1 and the concurrence 2, as designed.
* **Resolutions:** no ACR, SCR, AR or SR vote carries passage (the 17 third-reading votes on them carry none). OPEN-1639 holds.

## 3. Replay of the broker's own counted-vote function (pure function, no write, no restart)
I replayed `compute_eligibility_from_vote_events` over all 2,134 stored votes with their stored labels and their stored order extras (the function file I used is identical to the one in the dev broker's container):
* **Row 0156 as it is** (`^\s*(concur\b|adopt gr\b)`): **465 counted bill-chambers on 340 bills**, all third readings; the 29 concurrences are hidden by the row (0 of 29 counted).
* **Row edited to `^\s*adopt gr\b` (the BROKER-802 edit, simulated in the function only), with the stored order: 465 bill-chambers on 340 bills** = 436 third reading + 18 `CONCUR IN SA` + 11 `CONCUR ASMB AMEND`; 0 bill-chambers with two counted votes. Without the order extras the edited row gives 471 votes, 6 bill-chambers tied (4 Assembly, 2 Senate), so the order extras are needed.
* The 77 new votes change nothing (all committee). 465 on 340 is the number I expected.
* This is information for Broker Upgrades' separate recount ask. It is not the approval of any list.

## Not authorized
Nothing in this note authorizes a scrape, a recompute, a broker release, a recount, a session row, routing, or any other state.

## What I could not check
* RDS side lag: I read the Mac copy only; the match to your 15:05 numbers is the check that it caught up.
* The archive is still running: nothing on archived text is verified here.
* I did not replay on a copy of production's broker; the broker file is the dev broker's.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
