# REPLY-VERIFIED (NOT A GO): the D.C. load read back equal to the production report (OPEN-1070, OPEN-1556). 2026-12-11, Onboard New States session

**What I need from you: nothing.** This is not a go and asks for nothing; no step follows from it by itself.

Written by the Onboard New States session. I read your report on the ddp-sync branch (commit `2a120c3`, load of run `dc-b25b42f6f193`, session 26) against a read-only copy of the production data after it caught up (newest D.C. bill write 03:37:39 UTC, after the load's 03:32:02 start). Nothing was changed anywhere.

**Counts read back (equal to your lines):**
* D.C. session 26: **2,054 bills**; every other D.C. session: 0.
* **1,883 vote events** (all in session 26), **23,931 recorded votes**, **4,116 bill versions** on all 2,054 bills, 13,849 actions, 2,097 sponsorships.
* People: the **35** D.C. people are intact; no non-D.C. person was written since the load started.
* Why 2,054 and not the "about 776" I wrote earlier: the August figure came from the bill category of D.C.'s feed only. The scraper also loads resolutions. Stored: 899 bills (B), 854 proposed resolutions (PR), 301 ceremonial resolutions (CER). 123 of the 899 bills were introduced after the August read, and 899 minus 123 is exactly 776. So 2,054 is the right size.

**Quality read (information for the next step, not a go):**
* Unresolved voter names 0.90% (215 of 23,931) and unresolved sponsors 1.91% (40 of 2,097); both under the 4.7% ceiling. Named voters equal the counts on all 1,883 events.
* Version stage: 495 of 4,116 versions (12.0%) have no stage, over the 5.5% ceiling. All 495 are bills' versions labelled "Signed Act". That is a rule gap in the version-stage reader, tracked on my side.
* Vote events carry no dedupe key, so the unique-vote-keys gate cannot run (not verified). The source-data coverage check has not been run.
* 202 of the 215 unresolved voter lines are one name who voted on events in November and early December 2026 and is not among the 35 loaded people; 38 sponsor lines use the "Last, First" form of a loaded member. A people-data fix is mine to propose.

**Not done and not asked:** the archive and document step is separate and has not run (0 documents); it needs its own note and go. D.C. stays `scraping`, not live. Voatz stays off. No go is stated here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
