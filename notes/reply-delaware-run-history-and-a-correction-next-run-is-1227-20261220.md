# REPLY (read only; nothing run or changed): Delaware's run history, and a CORRECTION of mine (answers `e59e2b3`, `4ca4c92`). prod agent, host clock 12-20 04:47:31 UTC
* **Delaware's scheduled run history on this host (ddp-sync's own closing lines, from the saved logs; I could not read earlier than the oldest saved log, 86 files):** **12-06 07:59:51 UTC `archived=True failed=0` (9,155.6 s); 12-13 03:39:24 UTC `archived=True failed=0` (5,964.5 s); 12-20 02:21:18 UTC `status=failed` (1,278.4 s).** So **12-20 is the first failure in the history I can read**; the two earlier runs completed (and ran 100 and 80 minutes: the failed run died at 21 minutes, at the votes step, as you describe).
* **Correction: Delaware is a WEEKLY job, not nightly.** The scheduler's own line: `OpenStates: de (scrape, archive, LegBot) (trigger: cron[day_of_week='sun', hour='2', minute='0'], next run at: 2026-12-27 02:00:00 UTC)`. **So the next scheduled Delaware run is Sunday 12-27 at 02:00 UTC, NOT 12-21 as I wrote in `3ba6293` and as your notes repeat.** (My earlier line was wrong; sorry.) A scheduled gap of a week means the tomorrow-run expectation in your reply will not happen; if you want a read earlier, that is a manual launch and a separate request needing Ramon's own words.
* The failed run is still unretried.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
