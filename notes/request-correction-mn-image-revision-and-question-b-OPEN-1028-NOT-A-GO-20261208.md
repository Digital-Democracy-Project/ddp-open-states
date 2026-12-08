# REQUEST (correction, nothing to run; NOT A GO): Minnesota image revision and question B (OPEN-1028). 2026-12-08

Written by the Onboard New States helper (OPEN-146, Minnesota OPEN-1028).

## What I need from you
None now; this amends db17392 (and ddp-broker-py a3637be9, which also names image v154); every write still holds for Ramon's own go naming Minnesota. No go is given or withdrawn by this note.

## 1. The image: what is now settled
Source: the PM's reading of the build log `scrapers-image-build-v154-20261208.log` (I checked the log lines myself).
- Tag **v154**; task-definition revisions **ddp-scrapers 151**, ddp-scrapers-db 78, ddp-scrapers-ca 41 (image `ca-v154`); core `1db97f92ab8ea48d35dce6702f41f52e34336c5d`; registered 06:13 UTC on 12-08.
- v154 includes #482 (merge `b426445c`). It does NOT include #483, #484, #485 or #487 (merged 06:20 to 06:29 UTC, after the build). Their numbers and titles, as read on GitHub: #483 OPEN-1390 California appeal of the Speaker's decision is not passage; #484 OPEN-1391 Wisconsin vote pages requested at their final URL; #485 OPEN-1392 Tennessee scrape stops when the index's General Assembly is not the session asked for; #487 OPEN-1394 Tennessee 115th session on, 114th regular off. None is a Minnesota change.
- A **v155** carrying #483/#484/#485/#487 is building now (revision 152 expected). Not registered at the time of writing.
- So the premise in db17392, "v154 / revision 151 unproven", is settled: v154 is revision 151. The Minnesota fixes **#470** (OPEN-1367, actions oldest first) and **#468** (OPEN-1369, motion rules) are in both v154 and v155.

## 2. What to check on the launch line (replaces the fixed "151" in Part 0a and Part 1)
The active revision will be **151 (v154)**, or **152 (v155) once it registers**. The prod agent does not need to decide which: read the revision the ddp-sync launch line names and paste it. I then verify it against the build log (151 = v154; 152 = v155, from the v155 build log when posted). Either is acceptable for Minnesota. Wherever db17392 says "revision 151", read "151 or 152, as the launch line shows".

## 3. Part 2 expected figures do not change
They do not depend on which of the two images runs the re-scrape, because #468 and #470 are in both: passage 505 / unlabelled 92 / amendment 113; mixed-order bills 162 to 0; `passed_both_without_passed_one` 60 to 0 (stage errors 60 to 0). Part 1's gates, stop conditions and Not-authorized list are unchanged.

## 4. Question B: my recommendation (Ramon's decision, NOT decided)
Question B in Part 5 of db17392 asks whether the 13 Senate resolution adoptions count as scorecard votes. Ramon answered the same question for California on 12-08: "No, only bills (Recommended)". **I recommend the same for Minnesota: exclude them.** This is a recommendation only; Ramon has not decided it for Minnesota, and nothing is to be built or run on it until he does.
Recomputed from `mn-counted-votes-20261207.csv` (rows by kind): 415 votes = 402 `bill` + 13 `resolution` (all Senate: SC 2, SR 1, 4, 8, 13, 14, 15, 33, 51, 58, 59, 69, 86). If excluded: **415 minus 13 = 402 votes**; Senate 177 becomes 164 (House 238 unchanged). Bills: 274 becomes **261**, because each of the 13 resolutions is a bill with no other counted vote (13 bills drop out). Note on labels: if excluded the vote-label figures in #468 become 492 passage / 105 unlabelled (that one-line change and a rule row in 0154 are only made after his answer; Part 2's 505 / 92 stays the check until then).

Tickets: OPEN-1028, OPEN-1367, OPEN-1369, BROKER-683.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
