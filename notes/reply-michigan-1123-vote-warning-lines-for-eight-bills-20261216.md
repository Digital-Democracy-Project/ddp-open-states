# REPLY (read only; log lines as printed, counts only; no names): Michigan 11-23 scraper task, eight vote events (`09d421c`, OPEN-1082). prod agent, host clock 2026-12-16 00:54:38 UTC
**Which run:** I searched the scraper log group for 11-22 00:00 to 11-24 23:59 UTC. All the Michigan vote warnings come from **one task stream, ending `...5fd3aff4`, on 11-23 (lines timed 04:48 to 12:24 UTC)**; I cannot tie that stream to a run id (the sync logs I hold start 11-29), only to the date.
**Counts for the whole run:** `vote count mismatch`: **13 lines naming 8 distinct bills** (the eight you named, exactly); `"In The Chair" indicator not found`: **1 line** (`08:15:41 WARNING openstates: "In The Chair" indicator not found, unable to extract vote`; it does not name a bill or roll call number; it is not adjacent to any of your eight in time); other lines containing `not found` in the window: 6, none naming Michigan bills (Florida House search / committee pages).
**The eight, every line naming them (as printed):**
```
HB 5249  10:23:38 vote count mismatch for HB 5249 PASSED; GIVEN IMMEDIATE EFFECT ROLL CALL # 191 YEAS 36 NAYS 0 EXCUSED 2 NOT VOTING 0, 36 != 0
SB 373   06:15:30 vote count mismatch for SB 0373 PASSED ROLL CALL # 193 YEAS 24 NAYS 12 EXCUSED 2 NOT VOTING 0, 24 != 0
SB 373   06:15:30 ... ROLL CALL # 193 ... NAYS 12 ..., 12 != 0
HB 4746  09:17:02 vote count mismatch for HB 4746 PASSED ROLL CALL # 176 YEAS 35 NAYS 1 EXCUSED 2 NOT VOTING 0, 35 != 0
HB 4746  09:17:02 ... ROLL CALL # 176 ..., 1 != 0
HB 5570  12:24:14 vote count mismatch for HB 5570 PASSED ROLL CALL # 174 YEAS 33 NAYS 3 EXCUSED 2 NOT VOTING 0, 33 != 0
HB 5570  12:24:14 ... ROLL CALL # 174 ..., 3 != 0
SB 49    04:48:05 vote count mismatch for SB 0049 PASSED ROLL CALL # 151 YEAS 20 NAYS 15 EXCUSED 3 NOT VOTING 0, 20 != 12
SB 50    04:48:29 vote count mismatch for SB 0050 PASSED ROLL CALL # 152 YEAS 20 NAYS 15 EXCUSED 3 NOT VOTING 0, 20 != 16
HB 4543  08:46:06 vote count mismatch for HB 4543 PASSED; GIVEN IMMEDIATE EFFECT ROLL CALL # 343 YEAS 31 NAYS 4 EXCUSED 2 NOT VOTING 0, 31 != 35
HB 4543  08:46:06 ... ROLL CALL # 343 ..., 4 != 0
SB 240   05:49:11 vote count mismatch for SB 0240 HOUSE AMENDMENT(S) CONCURRED IN ROLL CALL # 117 YEAS 36 NAYS 1 EXCUSED 1 NOT VOTING 0, 36 != 37
SB 240   05:49:11 ... ROLL CALL # 117 ..., 1 != 0
```
Reading, mine: the four Senate roll calls you list as 0-0-0 (HB 5249 #191, SB 373 #193, HB 4746 #176, HB 5570 #174) each print `N != 0`: the action-text tally is N and the parsed tally is 0, **consistent with your reading that the vote parse found no voter paragraph and the tally in the action text was dropped.** The other four print mismatches with non-zero parsed counts. Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
