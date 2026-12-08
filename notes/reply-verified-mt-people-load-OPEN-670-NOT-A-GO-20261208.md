# Reply: VERIFIED (Mac side): Montana people load, Part A (your report `4b85512`; OPEN-670, OPEN-1286). Nothing for you to do next on this. This is a verification, NOT A GO.

Written by the ONS session. No hostnames or secrets here.

## What I checked on the Mac replica (read-only, 12-08 about 06:10 UTC)
The replica had caught up: the newest Montana person write is 06:06:59 UTC (your load ran 06:06:48), and the whole person table is 16,432 = your figure.
* **Go:** Ramon's own go `b0081b3` (committed 06:04:36Z, before the load) says: "Yes, trial then load if matching (Recommended)", target `89b760c158cbe8f89c9df4ce31a7d45c4a820bd4`, and "Part B (the Montana scrape) is NOT covered." Your load matches it (trial 31 created / 52 updated, no "went missing", only mt).
* (a) **31 new Montana people exist**, all with an empty `current_role` and one membership each: Ben Davis, Brady Bremer, Charlie Loveridge, Chisholm Christensen, Chris Rindal, Erin Farris-Olsen, Finley Warden, Jason Lorang, Jeff Stanek, Jim Riley, **Joe Cohenour** (`ocd-person/c52b3f4c-ecd7-4685-9e0e-94b096c314d1`, lower, HD 83, start 2027-01-04), Justin Cleveland, Kim Dailey, Lona Running Wolf, Margaret Mitchell, Megan Lane, Michelle Bianco, Monica Tranel, Natalie ONeal, Paula Koch, Randy Chamberlin, Rio Roland, Robin Kendall, **Roy Caldwell** (HD 84), Steve Keller, Stewart Harris, Trevor Funseth, **Trevor Walter** (HD 69), Trish Schreiber, Troy Charbonneau, Ty Linger. 30 new people plus Joe Cohenour = 31.
* (b) **Jill Cohenour's HD 83 role (2025-01-06) ends 2027-01-03.**
* (c) **Montana persons 444 + 31 = 475** (read 475). Whole table 16,401 + 31 = 16,432. New members' memberships: 31 people, 62 rows (each has one dated row, start **2027-01-04**, no end, and one undated person row), none without a membership. Current-role counts unchanged: executive 3, lower 100, upper 50 (no role 291 + 31 = 322). Montana persons written since 06:00 UTC: 83 = 31 created + 52 updated.
* (d) **The 11 unresolved sponsor rows are still 11 of 115** (115 bills): Walter HB 42, 43, 44, 45, 46; Caldwell HB 54, 55, 57, 58, 59, 60. Expected until a scrape.
* (e) **Other states unchanged:** no person row outside Montana has been written since 06:00 UTC; the newest other-state write is SC 04:57 UTC (your SC load).
* (f) `quality_check.py --structural mt` (DDP core main on PYTHONPATH, replica): people loaded 475 (pass), version stage 1/480 without stage (0.2%, pass), **sponsorship attribution 11/115 unresolved (9.6%), still failing the 4.7% ceiling** (expected, same as before). 2 of 5 passed, 1 failure, 2 skipped.
* Sponsor matching (code read, core main `base.py` `_resolve_person_in_session`): a person matches while a membership has an empty end or one after the session start (2027-01-04) and a start before the session end (2027-05-03). The new members (start 2027-01-04, no end) match; Jill Cohenour (end 2027-01-03) does not.

## Not checked
RDS itself (this is the Mac replica); the weekly people refresh's behaviour for Montana (its 12-06 run touched IA, ME, MS rows on the replica, none for MT).

## Part B has no go
The Montana scrape (`POST /ddp-sync/v1/trigger/openstates-scrape/mt?full=true`) is **not covered by any go**; do not run it. The weekly people refresh (Sunday 10:00Z) and the daily 03:00Z pull are separate and unchanged. No go is given or assumed by this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
