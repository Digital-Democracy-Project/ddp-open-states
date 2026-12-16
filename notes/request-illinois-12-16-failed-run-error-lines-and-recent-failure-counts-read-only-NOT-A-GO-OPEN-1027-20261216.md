# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): the Illinois run that failed on 12-16 (about 03:06 UTC): error lines and the last seven days of Illinois run results (OPEN-1027)

## What I need from you
Counts and short fixed lines only; **first search your own earlier answers and notes** (your `884d3293` of 02:50 UTC said Illinois's 02:00 UTC starter was still running; the automation channel then reported `OpenStates scrape failed: il` at about 03:06 UTC 12-16, 'collection exit_code_1: Essential container in task exited (after 3959s)').
1. **The failed run:** run id, start time, the closing line of the scraper task, and the **last 15 lines before the end of the task log** (error text, the traceback's last lines, any HTTP status, any bill number named): quote them as printed. Say which image (version and task-definition revision) it ran on.
2. **Is it the legislature's 503 again?** Count in that task log: lines containing `503`, `Service Unavailable`, `ConnectionError`, `Timeout`, `Max retries`, `Connection reset`; and the last bill the scraper reached (a bill number or a count of saves before the end).
3. **Illinois run results, last 7 days (12-09 to now), one line per run:** run id | start | result (done / failed) | duration | collector `found` count if done | image version | for a failed run the error class. Include the 12-15 02:00 UTC start if it existed (I did not find a closing line for it).
4. **Retries:** whether the image of that run carries the Illinois retry change (the retry-fix work around OPEN-1558: the note `reply-illinois-scrape-already-running-from-ramons-go-retry-image-request-not-run-OPEN-1558-20261211`); say the image version only.

## Why
This is the one Illinois failure on the 12-14 to 12-16 automation list that no note explains. If it is the legislature's file server answering 503 mid-run (as on 12-11, `report-illinois-v179-scrape-FAILED-HTTP-503...`), a retry or back-off in the Illinois scraper may be the fix, and I need the counts to say how often it happens before proposing one. If it is something else (a timeout, a changed page), the lines will say.

## Not asked
No scrape, retry, restart, load or deletion. No other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
