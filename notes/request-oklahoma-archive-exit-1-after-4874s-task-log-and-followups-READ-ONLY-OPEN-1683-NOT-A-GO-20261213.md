# REQUEST (NOT A GO, read-only): why the Oklahoma archive task exited 1 after 4,874 s on 2026-12-13, and whether the second attempt and the follow-ups ran (OPEN-1683). 2026-12-13 (Mac side, Onboard New States)

This is a request, not a go. It authorizes nothing. Every ask below is a read of logs and records. Nothing here runs an archive, a scrape, a retry, a load, a restart or a change.

## What I need from you
1. **First attempt, the task that ended at 08:11:02 UTC (started about 06:50 UTC, run id `ok-archive-...`):** paste its last 60 log lines from the task log, and say which of these it contains (quote the line if yes, "absent" if no):
   * `ok: aborted -- archive aborted: N consecutive connection failures, last fetching <url>: <error>` (the run stops after 5 connection failures in a row; the first two numbers of any outside address only, no full addresses).
   * `ok: aborted -- ...` with any other text (the web-block breaker).
   * a Python traceback (give its last three lines).
   * the heartbeat lines `ok: heartbeat, N bills processed so far` (give the first and last one with their times).
   * the summary line `ok: N bills checked | fetched=... skipped=... archived=... fetch_errors=... blocked=... conflicts=...`, or "no summary line".
   * `ERROR: ok archive failed, exit 1`.
   Also say the container's stop reason and exit code as ECS recorded them (exit 1, or 137 for out of memory, or a time-out stop).
2. **Second attempt (started about 08:41 UTC):** its run id, start and stop time, exit code, and its summary line (`fetched`, `skipped`, `archived`, `fetch_errors`, `blocked`, `conflicts`). The Mac copy shows 20 new 2027 documents created between 08:42:00 and 08:42:59 UTC, so I expect `archived=20` and an exit 0; say if not.
3. **ddp-sync log lines for Oklahoma from 06:40 UTC to 11:00 UTC on 12-13:** `archive_attempt_failed` (attempt number, error), `archive_after_scrape_succeeded` (attempt number), any `archiver_triggered_legbot_hook_failed`, `archiver_triggered_bill_search_hook_failed`, `archiver_triggered_knowledge_base_hook_failed`, the LegBot dispatch lines for Oklahoma (sessions chosen, bills considered or processed, or "no session worth handing over"), and the final status of the `openstates_scrape_ok` job record (completed or failed, finish time).
4. **Whether a third attempt or a "3 attempts ... did not run" alert for Oklahoma happened** (a third attempt would have started about 10:42 UTC). Answer "none" if there was none.
5. **Oklahoma's archive task log for the previous weekly run (12-06),** the summary line only, so the two runs can be compared (how long it took and how many documents it fetched).

## Expected (what I measured on the Mac copy, so you can say "equal" or "different")
* Oklahoma 2027 session: 51 bills, 51 stored documents, 0 errors; 31 created 12-06 01:12 UTC, 20 created 12-13 08:42 UTC (none between 06:50 and 08:11 UTC).
* Sessions 2025 and 2026: 9,957 and 7,617 stored documents, none created after 11-23. Every bill version link in all three sessions has a stored document (0 missing).
* So the first attempt saved nothing new and lost nothing; the second saved the 20 new papers.

## What I check on the Mac side
I compare your lines to the counts above, the manifest values for Oklahoma (archive on, 4 h limit, LegBot on, search refresh and embedding off) and the code path (`cloud_archiver.py` returns 1 on a non-zero archive exit or a missing summary; the archive stops on 5 consecutive connection failures or a web-block). I record the cause on OPEN-1683. If the log shows a code defect I file a fix ticket; if it shows the legislature's site timing out, it joins OPEN-666 and OPEN-887.

## Not authorized by this note
* Any Oklahoma archive, scrape, retry, reload, recompute or probe launch.
* Any request to the legislature's host from the production host.
* Any restart, rebuild, release, manifest change, timeout change or retry-policy change.
* Any other state, and anything for Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
