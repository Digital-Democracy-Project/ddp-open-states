# REQUEST (READ ONLY, NOT A GO): the closing lines of Oklahoma's failed run and of its next nightly run (OPEN-666, OPEN-146)


## What I need from you
1. For Oklahoma run `ok-f19e09558913` (the 12-16 02:00 UTC nightly, failed at 02:16:12 UTC after 972 s, exit 1): the last ~40 lines of the scraper task's own log. I need the closing record (the JSON line with `status`, `mode`, `duration_s`), the final traceback, and the exit code.
2. From the same log, the two lines the scraper prints for exactly this question: the `OK egress address` line and every `OK connection error ... after N s` line (the address value may be cut to its first two groups; I need the seconds, not the address).
3. From the same log, the start-of-task connection test line for the legislature's bill-system address (status or error, seconds).
4. Which scraper task-definition revision that run used (the start line in ddp-sync's log), so I know if the 5-attempt `url_xpath` retry (OPEN-1723) was in it.
5. For the next Oklahoma nightly (12-17 02:00 UTC, if it ran): its run id, collector end time, and closing record, in the same form (one line each: run id, start, end, `status`, `found` or the error class, exit code). If it did not run, say so.
6. Say in one line whether each failure is a timeout, a 403/429, or a KeyError/parse error.

## Why
Oklahoma's last three cloud failures were all a connect timeout to the legislature's site, while the same site answered from a normal client. I cannot tell from notes whether that is a short outage or a drop of our cloud address, and the go package for the Oklahoma 2025 re-read depends on it. The scraper already logs what separates the cases; I only need those lines.

## Not authorized
Any retry, trigger, probe, scrape, restart, schedule change, or write. Reads of the task logs only. Counts, ids, times and error class only; no addresses, no page bodies.

## What I check afterwards
I will put the verdict on OPEN-666 and say whether the 2025 re-read can be asked for now.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
