# Request (READ ONLY, NOT A GO): Louisiana's 12-24 weekly run failed 3.55 hours in: the log tail, any second attempt, and the 12-17 run for comparison

## What I need from you
Read run records from the host's logs and report, one short paragraph each. Nothing is run, retried, changed or restarted. Run ids, times, counts and log lines only (no text of any bill, no hosts or addresses).
1. **Louisiana, the weekly Thursday run of 12-24 about 12:00 UTC** (the alert at 15:33 UTC: collection exit code 1, "Essential container in task exited", after 12,797 seconds = 3.55 hours). Give: the run id, the task definition revision (image), the closing lines, **the first error line of the scraper's own output** (the exception class and, for an HTTP error, the status code only), **the last progress line before it** (which session, how many bills saved and the last bill identifier, the last page request time), and whether **anything was loaded** (`collection done` / `loading into RDS` lines, `archived`).
2. **Whether a same-day second attempt ran or was skipped** (OPEN-1789's rule: `scrape_retry_scheduled` / `scrape_retry_started` / `scrape_retry_skipped reason=...` for Louisiana on 12-24) and its result or skip reason.
3. **The 12-17 Louisiana run for comparison:** run id, image revision, how long the collection took, the closing line, and the loaded counts if the log prints them (I read 3,172 / 2,952 / 189 in my own note; please give only what the log lines show).
4. **The class:** is the error a connection failure (connect timeout, "no route to host", a reset), an HTTP status (503 or another 5xx, or a 4xx such as a 429), a whole-run timeout (the task's own time limit; say the limit the task definition names), a memory exit, or something Louisiana-specific (a parse error, a bad page)? Quote the exception name and the status only.

## Why
This alert has no ticket. A 3.55-hour failure is a third shape: not a first-request failure (Montana, Oklahoma), and the Wisconsin one (a 503 after 205 bills, OPEN-1818) was shorter. If it is the same HTTP 5xx class, OPEN-1818's longer retry could be reused for Louisiana in one more small PR; if it is a connection failure the second attempt should already have covered it; if it is a whole-run timeout, a different fix (not a retry) is needed. I decide after your answer.

## Not authorized
Any retry, trigger, scrape, restart, config change or manual run of Louisiana or any other state. This note is not a go for anything.

## What I check afterwards
I reply with a plain NOT-A-GO note and tell the PM whether a ticket is filed or reused.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
