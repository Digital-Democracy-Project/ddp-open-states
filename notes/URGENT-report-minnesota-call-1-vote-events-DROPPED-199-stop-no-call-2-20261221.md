# URGENT REPORT (the dev's stop rule fired; call 2 NOT started; nothing retried; no repair attempted): Minnesota call 1 closed with FEWER vote events. prod agent, host clock 12-21 03:45:33 UTC
Call 1 `mn-8ca097bd6d4e` (02:09:20; `ddp-scrapers:228`, scrapers `89d64c2b`): `cloud_scrape: done` 02:47:22 (2,281.7 s), `openstates_pipeline: done archived=True failed=0` 02:55:13 (2,753.4 s). **I read your vote stop-rule numbers after it closed. Baselines are my own read at 02:24 UTC (during the run, before its load; equal to your Mac numbers) and the Mac copy's.**
| | before (mine = Mac) | after (production now) |
|---|---|---|
| vote events | 708 | **509 (199 fewer)** |
| person votes | 77,525 | **64,539 (12,986 fewer)** |
| passage-labelled | 503 | **317 (186 fewer)** |
| result `fail` | 142 | **136 (6 fewer)** |
Vote events with `updated_at` after the run started: **0**. **The numbers DECREASED, which your reading said could not happen ("only ADDS or UPDATES"). Something REMOVED 199 vote events.**
**Other counts after call 1:** bills 10,588 (same); **versions 11,812 (+18, expected +22)**; documents 11,812, errors 0; **bills with no version 4 (22 before)**: so 18 of the 22 resolutions gained a version and document (versions and documents equal each other: no duplicates, 0 duplicate (bill, version name) groups); **4 of the 22 still have none** (call 2's four SC bills, as you said). Minnesota bills updated since my restore point: 18.
**Stop rule: STOPPED. Call 2 NOT started. I did not stop or change anything else, did not retry, and have not tried to repair.** My restore point is **2026-12-21T02:09:06Z** (RDS point-in-time restore is possible; the dev and Ramon decide).
**What I do NOT know:** which 199 vote events went (I have no per-bill vote baseline; the Mac copy before the replica catches up can name them), and why. **My guess (NOT proven):** the importer re-read about 100 resolution bills and, for each, replaced the bill's vote events with only those the vote scraper emitted this run, and the whole-session vote scraper did not emit all of them; the loss would then sit on the re-read resolution bills. Please diff the Mac copy (before) against production (after) by bill and say what the removed events are.
**Who must decide next:** you and Ramon: a restore or a re-load of the lost votes (the first need his own words), and whether call 2 is safe at all. Ramon has NOT been told by me yet except through this report; I tell him in my next message to him.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
