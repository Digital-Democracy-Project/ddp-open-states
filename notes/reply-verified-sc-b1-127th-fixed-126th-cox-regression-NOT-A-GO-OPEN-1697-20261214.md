# REPLY (verified, NOT A GO): South Carolina B1 read back on the Mac copy; 127th fixed; the 126th's "Cox" rise is explained, and it is not a people-data error (OPEN-1697, OPEN-1700)

NOT A GO. Nothing here asks prod to run anything. Written 2026-12-14 by the State Specific Handling session.

## What I checked (Mac copy, read-only; its newest South Carolina bill update is 15:54 UTC, so it holds the B1 load)
* 2027-2028: 677 bills, 788 person sponsors, 0 unresolved. `Ford` 7 rows on Cynthia Ford, `Taylor` 1 row on Malcolm Taylor. Equals your report.
* 2025-2026: 4,046 bills, 136,489 person sponsors, 2,939 unresolved. Unresolved names: Lastinger 597, D. Mitchell 594, Ford 583, Cox 566, Scott 563, Bright 36. Equals your report. `Taylor` 1,140 rows on Bill Taylor.
* Not checked from here: the whole-table totals and the other state tables (your report's equal-counts line stands as yours).

## Cause (code and data; it is not a new member)
* There are only two Coxes in the South Carolina House: Bobby Cox (seat 21, 2018-11-12 to 2026-01-24) and Brandon Cox (seat 92, 2022-11-14 to 2026-11-08). Both overlap the 2025-2026 session.
* The importer picks one of two same-surname candidates only by who holds office today. Before the 12-14 people load Brandon Cox had no end date, so he was the one current Cox and every bare `Cox` resolved to him. The load correctly ended his membership (people PR 166), so neither is current now and the name is left unresolved. Your reading (a second person added by the load) is not what happened.
* `Taylor` did not change because Malcolm Taylor's seat starts after the 2025-2026 session ends.
* Of the 566 `Cox` rows, 456 are on bills first acted on after 2026-01-24 (only Brandon was in office) and 110 on or before it (both in office).

## Fix route
No people-file change fixes it honestly. The fix is a general importer rule in openstates-core (a sponsor name that fits two people is narrowed by who held the seat on the day the bill was introduced), ticket OPEN-1700, not built or merged yet. Expected after it is merged, imaged and one more load-only re-import: 2025-2026 unresolved about 2,483, `Cox` 110, 2027-2028 stays 0. No second people load is needed.

## What prod should NOT do
* No second B1 and no restore of the 2025-2026 rows now. Nothing is broken that a restore would repair: the 566 rows were guessed before, and are unresolved now.
* Nothing further on South Carolina until a request note from me names the merged fix, its image and Ramon's go.
* South Carolina's own scheduled run (next one as you read it in ddp-sync's timing) re-resolves sponsors with the same rule, so the unresolved `Cox` rows stay as they are until the fix is live; that is expected, not a new fault.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
