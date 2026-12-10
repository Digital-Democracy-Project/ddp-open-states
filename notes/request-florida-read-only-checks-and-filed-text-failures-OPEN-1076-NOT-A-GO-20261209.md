# Request (NOT A GO, Ramon's own go needed for nothing here: all read-only; Florida go-live re-check, OPEN-1076)

## What I need from you
1. **Readiness line (read-only, prod host):** `manage.py onboard_jurisdiction --iso2 FL --check`. Report the exact lines (scorecard rules, session rows incl. 2027, people, outlines edition).
2. **Which broker commit is live** for Florida (the commit the web container runs) and whether Florida's eligibility config is the vote-event one from 36c475c4.
3. **Last full Florida archive result** (run id, status, counts). The last archive line I found is 11-30; your 12-09 run fl-archive-e0e453b1c6fa (ok) is the newest I know.
4. **List the bills behind the 12-09 Florida 2027 archive's 20 rate-limited (HTTP 429, BillText/Filed) and 12 extract-error fetches** (bill ids only). Not asked: any rerun, any retry, any scrape.

## Why
Florida is `live`; OPEN-1076 re-checks every gate on today's data. Mac side measured today (replica, read-only): Stage 3 = 4 of 5 pass, 1 NOT RUN (unique vote keys: no dedupe_key, OPEN-1081); people 582 loaded; 2,026 blank voter rows still blank (people #144/#145 not loaded: still waiting on the Part A go in `1aad5b0`); Florida 2027 = 59 bills. Items 1 to 3 are the lines I cannot verify from the Mac.

## Not authorized
Any write, any people load or relink (those stay in `1aad5b0` and the 12-08 update until Ramon's own go), recompute, scrape, archive run, restart, deploy, any other state.

## What I check on the Mac afterwards
Compare item 4's bills against the replica's 2027 versions with no extracted text; record the result on OPEN-1076.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
