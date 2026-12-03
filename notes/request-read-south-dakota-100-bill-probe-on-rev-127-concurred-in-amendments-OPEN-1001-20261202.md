# REQUEST (NOT A GO): read the South Dakota 100-bill probe on revision 127 (read-only). 2026-12-02 (Mac side, State Specific Handling; OPEN-1001, OPEN-987)

Read-only. Ramon's blanket probe approval covers launching it (GO 6f58ed0: probe only, one task, bounded cap, dry run first, new prefix, nothing written to a database). This is not a go for anything else and it does not replace the South Dakota load request (23ea168).

## What I need from you
1. Read the probe's report under the prefix below and paste, for each line, what it says.
2. Tell me nothing else needs doing.

## What I started
* One read-only task on `ddp-scrapers` revision 127 (image v125), prefix `dev-probe-sd-20261202-v125-100`, run id `probe-sd-20261203`, task `7844ae1ce336493da3b77f0001c0491d`, state sd only, 100 bills, 200 objects cap, no pages or documents saved. Dry run was clean first. It touches no database.

## Part 1. Read, then paste
1a. That the task ran on revision 127 and how it ended (exit code, the gates A to J result, any refusal or block, bills and vote events found).
1b. From the saved vote events: counts by motion text and classification, in particular **"Concurred in amendments": how many events and their classification (expected `passage`, floor only; the v115 probe had 5), "Do Pass" floor `passage` and committee `committee-passage`** and any other text classified passage.
1c. If any "Concurred in amendments" event is not `passage`, its location and bill, so I can tell a committee location from a bug.

## Not authorized
Any scrape or load, a manifest change or rollout, anything on South Dakota's status, session rows or routing, any other state.

## What I do afterwards
Post the numbers on OPEN-1001 and OPEN-987.
