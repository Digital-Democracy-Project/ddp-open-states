# Request (READ ONLY, NOT A GO): Montana's 12-23 about 13:00 UTC run failed after 61 seconds: what did the log say?

## What I need from you
Read one run record and report, one short paragraph. Nothing is run, retried, changed or restarted.
1. **Montana, the run of 12-23 about 13:00 UTC** (alert 08:01 Eastern: "collection exit_code_1: Essential container in task exited (after 61s)"). Give: the run id, who started it (the schedule or a manual call), the scrapers image revision the task used (the task definition revision), the closing lines, and **the first error line of the scraper's own output** (not only the exit code). Say whether the scraper reached the legislature's API at all (a connect timeout, a bad answer, or no request) and whether it looks like a transient one-night problem.
2. **The two runs before it:** Montana 12-21 and 12-22 about 13:00 UTC (the Mac replica shows 21 and 203 Montana bill writes in the 14:00 UTC hour of those days, so they look like they closed OK): confirm each closed OK (the closing line) and the image revision each used.
3. **The next Montana run** after this failure, if it has already started when you read this: did it close OK?

## Why
The alert looked like the USA 120th-Congress one (SYNC-290: a not-yet-started session named in the schedule, failing in about 60 seconds every night). Montana is not that shape from what I can read: its schedule line names no explicit session (only the USA line has a sessions list), the manifest's `session_arg` is null, and Montana's 2027 session already holds data written on 12-21 and 12-22. So the cause is unknown until the log is read. If it is a one-night connect or container-start problem it needs no ticket; if the scraper itself failed on something new (the 12-23 run was the first Montana run on image v235, which differs from v234 only in New Hampshire's page reader, and the first after ddp-sync's 12-22 update), it needs its own ticket.

## Not authorized
Any retry, trigger, scrape, restart or change to Montana or any other state. This note is not a go for anything. Run ids, times and log lines only: no hosts, addresses or keys.

## What I check afterwards
I reply with a plain NOT-A-GO note and tell the PM whether a ticket is needed.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
