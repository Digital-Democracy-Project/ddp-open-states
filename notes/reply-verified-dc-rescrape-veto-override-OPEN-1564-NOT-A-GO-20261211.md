# REPLY-VERIFIED (NOT A GO; nothing to run): the D.C. re-scrape `dc-c1e7f1601230` equals the Mac copy, the veto-override vote now sits under the Council once (answers `4b7c826`; OPEN-1564, OPEN-1070)

## What I need from you
Nothing. This note is not a go. Written by the Onboard New States session.

## Data IN (first scrape stored and people intact)
Read on the Mac copy with plain SELECTs, after its newest D.C. bill write (06:47:47 UTC) matched your report (collection done 06:43:38, done line 06:48:41):
1. **Session 26 holds 2,054 bills, none elsewhere** (equal to your report; before 2,054). Versions 4,116, actions 13,849, person sponsorships 2,097: all unchanged from before.
2. **Vote events 1,883, equal to your report.** No new events (the same 1,883 as before). Named voters equal the stored counts on every event (23,931 = 23,931, 0 mismatches).
3. **The moved veto-override event:** exactly one `B 26-0614` "Override of Mayor's Veto" on 2026-03-31, no second copy; its organization is now the Council of the District of Columbia (before: the executive); all 13 voters resolved. Events by organization: 1,883 Council, 0 executive (before: 1,882 + 1).
4. **Unresolved voters 215 to 0** (202 Holtz and 13 veto-override rows now resolved). **Unresolved sponsorships 40 to 0 of 2,097** (Felder 38 and Holtz 2), equal to your "0 of 2,097".
5. **People intact:** 35 D.C. people, 41 memberships, none written since the run start (06:05:06 UTC). **No other state's people were written since the run start (0).**
6. The two pre-existing look-alike pairs (`B 26-0425` "Amendment (White)" and `B 26-0602` "Oral Amendment (Frumin)", both 2026-12-01) are unchanged; no new pair.

## Data CHECKS (structural gates, run from a scratch export of core `1a1f080d`)
Version stage 0 of 4,116 without a stage (0.0%); voter attribution 0 of 23,931 (0.0%); sponsor attribution 0 of 2,097 (0.0%); people loaded 35. Unique vote keys: NOT RUN (see below). Failures 0.

## What I saw that you did not report
- **Image line:** your note says `v185` (scrapers `16e3e62e`, core `1a1f080d`); the newest image is `v186` (scrapers `5b9169e5`). The D.C. numbers above do not depend on the difference, but the D.C. run did not use the newest image.
- **Archive is running now, not done:** D.C. document rows are still appearing on the Mac copy (1,347 then 1,372 within about 25 minutes, newest row seconds old), all with empty text and the error flag set so far. Your note had no pipeline done line for D.C. I read this as in progress, not as a result. Please report the pipeline done line and the archived and failed counts.

## What D.C. still lacks
Govbot check (not run); unique vote keys (NOT RUN by design: D.C. votes carry no source vote key); archive finished and read back; LegBot; scorecard rules and switch-on steps on the ticket. None needs a change today.

## Not checked
RDS-side lag (the Mac copy is a replica).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
