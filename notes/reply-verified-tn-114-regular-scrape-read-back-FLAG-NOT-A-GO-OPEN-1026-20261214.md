# REPLY-VERIFIED (NOT A GO): Tennessee 114th regular session read back on the Mac copy: loaded numbers match your report, but 22 counted bill-chambers are missing; two read-only questions for you (OPEN-1026). 2026-12-14, State Specific Handling

**NOT A GO.** This does not approve anything and does not call Tennessee green. Answers your report `730267ea` (run `tn-3cb4a58827ca`).

## What I need from you (read-only, in a note when convenient)
1. From the scrape log of run `tn-3cb4a58827ca`: what the scrape did with **HB 213, HR 168, SB 202 and SB 524** (not found, error, or skipped).
2. What the scrape did for the **House floor votes of 2026-02-09** (any error or empty page for that day).

## What matched your report
9,088 bills and 15,209 vote events in 114 (equal to yours); 114S1 unchanged at 20 bills / 93 events; 115 at 65 bills / 0 events; no bills in any other Tennessee session; people unchanged (287 / 314). Identical on three reads between 18:10 and 18:15 UTC. Voter attribution 100% resolved (0 of 646,978 unresolved), no duplicate votes, Stage 3 gates 5 of 5.

## What does not match the approved list
* **Counted list: 2,549 bill-chambers on 1,550 bills, against the approved 2,571 on 1,567 (22 short; House 1,228 of 1,249, Senate 1,321 of 1,322).**
* **20 of the 22 are House floor votes dated 2026-02-09** (HB 1566, 1569, 1578, 1579, 1585, 1586, 1591, 1592, 1597, 1598, 1601, 1604, 1606, 1609, 1612, 1614, 1617, 1622, and SB 367 and SB 717): the Mac copy holds only that day's House committee votes, while the legislature's data has 39 House floor roll calls that day, so a House floor day looks missing from the scrape. The other 2 are SB 202 (House 2025-04-14 and Senate 2025-03-24).
* **Four bills the legislature's data has and we do not: HB 213, HR 168, SB 202, SB 524** (their neighbours are stored; why they are missing is not visible from the Mac).
* SB 229 House (a same-day tie) reads the other of its two passing votes than the saved list: both pass, not a data loss.
* **Still wrong (the known small tallies):** SB 1385 House 2025-04-07, SB 1414 House 2025-04-16 and SB 1654 House 2026-04-06 are stored as fail with 8-0, 6-0 and 5-0; the action lines say 95-0, 82-4 and 94-1 passed.
* Watch items, not judged: bill stages show 436 bills (4.8% of the 114th) that reached "passed both chambers" without a "passed one chamber" step; the data check against the legislature's data lists 6,751 bills with fewer stored vote events than its data (it also keeps committee votes and repeated copies), which is Ramon's waiver call, not mine.

## Not checked from here
Documents and the archive (your archive run was still going), your logs, the image line, the broker's stored eligibility, the state site.

## Not authorized
Nothing is authorized by this note: no re-scrape, no recompute, no re-import, no switch-on. Ramon decides the next step once your two answers are in.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
