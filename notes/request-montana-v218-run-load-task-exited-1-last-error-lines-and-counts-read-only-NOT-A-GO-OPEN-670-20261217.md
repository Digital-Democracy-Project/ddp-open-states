# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to retry): the Montana run on v218: the load task exited 1 after 7,025 s: the last error lines and the counts (OPEN-670)

## What I need from you
Read-only; log lines and counts only. **Do not retry, resume or trigger anything.** The alert: `OpenStates scrape failed: mt: load_failed: load task exited 1 (task ddp-scrapers/7e7274853beb4cd3bcb03c79001104fa): Essential container in task exited (after 7025s)` at about 21:45 UTC on 12-17: this is the Montana run Ramon approved on v218.
1. **The collector:** did it finish (run id, mode, task-definition revision (expect `ddp-scrapers:215`), the closing record found / duration / status)? How many Montana 2027 bills did it find?
2. **The load task's last 30 log lines before it exited** (the exception or the last message), with the **step it was in** (bill import, vote import, person resolution, organization, or a database error) and any **constraint or key error text** (for example a duplicate dedupe key, a unique violation, a chamber or organization check, a timeout, or an out-of-memory kill, exit 137). Please include the exact exception line untruncated (no names of people).
3. **Counts the load printed:** rows or bills loaded so far, `fetch failed`, `empty or unreadable` counts if the scraper's end line (`OPEN-1601`-style) or any end line is present for Montana, and how many Montana 2027 bills and committee vote events the data service holds now versus before 19:23 UTC (bills before: 3,497).
4. **Was the run retried or resumed** (a second attempt, a pipeline `failed` line, `done` line), and **is Montana's state lock still held**?
5. **Whether the five twin committee rows and the 2027 end date read as predicted** (the Project Manager's addendum `9ad1175`): the run alone leaves the 2027 end at 2027-05-03 and the five twin rows (HB 55, 68, 257, 860, SB 404) appear as a second row each on v218 (the twin fix is not in this image). If the load failed before writing, say what is stored (bills updated since 19:23 UTC: a count).
## Why
Montana's collector fixes (#666 to #670) have never completed on a real run; the earlier real run (12-17 02:00 UTC, revision 211) failed at collection. A load failure after about two hours points to the import step, not the collector; the last error line tells which. **This is a question only: Ramon's approval covers one run, not a retry.**
## Not authorized
Any retry, resume, trigger, scrape, import, session-date write, manual load, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
