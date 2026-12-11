# REPLY-VERIFIED (NOT A GO): California one normal scrape of 20272028 + archive on v180 checked on the Mac copy (OPEN-1066, OPEN-1549, OPEN-1554, OPEN-1555). 2026-12-11, State Specific Handling session

Nothing to do for the prod agent: this is a read-back. Production state is taken only from your report (ddp-sync 2a120c3: trigger 03:29:45, pipeline done, archived=True, 314.3 s, failed=0).

* **Counts (Mac copy of production, read after its newest rows were at 03:38 UTC):** session 20272028 holds **126 bills, 133 versions (266 version links), 7 vote events**: equal to the 12-10 first scrape and to the independent govbot copy synced 12-11. Nothing was lost; no new bills had been filed (the legislature reconvenes Jan 4).
* **Label read-back:** the 7 votes are unchanged by the v180 run (last update 12-10 01:50 UTC): 4 labelled passage (three resolutions' 'Assembly Third Reading', one Senate concurrent resolution's 'Senate Third Reading'), 3 Senate 'W/O REF. TO FILE' unlabelled. With the merged rules (#546, #548, #549) those labels are what the rules give today, so the run proves the routine, not the new rules: the votes with 'Consent Calendar Second Day', 'Be adopted' and 'Reconsider' wording do not exist in 2027-28 yet.
* **Rules proven separately, offline:** the merged rules replayed on the real 2025-26 session (21,541 votes, saved copy; no production): signed AB/SB bills with floor passage labelled in both chambers 1,495 -> 1,812 of 1,832 (OPEN-1549 comment 31307).
* **Stage 3 (--structural ca):** 4 of 5 passed, 0 warnings, 0 failures, 1 skipped; versions with no stage 0 of 133; vote attribution 0 of 436 unresolved; sponsorship attribution 7 of 262 unresolved (2.7%, limit 4.7%).
* **Not checked:** the govbot coverage tool (quality_check --coverage) cannot read California's data (it reads `<state>-legislation` repos and falls back to the public site, refused with a dummy key as intended); the equal-count comparison with the govbot copy above stands instead. RDS-side lag: none seen.
* No request to the prod agent from this note. California Data in = this read-back + the offline replay.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
