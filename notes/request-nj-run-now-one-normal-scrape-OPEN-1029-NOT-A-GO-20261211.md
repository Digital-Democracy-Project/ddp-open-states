# REQUEST (run-now request under Ramon's standing rule of 12-10: a normal single scrape needs no go; NOT A GO wording: no write beyond ONE trigger): New Jersey, ONE normal scrape of session 222 now, newest image. OPEN-1029. 2026-12-11, Onboard New States, at the PM's request

**What I need from you (numbered):**
1. **Part 0, read only, now:** the gates and baselines below, pasted as printed.
2. **Part 1: ONE trigger** `POST /ddp-sync/v1/trigger/openstates-scrape/nj?sessions=222`, no `full=true`, no `skip_people_check`, no retry. Ramon's standing rule of 12-10 (relayed by the PM): a normal single scrape needs no go from him. No go note is needed for this one trigger; anything beyond it is not covered.
3. **Part 2:** one report, then stop and wait for my `reply-verified`.

## What and why
New Jersey's first scrape ran 12-10 (run `nj-76ea3b75c841`, `sessions=222`, triggered 17:09:17 UTC, collection done 17:19:26, bills written about 17:32 to 17:35; image line scrapers `3e1b6a20d64de5a8abc24fb22741b4ec390c0016`, core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`, ddp-sync report `f6e582b`). Ramon's named waiver (12-11, "Accept all until the next scrape (Recommended)", OPEN-1029) covers the gaps the govbot check found against that scrape: 16 bills missing (8 introduced 12-10 after our scrape, 8 older bills), S 5070's sponsors, and 6 govbot vote artifacts. The PM's reading: the waiver ends only after a COMPLETED successful NJ scrape and a re-run of the data-quality tool on it, not when a scrape is only triggered. This is that scrape. Nothing else changes.

## The trigger (exact)
`POST /ddp-sync/v1/trigger/openstates-scrape/nj?sessions=222`. Session 222 is the 2026-2027 session (the Mac replica's only NJ session with bills; the first scrape used `sessions=222`). Same form as 12-10 (HTTP 202 expected).

## Code and image (the PM's read; you cannot read ECS)
Use the **newest registered image**, which on the notes today is **v179** (`ddp-scrapers:176` / db 103 / ca 66; note `39a1bd8e`): scrapers `384a293e13c86e615e332eddf10dee05d760281f`, core `9138282007c13c00449a3a7b4463890a842051ee`. If a later image has been registered when you read this, use it. **Image-line gate:** the task's first `scraper image:` line must show scrapers `384a293e` or later and core `9138282` or later (v179's; a later image is fine, an earlier one: STOP, trigger nothing). Do not use the 12-10 line (scrapers `3e1b6a20`, core `d8719e90`) as the reference.
The load runs in ddp-sync's own loader: run your pin check with `--image-core 9138282007c13c00449a3a7b4463890a842051ee` and paste the line; on a reported drift between the image's core and the loader's core, **STOP and report; do not pull or change anything**.

## Part 0 (read only, paste as printed)
0a. The pin check above (exit code and line). 0b. In flight: no job of any state in the last 12 minutes, no New Jersey job running (a 409 means stop). 0c. Baselines, production database, New Jersey: bills by session (**`222` expected near 11,704, every other session 0**), vote events, documents, people (the 12-10 first-scrape numbers and your own note are the reference; paste what you read). 0d. The host's `jurisdictions.yaml` New Jersey block unchanged (status scraping, no `legbot_replica`, `replica_routing` unchanged). 0e. Next scheduled starts (read `sync_schedule.yaml`); New Jersey has no `timing` entry, so it runs weekly Sunday 02:00 UTC by default.
**Mac replica baselines (read-only, 12-11, session 222):** bills 11,704 (sessions 221 to 217: 0); versions 12,417; vote events 2,057; people loaded 295; bills with no action 26; S 5070 sponsors 0. **All 16 bills of the waiver are ABSENT** (A 4006, A 5367, A 5490, S 4552, S 4699, S 4705, S 4786, S 4963 older; A 5931, A 5932, S 5081, S 5083, S 5084, S 5085, S 5086, S 5087 new of 12-10). Stage 3 on the replica: 5 of 5 pass, 3 of 12,417 versions with no stage.

