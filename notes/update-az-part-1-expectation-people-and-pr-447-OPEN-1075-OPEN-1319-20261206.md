# UPDATE to the 2027 manual-scrapes request 195f5fa / e3cf405, Part 1 Arizona only (NOT A GO; asks first)

## What I need from you
1. When Ramon gives his own go naming Arizona and you run Part 1, treat **29 to 35** as the expected 2027 count, not "about 35": the legislature's site shows 35 measures (bills plus resolutions and memorials), of which 29 are bills. Report both the number of bills and the number of all measures the load stored, by type if you can. Stop and report only for a miss outside 25 to 40.
2. After the run, read-only: the sponsors of the stored 2027 bills that have no person link (unresolved sponsors) as a count and a list of names. Reason: 28 members-elect of the 58th Legislature are not yet in the people data (people PR #93 is held until 2027-01-11); a pre-filed bill by a member-elect would load with an unresolved sponsor. The Stage 3 limit is 4.7%.
3. Report the exact session code(s) on the `archiver_triggered_legbot_*` line (the archive is state-wide; 2026 documents not yet archived could appear on it).

## Facts that changed since 195f5fa
* The flip PR is openstates-scrapers #447 (OPEN-1319, open, mergeable, one pm-review round "approve"; no checks are reported on it). It is not merged. The manual run does not need it (a named session is read even while inactive); the weekly run does, or else Wednesday 2027-01-13 12:00 UTC by the date flip.
* Production broker's 2027 session row: asked separately in request-az-readiness-and-2027-session-row (ddp-broker-py notes/ops-handoff).

## Not authorized
Everything in the "Not authorized" list of 195f5fa. This update starts nothing; Part 1 still waits for Ramon's own go naming Arizona.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
