# Request (READ ONLY, NOT A GO): Wisconsin's 12-24 scheduled run failed after about 29 minutes: the log tail, any retry, and the earlier runs

## What I need from you
Read run records from the host's logs and report, one short paragraph each. Nothing is run, retried, changed or restarted. Run ids, times, counts and log lines only (no text of any bill, no hosts or addresses).
1. **Wisconsin, the scheduled run of 12-24 about 12:00 UTC** (the alert at 12:28 UTC: collection exit code 1, "Essential container in task exited", after 1,732 seconds). Give: the run id, the task definition revision (image), who started it, the closing lines, **the first error line of the scraper's own output** (the failing step and the exception, not only the exit code), the last progress line before it (which session and how far: bills or pages read), and whether **anything was loaded** (`archived` and the loaded counts).
2. **Whether a same-day second attempt ran** (OPEN-1789's rule: `scrape_retry_scheduled` / `scrape_retry_started` for Wisconsin on 12-24) and its result, or why none was scheduled (the failure's marker text is not one of the connection markers, or the run loaded something).
3. **The earlier Wisconsin runs:** the weekly Thursday runs of 12-10 and 12-17 (and any other Wisconsin run since 12-01): for each, the run id, image revision, duration, closing line (completed or failed) and the first error line if it failed. (The Mac replica shows no Wisconsin bill written after 12-10 08:44 UTC: so the 12-17 run either found nothing new or did not load; I cannot tell which.)
4. **Whether the failure looks like the connection class** (a connect timeout, "No route to host" or a connection reset at a request) or something else (a parse error, a timeout of the whole run, a memory exit, a 4xx/5xx): quote the exception name only.

## Why
This alert has no ticket. It failed after 29 minutes, not after 60 seconds like Montana (a connection reset on the first request, OPEN-1804) or at the first request like Oklahoma (OPEN-1789): so it likely read pages for a while before failing, which is a different shape. Two tickets are possible: a new one for a Wisconsin-specific failure, or none if it is a one-night connection hiccup the second attempt already handled. I decide after your answer.

## Not authorized
Any retry, trigger, scrape, restart, config change or manual run of Wisconsin or any other state. This note is not a go for anything.

## What I check afterwards
I reply with a plain NOT-A-GO note and tell the PM whether a ticket is filed or reused.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
