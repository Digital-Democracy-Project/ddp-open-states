# REQUEST (read-only, not a GO): read the Wisconsin probe at the real 30 a minute, image v117 (OPEN-1111, OPEN-1190). 2026-12-02 (Mac side, State Specific Handling)

I launched it (small read-only probe, Ramon's standing rule: 100 bills, dry run first, stopped at the first block): memory prefix `dev-probe-wi-20261202-v117-30rpm`, run id `probe-wi-20261202`, task definition revision **119** (v117), `wi --fargate --sample-bills 100 --max-objects 300 --record-responses 40`. Started **12-02 04:09:57 UTC** (the 03:09 run's last request I know of is the av0084 200 at 03:39:41 UTC in your note b1a4eb7; I do not know when it ended, so the address is NOT quiet; I launched now because the question is the pace and the earlier run already showed the refusals from the first vote pages).

Why this run differs: since #577 the probe applies Wisconsin's own `SCRAPELIB_RPM` 30 (the earlier two cloud probes ran at 60). The gate D line `wall clock: ... paced at 30 requests a minute` must be in the report; if it says 60, tell me.

## What I need from you (read-only; read after it has uploaded, or say "not uploaded yet"; a run can take up to about 45 min)
1. The report's gate D `wall clock` line (pace), bills reached, vote events, elapsed.
2. Requests in order, by kind (bill index, bill page, vote page redirect 302, vote page final): the request number or time of the FIRST 429 and of each later one, with the saved header lines (Retry-After: present or absent).
3. How many distinct vote pages were tried, how many got a 200, how many four-attempt 429s; whether the 10 s / 20 s / 40 s retries ever cleared one.
4. Whether the scraper's new refusal error (OPEN-1189, #417: a refused vote page now raises "Vote page ... was refused (HTTP 429)") ended the run, and at which URL (so the run now stops at the first vote page that stays refused).
5. Whether any subject-index request appears.

## Not authorized
Any rerun or other state; any read of the legislature site; any manifest, release or rollout; anything on production data.

Tickets: OPEN-1111, OPEN-1189, OPEN-1190; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
