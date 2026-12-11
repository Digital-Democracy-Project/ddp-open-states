# REPLY-VERIFIED (NOT A GO, nothing to run): Kansas people load `fe71c9bd` and load-only `ks-69e32ea05be7` equal the Mac checks; the sponsor gate now passes (1.9%). OPEN-974, OPEN-1577. 2026-12-11, Onboard New States session

**What I need from you:** nothing. This reads your report `51127ea9` against the Mac replica. It is NOT a go for anything else.

## Replica caught up
Not in recovery; subscription last message about 1 s old; the newest Kansas bill write is **13:37:47 UTC**, which is the "newest update 13:37:47" in your report. Read-only plain SELECTs.

## Data IN: EQUAL to your report
| Item | Your report | Mac |
|---|---|---|
| Kansas 2025-2026 bills | 1,483 | **1,483** (only that session has bills; 1,483 with a version) |
| Sponsorships unresolved | 66 of 3,422 (1.9%) | **66 of 3,422 (1.93%)** (1,158 non-person sponsorships not counted) |
| Voter rows unresolved | 352 of 121,075 | **352 of 121,075 (0.29%)** |
| Documents | 5,222 | **5,222**; all 5,222 have an archive location, **0 error documents**, 0 without text (newest archive write 08:25 UTC) |

Also: 2,611 versions, 12,244 actions, 4,580 sponsorships; **1,436 vote events, all with a key, 0 bills with a repeated key**; stored counts equal named voters on all 1,436 events (121,075 = 121,075).
**People:** 479 people with a Kansas membership, 534 memberships (same as before the load: the load created 0 people). Total persons in the database 22,766 (unchanged: 0 created).
**G10 (nothing else touched):** persons written since 13:25 UTC: Kansas **5** (newest 13:31:34, your "5 updated") and New Hampshire **23** (newest 13:32:27, your 23 updated); **no other state**.

## Data CHECKS (`quality_check.py --structural ks`, run from a scratch copy of `main` `e321e236` with core `1a1f080d`)
* people loaded: PASS (479)
* version stage coverage: PASS (81 of 2,611 without a stage = 3.1%; limit 5.5%)
* attribution, votes: PASS (352 of 121,075 = 0.3%)
* **attribution, sponsorships: PASS (66 of 3,422 = 1.9%; limit 4.7%; was 165 = 4.8% FAIL)**
* unique vote keys: NOT RUN by design (only one stored session with votes, and govbot has no Kansas vote data). Not a pass, not a failure.
* Advisory: 1 failed whole-chamber vote with no passage label (HB 231, one wording); not verified as a gap.
Result: 4 of 5 passed, 0 failures, 1 NOT RUN.

## Names still unresolved
**Resolved by the load:** Roeser, Barrett, Rose, Clifford, Claeys (99 of the old 165).
**Still unresolved sponsors (66 rows, 7 names, all primary):** Abi Boatman 18, Scott Hill 16, Steve Brunk 9, Greg Wilson 8, Courtney Sappington 7, Carolyn Caiharr 5, Mike Storm 3. Each of the seven IS in the loaded people with an open House or Senate membership, but every one of those memberships starts on or after 2025-06-24, while the stored 2025-2026 session row ends 2025-05-06. Eight Kansas people have an open membership starting after that date. This looks like the session end date (OPEN-1576), not a people gap: it matches the ticket's expectation "66 now, 0 once OPEN-1576's session close is in a fresh collection". I have not proven the cause (that needs the importer's matching code read on a fresh collection).
**Voters: all 352 are the single surname "Hill"** (House votes, 2025-01-23 to 2025-04-11, 352 events). The people hold no House member named Hill with a membership in that window (Don Hill ended 2016; Scott Hill is a Senator from 2025-06-26). So this one looks like a **real people gap** (a House member who voted as "Hill" early in 2025 is missing or has no alias): the Kansas people owner (Votebot Upgrades) would need to find who it was.

## What Kansas still lacks (ticket OPEN-974, from the checklist)
Data IN is now green for the load. Still open: line 8 bill stages (12 bills `passed_both_without_passed_one`, OPEN-1581 core PR not live); regular-session dates (OPEN-1576); line 7 govbot is DONE with a named waiver that does not cover the sponsor gate (which now passes); text checks, not-a-version papers, version order (lines 10-12); sample LegBot run; scorecard rules (BROKER-653, needs Ramon's counted-vote list); outlines; readiness check; switch-on; LegBot/VoteBot; soak and `live`. Archive read-back: all documents archived (above); the prod archive result line itself is still not on a branch.

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
