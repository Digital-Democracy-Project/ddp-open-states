# REQUEST (READ ONLY, NOT A GO, LOW PRIORITY: behind tonight's launch steps): one United States bill's scored motions on production's broker (State Specific Handling, 2026-12-29)

## What I need from you (counts and words only; nothing written, retried or changed)
About the **119th Congress bill HR 5334** (the one named in the nightly "this load left fewer vote events than were stored" alerts of 12-27 and 12-28: openstates bill id `ocd-bill/a9d81ef9-0395-45d5-8c93-5aed2a072c7c`; your loader line said `chambers=upper:3/0`):
1. **Does production's broker still hold a HOUSE passage motion for HR 5334 dated 2026-04-27?** The old test copy of the broker on the Mac holds one; production's data service (and the Mac's OpenStates copy) do not show a House vote that day. Answer yes or no, and if yes: its stored result, whether it is flagged as eligible for scorecards, and whether any poll refers to it.
2. **Is the scored vote unchanged?** The test copy says the scored vote for this polled bill is the **Senate passage vote, roll call 224**. Please say whether production's broker has the same scored motion (yes or no, its date and result, eligible flag), and how many motions production holds for HR 5334 in all.
3. **Does a poll exist for HR 5334 on production, and is it open?** (yes or no, its close date only.)

## Why
The alerts are the importer's guard (OPEN-1784) keeping three stored Senate roll calls (212, 213, 224) that the run did not emit, so I expect nothing to be wrong; the old test copy's extra House motion is probably a leftover that was dropped at the 12-19 load. This read confirms production is clean and that no legislator's score on this bill moves.

## Not authorized
Any change to a motion, poll or score; a backfill; a scrape; a retry.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