## Windows (UTC)
Not Sunday from 02:00 to 04:30 (weekly states start 02:00); not within 30 minutes before the nightly WA 02:30, USA 03:00 or PA 04:00 starts, nor before a weekly 12:00 slot (Mon MA, Tue VA/UT, Wed AZ/NC, Thu LA/NE, Fri AL/GA, Sat NV/OR); not while any New Jersey job runs. Any other time is fine. The 12-10 run took about 10 minutes of collection and about 25 minutes to its last bill write (read from the report and the Mac replica); the archive and later steps ran after.

## Part 1 (only the one trigger)
Gates met; record "now" as the restore point (loads are upserts). One `POST` as above. **Paste the HTTP answer, the run id, the start time and the `scraper image:` line.** A 409 or 404 means stop and report. **No retry from this note.**

## Stop rules
Stop, trigger nothing else, post a note and wait for me and Ramon on: any 401, 403, 429 or challenge page (quote the first line and the time since start); any traceback, error or `EmptyScrape`; **0 bills**; the session-222 bill count **below 11,704** after the run (a drop); a session other than 222; the run longer than **3 hours** (the 12-10 run's collection was about 10 minutes and the load about 25 more); 4 hours with no log line; or ddp-sync marking the run failed or stalled. No automatic rollback (loads are upserts). Do not re-trigger, rerun the archive by hand, or trigger anything else.

## Expected result (so I can compare)
Bills in session 222: **more than 11,704**. The 8 bills introduced on 12-10 (A 5931, A 5932, S 5081, S 5083 to S 5087) should appear (about **11,712**), plus any bills introduced after 12-10. The 8 older bills (A 4006, A 5367, A 5490, S 4552, S 4699, S 4705, S 4786, S 4963): **we do not know**. They appear only if the blank-synopsis skip at `scrapers/nj/bills.py:289-290` (a bill with no title is dropped silently) no longer applies to them; if they stay absent, that is the finding that leads to ONE scrapers ticket. S 5070 should gain its two sponsors and its introduction action; the 26 bills with no action should lose most of them. Versions, vote events and people: equal or higher, never lower. `openstates_pipeline: done`, `failed=0`; 0 EmptyScrape / WARNING / ERROR / 403 / 429.

## Not authorized
A timing entry or `openstates_scrape.timing.nj` (needs Ramon's own go); a second trigger or any retry; `full=true`, `skip_people_check`, any other session argument; any recompute or refresh (including `recompute-diff-order` and a scorecard refresh); any other state; LegBot or `legbot_replica`; `replica_routing`, `status: live`, switch-on, session rows; Voatz; a broker release; a restart; a pull.

## What I check on the Mac side afterwards
(1) Counts (bills by session, versions, documents, vote events, people). (2) The presence of the 8 older bills, the 8 of 12-10, and S 5070's sponsors and action. (3) Stage 3: `quality_check.py --structural nj`. (4) The data-quality tool re-run `quality_check.py --coverage nj 222` (govbot check, the Mac replica, a dummy API key). Its 12-10 run took roughly 25 to 45 minutes for 11,700 bills (the recipe says about 20 minutes per 5,000; the 12-10 log's start was not recorded, so this is an estimate). (5) The waiver ends only when that re-run is done and read; the 6 govbot vote failures stay a named govbot artifact. Then `reply-verified-nj-run-now-scrape` (NOT A GO).

**Unverified:** the 8 older bills' reason for being absent; the run's duration this time; the replica's lag after the load; anything on the production side (your note is the only source).

Tickets: OPEN-1029 (waiver reading: comment 31267), OPEN-1535.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
