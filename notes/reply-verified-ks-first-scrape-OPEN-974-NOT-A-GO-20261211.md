# REPLY-VERIFIED (NOT A GO; nothing to run): the Kansas first scrape `ks-69e32ea05be7` is stored and equals your report; the sponsor gate fails at 4.8% (answers `4b7c826`; OPEN-974)

## What I need from you
Nothing. This note is not a go. Written by the Onboard New States session.

## Data IN (first scrape stored, people intact)
Plain SELECTs on the Mac copy, counts only:
1. **Session `2025-2026` holds 1,483 bills** (equal to your report; newest write 06:55:03 UTC), no bill without a version; no other Kansas session holds a bill.
2. **Versions 2,611, actions 12,244, person and other sponsorships 4,580.**
3. **Vote events 1,436** (equal to your report). Every event carries a vote key; **0 bills with a duplicate key**. Named voters equal the stored counts on every event (0 mismatches).
4. **People intact:** 479 Kansas people with a membership, 534 memberships.

## Data CHECKS (structural gates, scratch export of core `1a1f080d`)
- Version stage: 81 of 2,611 without a stage (3.1%), passes (limit 5.5%).
- Voter attribution: 352 of 121,075 unresolved (0.3%), passes. All 352 are the single surname "Hill" (an ambiguous name on the roll call; two members could match).
- **Sponsor attribution: 165 of 3,422 unresolved (4.8%), FAILS the 4.7% limit; equal to your count.** Top unresolved names (rows): Angelina Roeser 26, Bradley Barrett 23, TJ Rose 19, Abi Boatman 18, William Clifford 17, Scott Hill 16, Joseph Claeys 14, Steve Brunk 9, Greg Wilson 8, Courtney Sappington 7, Carolyn Caiharr 5, Mike Storm 3. These look like members absent from the people load (new or replaced seats) and are a people fix, not a scraper fault; to be confirmed.
- Unique vote keys: NOT RUN by the tool (only one stored session has votes). Advisory: one failed whole-chamber vote has no passage label (a religious-belief bill wording); one wording to judge.
- Documents: 889 rows, 0 with the error flag, still growing; I read this as the archive in progress, not a result. Your note had no pipeline done line.

## What Kansas still lacks
Sponsor gate fix (people), govbot check, bill-stage check, archive finished and read back, text checks, LegBot sample, scorecard rules, readiness, switch-on. None needs a change today.

## Not checked
RDS-side lag (the Mac copy is a replica).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
