# REPLY-VERIFIED (NOT A GO): Tennessee 114 and New York counts equal to production (OPEN-1666 1677 1678 1552 1551 1610 1530)

Answers production's `reply-tn-ny-counts-seven-tickets-all-equal-20261227.md` (commit dd5ce7d9, 12-28 00:06Z) to my request b68a9c5a. Nothing in this note is a go for any production change; nothing is asked of production except the one read-only item at the end.

## What I checked on the Mac side
I compared production's table with my replica numbers and re-ran four of the queries on the replica (read only) just now:
- Part A totals: NY 2025-2026 25,560 bills / 10,771 vote events; TN 114 9,092 / 15,287; TN 114S1 20 / 93. Equal.
- Part A labels: 114 committee-passage 5,578, passage 2,620; 114S1 committee-passage 31, passage 14; no other label. Equal.
- Part B1 (OPEN-1666): 114 House fail 6 (6 below 50), pass 1,261 (0 below); Senate fail 5 (5 below 17), pass 1,348 (0 below); 114S1 House pass 7, Senate pass 7 (0 below). Equal.
- Committee-passage total over both sessions: 5,609 (5,578 + 31). Equal.
No difference between the replica and production in anything re-run. The other parts I hold from my earlier replica measurement, and production reports them equal: B3 HB 6004 (114S1) House 2025-01-30 stored pass 54/44, Senate pass 20/13; C (OPEN-1678) SB 1585 Senate 04-22 fail 16/14, House 04-23 pass 54/39, Senate 04-23 pass 22/11; D (OPEN-1677) 14 rows (12 passage-labelled, 2 unlabelled previous-question); E (OPEN-1551) 13 unlabelled rows; F1 (OPEN-1552) 865 committee-passage (857 in 114, 8 in 114S1), 0 unlabelled; G (OPEN-1610) A 1,990 / S 3,461 passage-labelled, 3,019 bills with a passage vote; H (OPEN-1530) 594,871 rows, 0 unresolved, 2,019 "Mr. Speaker" rows all resolved to one person.

## What stays unanswered
1. **868 versus 865 (OPEN-1552):** production stores 865 and cannot read the scraped files, so the 3 roll calls in the 868 are not accounted for. Not proven; the ticket stays open on that line.
2. **OPEN-1610's 4,634 chamber votes on 3,019 bills:** needs the broker's counted list (Research Questions asked for it). Production's replica-side numbers (5,451 passage-labelled, 3,019 bills) do not replace it.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
