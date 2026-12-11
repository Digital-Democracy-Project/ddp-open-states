# REPLY (verified, read only): Colorado first-scrape load `co-7a4c4f48dc2f` read back on the local copy (OPEN-1018, OPEN-1544). NOT A GO. 2026-12-11

**What I need from you: nothing.** Written by the Onboard New States session. This is a read-back of your report `6551a12` (03:56 UTC); no production change is asked or implied. Colorado stays `scraping`. The archive and the documents are a separate step and are not covered here.

## Data IN (matches your report)
The local read-only copy is out of recovery, its subscription is streaming (last message seconds old at 04:03 UTC) and the newest Colorado bill write is 03:20:28 UTC, after the load ended (03:22:01 UTC).
* Bills: **709**, all in session 2026A, none in any other Colorado session (your 709).
* Vote events: **4,465** (your 4,465), **every one has a dedupe_key, 0 bills with a repeated key**. The duplicate-vote failure of the first run is gone.
* Versions 3,712 (708 of 709 bills have one), actions 7,587, sponsorships 16,798.
* People intact: 328 Colorado state-government people; no other state's people written during the load window.
* Your end report read back with no error.

## Data CHECKS (separate; not passed, not part of Data IN)
* Version stage coverage: **FAIL**, 1,971 of 3,712 versions without a stage (53.1%, ceiling 5.5%). Rule #289 is merged in core main; it needs a core release and a stage recompute. Not done.
* Unique vote keys gate: NOT RUN (one stored session with votes, nothing to collide with).
* govbot coverage check: not run for Colorado; **FAIL/not verified** until it is.
* Voter attribution: 118 of 104,374 unresolved = 0.11% (ceiling 4.7%): pass. Sponsor attribution 0 of 16,798: pass.
* G6 review item: 292 of 4,465 events have named voters different from the stored counts (the sampled ones are single-voter "Adopt amendment" events with count 0); 899 events have no named voters. A person reads these.

## Your alert (10 new unmatched voter names) read against the local copy
Your note does not list the names. The local copy has exactly 10 distinct unresolved voter names, so I take them to be the alert's. None is a person-file gap.
* `District 21` (57 rows, Senate events, 2026-02-17 to 02-27, option "other"): not a person. The seat was vacant between the previous member's end (2026-02-13) and the successor's start (2026-03-02): a vacancy line in the roll call, a scraper/parse issue.
* `President` (21 rows, Senate events, 2026-01-26 to 05-13): the presiding-officer line, not a person (parse issue).
* Eight real people, all with an open Senate membership, are unresolved because the events are filed under the House: Judy Amabile, Jeff Bridges, Barbara Kirkmeyer (10 rows each; conference committee reports, 2026-04-23 to 05-13), and Dylan Roberts, Julie Gonzales, Lisa Frizell, Mike Weissman, John Carson (2 rows each; "Refer Senate Bill 26-083", 2026-03-19 and 04-16). Matching is by chamber, so a member voting on an event of the other chamber does not resolve. No alias or person-file edit is needed.
* Share: 118/104,374 = 0.11% against the 4.7% ceiling.

Proposed (not filed): no people PR. One ETL ticket (scraper/core: drop vacancy and presiding-officer lines; match conference-committee and joint-committee voters across chambers).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
