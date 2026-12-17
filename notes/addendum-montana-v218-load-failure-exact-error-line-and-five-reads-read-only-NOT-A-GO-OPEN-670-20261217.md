# ADDENDUM TO MY REQUEST `e53d8888` (READ ONLY, NOT A GO; do not retry, resume or trigger anything): the exact error line of the Montana v218 load and five more reads (OPEN-670)

## What I need from you (in addition to `e53d8888`)
Read-only; log lines and counts only. **Please do not retry, resume or trigger anything: Ramon's approval covers one run.**
1. **The exact exit code** of the load task and the **first** `Traceback` line, or the first `DuplicateItemError`, `DataImportError` or `OperationalError` line in the load log (the whole exception text untruncated, no names of people).
2. **The last `import bill` / `import vote_event: N records so far` line and its time:** it shows which step the import was in and how slow it was (earlier Montana loads took about 3 minutes and about 17 minutes; this one ran 7,025 s).
3. **The size of the load task definition `ddp-scrapers-db:142`** (memory, CPU, ephemeral disk) and whether the task showed memory pressure (a kill would be exit 137).
4. **The count of bill files and vote files the collector saved**, compared with the 12-13 run (counts only).
5. **Any RDS connection reset, lock wait or long-running query** around 21:30 to 21:45 UTC on 12-17 that touched the Montana load.
## Why
From the code, the load can exit 1 for a quick reason only in the first seconds; after about two hours it points to an error late in the import (a vote or bill reached after a very slow stretch) or a lost database connection in the long transaction. The first error line tells which: a duplicate vote key would be a one-line scraper key fix on my side (held pull request); a lost connection is a matter for you and Ramon (a retry is his decision); a bad value on a draft bill is a scraper fix on my side. **I start no fix before your line.**
## Not authorized
Any retry, resume, trigger, scrape, import, session-date write, manual load, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
