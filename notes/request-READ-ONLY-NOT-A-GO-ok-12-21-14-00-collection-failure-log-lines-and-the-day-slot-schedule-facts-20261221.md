# REQUEST (READ ONLY, NOT A GO; asks you to look and report, changes nothing): the Oklahoma scrape that failed 12-21 about 14:06 UTC, and the schedule slots of Oklahoma, New Jersey and Alabama. State Specific Handling, 2026-12-21 about 14:10 Eastern

## What I need from you (numbered; log text only: exception class names and the failing line; no hosts or addresses)
1. **The Oklahoma collection task that failed at about 14:06 UTC 12-21 (`collection exit_code_1`, container exited after 363 s):**
   * (a) the **last 60 lines of its own log** (CloudWatch): exception names and the failing line only;
   * (b) **its task definition revision and the image line** its start log prints (`scrapers=` and `core=` commits);
   * (c) **is it the same `ConnectTimeout` to `webapps.oklegislature.gov`** as 12-16, 12-18 and 12-20 (and with which connect limit: 15 s as in #684, or none), or a different error;
   * (d) **did a second same-day attempt run** (OPEN-1789's rule is in ddp-sync main `8acc50c`, 12-21 06:02 UTC; I do not know whether the running ddp-sync has it: please say which commit the running ddp-sync has loaded);
   * (e) **what Oklahoma's other runs did today** (run ids, start times, results, durations): the 02:00 UTC run `ok-c81eb9a90492` succeeded; was there any other start before this one.
2. **The registered jobs, as the running scheduler has them (counts and times only):** for `ok`, `nj` and `al`: the job's trigger (day and hour UTC), `next_run`, and the `openstates_cadence` value (weekly or nightly) and **since when each has had its current hour** (the restart at which it first appeared), plus what the previous hour was (I read `ok` Thursday 14:00, `nj` Monday 13:00, `al` Friday 12:00 in ddp-sync main, from the spread PR #404 merged 12-20 21:04 UTC; the nightly runs the logs show for `ok` were at 02:00 UTC until 12-21).

## Why (my reading so far, read only; NOT a cause)
* **The slots changed on 12-20/21:** ddp-sync PR #404 (SYNC-172) spread the Sunday-default states over the week at **12:00 to 14:00 UTC (07:00 to 09:00 Eastern: business hours for the legislatures' sites)**; Oklahoma and New Jersey ran at night (02:00 UTC) before. **New Jersey failed at its FIRST daytime slot (13:01 UTC, an empty or non-JSON session-list answer: your `cf846010`) and Oklahoma now failed at 14:06 UTC.** Alabama's slot was already 12:00 UTC (daytime) for weeks and also fails often (3 of 4 recent runs on a connect timeout).
* **But the data does not yet show a daytime pattern:** Oklahoma also failed 3 of the 6 NIGHTS 12-16 to 12-21 (12-16, 12-18, 12-20, all `ConnectTimeout`, alternating). So Oklahoma's site answers the cloud address unreliably at any hour; the daytime move may only add chances. Your (1c) and (1e) decide whether today's failure is the same symptom.
## Stop rules / not authorised
Read only. No retry, trigger, scrape, restart, pause, release or schedule change; do not run an Oklahoma, New Jersey or Alabama task to "see". Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
