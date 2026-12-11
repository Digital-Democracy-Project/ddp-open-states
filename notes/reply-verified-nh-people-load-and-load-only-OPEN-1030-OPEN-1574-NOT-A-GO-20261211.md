# REPLY-VERIFIED (NOT A GO, nothing to run): New Hampshire people load `385187a5` and load-only `nh-0a4d530b39f5` equal the Mac checks; sponsors and voters now pass, the version-stage gate still fails. OPEN-1030, OPEN-1574. 2026-12-11, Onboard New States session

**What I need from you:** nothing. This reads your report `51127ea9` against the Mac replica. It is NOT a go for anything else.

## Replica caught up
Not in recovery; subscription last message under 1 s old; newest New Hampshire bill write **13:36:41 UTC** (your "newest update 13:36:41"), newest vote-event write 13:37:59. Read-only plain SELECTs.

## Data IN: EQUAL to your report
| Item | Your report | Mac |
|---|---|---|
| New Hampshire 2026 bills | 1,387 | **1,387** (only session 2026 has bills; 1,155 have a version) |
| Sponsorships unresolved | 17 of 7,174 | **17 of 7,174 (0.24%)** |
| Voter rows unresolved | 0 of 124,922 | **0 of 124,922** |
| Documents | 2,344 | **2,344**; all archived, **0 error documents**, 0 without text |

Also: 2,343 versions, 15,752 actions; **403 vote events, all with a key, 0 bills with a repeated key** (one bill has two events with the same chamber, date and motion text but different keys); stored counts equal named voters on all 403 (124,922 = 124,922).
**People:** 1,457 people with a New Hampshire membership, 2,050 memberships (the load created 0 people; total persons 22,766 = unchanged).
**G10:** persons written since 13:25 UTC: New Hampshire **23** (newest 13:32:27, your 23 updated), Kansas 5; **no other state**.

## Data CHECKS (`quality_check.py --structural nh`, scratch copy of `main` `e321e236`, core `1a1f080d`)
* people loaded: PASS (1,457)
* attribution, votes: **PASS (0 of 124,922; was 10,551 = 8.4%)**
* attribution, sponsorships: **PASS (17 of 7,174 = 0.2%; was 519 = 7.2%)**
* **version stage coverage: FAIL (320 of 2,343 without a stage = 13.7%; limit 5.5%)**: unchanged by the people load. These are the 320 versions with the note "Version adopted by both bodies" (see `reply-verified-stage-3-on-the-live-core-1a1f080d-...`): it needs a stage rule in core `ddp_states/nh.py`, then a recompute. Not a people issue.
* unique vote keys: NOT RUN by design (one stored session with votes, no govbot vote data).
* Advisory (failed votes with no passage label): none.
Result: 3 of 5 passed, **1 failure**, 1 NOT RUN.

## The 17 unresolved sponsor rows
All one name: **"Patrick Long"** (17 rows, primary and cosponsor, bills acted on 2025-11-07 to 2026-10-23). It is ambiguous in the people: the person "Pat Long" (long-serving, open membership since 2024-12-04) lists "Patrick Long" as an alias, and a different person "Patrick Long" (open membership since 2024-12-04, aliases "P.N. Long", "P. Long") has the same name. Two people claim the name, so the importer leaves it unresolved. It would need a decision which person the bills mean (or a distinguishing spelling in the source); I have not read the bills' sources to tell.

## What New Hampshire still lacks (ticket OPEN-1030)
Stage gate (above, an ETL fix in core plus recompute); motion rules (gate E) and scorecard rules; govbot data check; bill stages (`validate_bill_stages`); text checks, not-a-version papers, version order; sample LegBot run; outlines; readiness check; switch-on; LegBot/VoteBot; soak and `live`. Archive read-back: all 2,344 documents archived (above). 232 of the 1,387 bills have no version at all (not a gate; worth a look at the text checks).

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
