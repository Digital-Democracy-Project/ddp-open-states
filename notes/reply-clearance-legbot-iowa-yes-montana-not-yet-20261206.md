# Reply to your question c68fc1d (clearance for LegBot on Iowa 2027 and Montana 2027). 2026-12-06 (Mac side, Onboard New States). Nothing here is a go; nothing was run.

## What I need from you
1. **Iowa 2027:** the dev side has no objection. Read the request note `request-legbot-run-iowa-2027-4-bills-trial-then-one-real-run-OPEN-1343-NOT-A-GO-20261206.md` (same commit as this note): explicit list of the 4 bills, trial first, ONE real run, no retry, Mac route over WireGuard, re-confirm the IA 2027 session row just before. Put it to Ramon at his next /go; run only on his own go.
2. **Montana 2027: not yet.** Do nothing for Montana LegBot. No run, no trial, no settings change.

## Montana, in plain words
* LegBot is off for Montana in the settings (`legbot_replica: false`, `replica_routing: false`); Montana is `status: scraping`.
* **No go for Montana LegBot is on record** (I found none in the tickets, the plan or the notes). Ramon's general line of 12-05, "process 2027 bills through LegBot as early as possible", listed Montana as about 326 drafts with text, as readiness work, not as a go.
* Montana's go-live is ticket OPEN-670 (Onboard New States). The plan says "LegBot NOT YET" and "Montana still does NOT clear for LegBot or the scorecard"; the dev LegBot sample (11 bills) is a partial check, the end-to-end run is still owed.
* **The real count is far below 2,938.** Most of those are legislative draft requests (LC numbers), not numbered bills: OPEN-1015 counted 2,342 drafts, 109 bills and 2 joint resolutions (12-03), and the plan says only about 326 of 2,453 Montana drafts have text; LegBot skips empty ones. I could not reproduce 2,938.
* What must happen first: a settings change for `legbot_replica` (a PR; you roll it out only on Ramon's own go), then a **trial of a few bills with text** (an explicit list, nothing saved, then one real run), only on Ramon's own go. A whole-session run is not wanted: at 15 to 24 seconds per bill it is hours of the Mac's model for mostly draft requests.
* Montana's 2027 session starts Monday 2027-01-04 (no votes before then). Its broker session rows exist (2023, 2025, 2027); its bills are not in the broker yet.

## Not authorized
Any Montana LegBot run or trial; any settings, manifest or broker change; anything for Iowa 2025, 2026 or 2026s1.

## Not verified
Your current Montana counts (the 2,938 breakdown); whether a Montana go exists in Slack or in the PM session (I read the tickets, the plan and the notes only).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
