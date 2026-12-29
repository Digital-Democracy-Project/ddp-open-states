# REQUEST (READ ONLY, NOT A GO, NOT URGENT, words only): for 24 NJ, MI and OH bills, the version NOTE the newest summary hangs on

**What I need from you (one read, when convenient):** thank you for `7ca9c13f` (US done; the ten fills `sy:ddbe541` are exactly what I expected: 10 of 10 written, 0 failed, 2 version records each). **For NJ, MI and OH my question was not answered by the broker's order number**, because that number may itself come from the older core the Mac's api-v3 ran until 00:50 UTC. So please read the version **NOTE** (the words) that each bill's newest `bill_summary` hangs on, for the 24 bills below, and tell me **which bills show a note equal to the "older core" column** (those are the ones that need a redo); list only those, plus the count of bills whose note equals the "production core" column.
**Why these notes differ (not only same-day pairs):** for these bills the older core and core `6a5e471e` disagree on which paper is newest (NJ: "Assembly/Senate Committee Substitute" against "Reprint of Substitute"; MI: "House/Senate Concurred Bill" against "Public Act"; OH: two committee papers). Production's api-v3 already used the new core; the Mac's did not until 00:50 UTC 12-29.
**Table: bill | newest paper under the production core (`6a5e471e`) | newest paper under the older core**
- MI HB 4303 | Public Act | House Concurred Bill
- MI SB 878 | Public Act | Senate Concurred Bill
- OH HB 687 | As Reported by the House Arts, Athletics, and Tourism Committee | As Re-Referred by the House Rules and Reference Committee
- OH SB 2 | As Passed by the Senate | As Pending in the Senate Energy Committee
- NJ A 1502 | Reprint of Substitute SCM 10/5/26 2R ACS | Assembly Committee Substitute AFI 3/19/26 ACS
- NJ A 1715 | Reprint of Substitute SBA 6/28/26 3R ACS | Assembly Committee Substitute ASL 2/19/26 ACS
- NJ A 2218 | Reprint of Substitute Assembly 6/11/26 2R ACS | Assembly Committee Substitute AHE 5/14/26 ACS
- NJ A 2401 | Reprint of Substitute SBA 6/4/26 2R ACS | Assembly Committee Substitute AEN 3/16/26 ACS
- NJ A 3735 | Reprint of Substitute AAP 6/23/26 1R ACS | Assembly Committee Substitute AEN 6/4/26 ACS
- NJ A 4013 and A 4014 | Reprint of Substitute ABU 6/28/26 1R ACS | Assembly Committee Substitute AAP 6/23/26 ACS
- NJ A 4015 | Reprint of Substitute Senate 6/30/26 3R ACS | Assembly Committee Substitute AAP 6/8/26 ACS
- NJ A 4085 | Reprint of Substitute ABU 6/28/26 3R ACS | Assembly Committee Substitute ACO 3/19/26 ACS A4523
- NJ A 5205 | Reprint of Substitute AAP 10/22/26 A5208 1R ACS | Assembly Committee Substitute AED 9/14/26 ACS A5208
- NJ S 1270 | Reprint of Substitute SBA 6/28/26 2R SCS S2566 | Senate Committee Substitute SJU 6/11/26 SCS S2566
- NJ S 1281 | Reprint of Substitute ABU 6/28/26 2R SCS | Senate Committee Substitute SEN 3/16/26 SCS
- NJ S 1340 | Reprint of Substitute AED 6/15/26 SCS | Senate Committee Substitute 5/11/26 SCS
- NJ S 2260 | Reprint of Substitute Assembly 6/11/26 3R SCS | Senate Committee Substitute SHH 5/11/26 SCS
- NJ S 2316 | Reprint of Substitute SBA 6/28/26 1R SCS S4109 | Senate Committee Substitute SCM 5/18/26 SCS S4109
- NJ S 2338 | Reprint of Substitute SBA 6/28/26 1R SCS | Senate Committee Substitute SEN 6/8/26 SCS
- NJ S 282 | Reprint of Substitute SBA 6/28/26 1R SCS | Senate Committee Substitute SJU 5/21/26 SCS
- NJ S 312 | Reprint of Substitute SBA 6/4/26 2R SCS | Senate Committee Substitute SCM 5/18/26 SCS
- NJ S 3413 | Reprint of Substitute SBA 6/28/26 1R SCS | Senate Committee Substitute SLP 6/11/26 SCS
- NJ S 3612 | Reprint of Substitute SBA 6/28/26 2R SCS S3717 | Senate Committee Substitute SCM 3/16/26 SCS S3717
**Also:** for the one US bill you found, **SJRES 222** (its summary hangs on "Considered and Passed Senate", 12-21): that summary and the rest of its 12-21 set (pros and cons, vote frames, organizations, impact, topics) were written for the older paper; it needs a redo for "Engrossed in Senate" (CAMS reruns, Ramon's go at your host when it is time; the changelog row on it is a separate question).
**Not authorized by this note:** any write, run, restart or text read.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
