# REQUEST (READ ONLY; NOT A GO): Alabama's scheduled runs since 12-01, result and bill counts (from the PM session; Ramon said yes to asking at /ask-me 12-20: "Yes, ask prod (Recommended)")

Why: Alabama's two most recent runs I can see both FAILED (12-18 12:00Z: the data service answered HTTP 200 with 'no data' / 'Unexpected error.'; 12-20 12:00Z: ConnectTimeout to alaleg.gov:443 on the first request, run `al-9885e3c54cdf`). Your saved logs reach back about 40 hours, so Ramon and I cannot tell whether Alabama has been refreshing nightly or has been stuck. Alabama's text compare and the 2,867-document duplicate-removal trial wait for this.

**What I need from you (read only; nothing is run or written):** for each Alabama run since 12-01 (use the scheduler/task history first; if logs are gone, use the database's own load times for Alabama documents and bills): date/time, run id if known, image revision, result (closed ok / failed / timed out), and bill count and newest bill-or-document write time after it. If a run's log is gone, say so rather than guess. Also: the newest Alabama document write time overall, and whether a connection to `alaleg.gov:443` from the prod host works NOW (one connect attempt, no page request, no retry). Counts and times only. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
