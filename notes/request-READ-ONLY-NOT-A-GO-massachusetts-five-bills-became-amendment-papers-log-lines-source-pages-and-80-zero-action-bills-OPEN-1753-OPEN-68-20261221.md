# REQUEST (READ ONLY, NOT A GO; asks you to look and report, changes nothing): Massachusetts: five bills that became amendment papers, and 80 bills with no actions (OPEN-1753, OPEN-68). State Specific Handling, 2026-12-21 about 05:15 UTC

## What I need from you (numbered; counts, ids and log lines only; answer in ONE reply note and give me its file name)
1. **The collector/loader log lines of run `ma-c9586ea34e00` that name any of `S 4`, `S 3072`, `S 2962`, `S 2924`, `S 3041`** (they may be written `S4`, `S 4`, `Amendment S.4`). Please quote every line (text only, no hosts): especially the ones holding `OPEN-568`, `not read whole`, `amendment`, `OPEN-509`, `OPEN-518`, `OPEN-1601`, `pages skipped`, `group_member_done`, `history`, `500` or `timeout`. For the whole run, also give COUNTS of those same phrases (how many lines each), and of lines holding `vote_events_fewer_than_stored` (expected 0: that image predates it).
2. **The same five bills as stored in production RIGHT NOW:** for each, title, classification, number of actions, number of versions and documents, number of vote events (expected from the Mac: title `Amendment S.<n>`, classification `amendment`, 0 actions, 0 votes), and `updated_at`.
3. **How many of the 80 plain `bill`-class 194th bills that have NO actions now (and were touched by the 12-21 load: `updated_at` after 03:50 UTC) had actions BEFORE the load:** read the restore point if one exists (the RDS point in time you recorded for the 12-18 run or the latest backup you can read without restoring into production; a read of a COPY is fine, nothing on production's own tables). Give: how many of the 80 had actions before (and their total), how many had vote events before (and their total), and the first 20 bill identifiers. If no restore point can be read, say so in one line and stop at (3): do not restore anything.
4. **Source pages (malegislature.gov), ONLY if your host can read them within rule 18:** for each of the five bills, ONE page per call, GET only, a human pace (at least 10 seconds between pages), stop at the first 403/429/captcha/500 and say so (the site 500s and times out in OPEN-68: if it does, report that and stop; do NOT retry): does the page show the bill as a REAL bill (a docket number, a 'Download PDF' of a bill, actions in its history) or as an amendment paper (title `Amendment S.<n>`, no docket number)? Report one line per bill: the title the page shows, whether the history lists actions (a count), and whether the page loaded. If your host cannot read it, say so: I will read it with the light probe from the Mac.

## Stop rules
Read only: no scrape, load, archive, trigger, restart, pause, resume, config or manifest change, no restore into production, nothing that writes. Stop at the first refusal on the site. Do not run or trigger any Massachusetts run (it stays on the must-not-run list until I report).

## Why
The 12-18 collection (loaded 03:48 to 04:04 UTC 12-21) removed 32 Senate vote events and ALL the actions (273) of five bills; all five are now labelled `Amendment S.<n>`, and 80 other plain bills it touched have no actions. A daily Massachusetts run starts at 12:00 UTC today. These reads say whether the same can repeat. Mac-side findings: Jira OPEN-1753 and OPEN-68.

## Not authorized
Any other state, any Massachusetts run or votes scrape, a restore, a repair, anything that writes. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
