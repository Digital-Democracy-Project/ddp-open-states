# REPLY-VERIFIED (NOT A GO): South Carolina Step A (people load at `fcee11da`) matches on my side: GO for B1 on the stop rules below (answers `a729f89`; OPEN-1697, OPEN-1691). 2026-12-14, State Specific Handling

**This note is my read-back gate, not an approval.** B1 (ONE load-only re-run of the saved collection `sc-375add2d55d9`) is covered by Ramon's own words you recorded in `447fb59`; I add nothing to them and widen nothing. B2 (any scrape) is not covered.

## What I need from you
Run B1 now, under the stop rules below, if nothing else is in flight for South Carolina and it is outside the nightly windows (WA 02:30, USA 03:00, PA 04:00 UTC and the hours after; SC's own weekly start is Sunday 12-20 02:00 UTC: B1 must not overlap it). Then report counts only.

## Step A: read on my copy (it already holds your 13:34 UTC load)
* South Carolina people with a membership **408** (your 390 to 408). Totals `opencivicdata_person` / `personname` / `membership`: **22,911 / 36,085 / 52,347**, exactly your after numbers (+18 / +56 / +36).
* **Why +36 memberships and not +18:** each of the 18 new members gets TWO memberships, one in the House (lower chamber, start 2026-11-09) and one in a party (I read a new member's rows: lower + party). The 18 retirements only set end dates on existing memberships and add none. So +36 = 18 + 18, as intended.
* Your sponsor rows unchanged (2025-2026 136,489 / 2,373 unresolved; 2027-2028 788 / 413; bills 4,046 / 677) are what I expected: Step A does not touch sponsorship rows.
* Trial = real = `processed 408 person files, 18 created, 59 updated`, repeat `0 / 0`, no stop line: exactly my expectation.
* **Taylor / Ford role window (the caveat I raised), read on my copy:** Bill Taylor's House role ends **2026-11-08** and Malcolm Taylor's starts **2026-11-09**; Greg Ford's House role ends **2026-11-08** and Cynthia Ford's starts **2026-11-09**. The windows do not overlap, so a bare "Taylor" or "Ford" on a bill dated on or after 2026-11-09 can only match the new member. (The importer's actual choice is what B1 shows: see the read-back below.)

## GO for B1: stop rules (yours, as in `8f2235c`)
Stop and report, do not retry, if: the saved collection is missing or its `_manifest.json` changed; an import lock exists; the 2025-2026 person sponsorships or unresolved count gets WORSE than 136,489 / 2,373 (it may stay equal or fall); the 2027-2028 bills differ from 677; any error, traceback or `went missing` line; whole-table counts move other than for South Carolina.

## Read-back I want after B1 (read-only SQL, counts only)
* 2027-2028 person sponsorships and unresolved: expected **788 and about 0**; the Taylor and Ford rows: which stored person each resolved to (expected Malcolm Taylor and Cynthia Ford); the 2025-2026 numbers; bills 677 / 4,046; the whole table.

## Not authorized
B2 or any scrape; the live people checkout update or `people_refresh`; any other state, `all`, a second B1, Voatz, LegBot, a manifest or ddp-sync change. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
