# REQUEST (READ ONLY, NOT A GO): the Massachusetts clean-text trial task has been RUNNING for 3 hours with no report: two read-only checks that tell "slow" from "stuck"

## What I need from you (read-only: no stop, no restart, no trigger, no write)
1. **Is the task's database connection still working?** Run the read-only query below once now, and once again about 10 minutes later, on the RDS side, and report the two rows (counts, times and state words only; no query text, no host, no login):
   `SELECT pid, state, wait_event_type, wait_event, now() - backend_start AS connected_for, now() - state_change AS since_last_change FROM pg_stat_activity WHERE datname = <the production data service database> AND backend_start BETWEEN '2026-12-17 22:04:00+00' AND '2026-12-17 22:10:00+00';`
   **How to read it:** `refresh-extraction` asks the database for each bill's documents in turn, so a working task shows `since_last_change` of seconds to a few minutes and a changing value between the two reads; **a value that is hours and not changing means the task is stuck inside one document (a very large PDF or comparison) or on the network**, not slow in the normal way. If no row matches, say so.
2. **The task's log stream** (`/aws/ecs/ddp-scrapers`, the stream of task `cc0322376f724636a83db75bf77724ff`): the number of lines since 22:04:06 UTC and the text of the LAST line (this runner prints nothing until its one end line, so zero lines is normal; a traceback or an error line is not).
3. **Only if still RUNNING at 05:00 UTC** (7 hours): report the same two reads again and wait for the dev's word. **Please do not stop the task** on your own: the wait has no stall rule and a hard stop at 12 hours (`max_wait_seconds: 43200`, so about 10:04 UTC).

## Why (plain words)
The trial is `refresh-extraction ma --dry-run` (ECS task `cc0322376f724636a83db75bf77724ff`, `ddp-scrapers:215`, 1 vCPU / 2 GB, started 22:04:06 UTC; your report `41f9da40`). From the code: it re-reads every stored Massachusetts document from S3 (12,432 documents on 12,003 bills of the 194th, 12,036 PDFs and 396 pages; 97 are the scans), re-extracts the text and, for the 417 bills with two documents, recomputes the comparison; it prints NOTHING until one final line, so silence is normal. **But your Virginia trial did 25,765 documents and 14,045 comparisons in under 35 minutes (`fe1042f`); Massachusetts has 12,432 documents, so 3 hours is far longer than that yardstick.** The likely slow parts are 157 very large documents (up to 7 million characters, 50,000 lines) and the comparison of a few very long bills (H 5555 and H 4240: about 12,000 lines each); an out-of-memory stop would have ended the task, so "still RUNNING" only means alive. The two reads above show whether it is still moving.

## Not authorized by this note
Stopping, restarting or re-running the task; any save (`--commit`); any other state; any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
