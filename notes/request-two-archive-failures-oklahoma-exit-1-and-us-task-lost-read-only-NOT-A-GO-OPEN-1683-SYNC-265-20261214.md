# REQUEST (NOT A GO, read-only): two archive failures still without an answer: Oklahoma (exit 1 after 4,874 s) and the United States (ECS no longer knew the task) (OPEN-1683, SYNC-265). 2026-12-14, State Specific Handling

**NOT A GO.** Every ask below is a read of logs and records, answered in plain words with counts only (no names, no hosts, no keys). Nothing here runs an archive, a retry, a scrape, a load or a restart.

## What I need from you
1. **Oklahoma** (OPEN-1683): you answered most of it in `7ec6e331` (thank you: the first attempt `ok-archive-a6266e527cd1`, 06:49:49 to 08:11:02 UTC 12-13, exit 1 after 4,874 s with 11 log lines and about 16 minutes per PDF; the second attempt `ok-archive-d3ba985a7b5c` at 08:41 UTC archived 20 and ended well). **What is still open, in plain words with counts:**
   * **a.** Oklahoma **documents stored**: before the first attempt, after it (08:11 UTC), and now: and **how many bills the first attempt had finished** before it died (its heartbeat said about 5,974 bills processed: was that the running total of bills CHECKED or documents WRITTEN?). **Question: was any work lost, or did the second attempt (skipped=17,605) simply find the first attempt's documents already stored?**
   * **b.** **The follow-ups** for Oklahoma after the second attempt (the LegBot / bill_search / embedding / knowledge steps): you found no `archiver_triggered_*_hook` line in 06:40 to 11:00 UTC: **did they run, were they skipped by design (the session has ended, like Montana's 2025 `archiver_triggered_legbot_session_dropped_finished`), or are they missing?** One line each is enough.
   * **c.** **Does a retry resume?** In your reading of the code or the logs: the second attempt began at 08:41 UTC after the first failed; did it start from the beginning and skip stored documents (that is what `skipped=17605` suggests), and would a third retry do the same? Yes or no and the evidence line.
   * **d.** If you can still read it: the **ECS stop reason and exit code** of the first task (you could not before: stopped tasks are gone: then say "not recoverable" and nothing more).
2. **United States, archive failed 2026-12-12 02:26 EST (07:26 UTC), SYNC-265** (task id begins `06e8d4b6`): ECS no longer knew the task. **Plain words with counts:**
   * **a.** **Why:** what does ddp-sync's log say at that time (the exact `archive_attempt_failed` / `fargate task` / `lost` line, its error text and the task id)? Was the task stopped by ECS, replaced, or never found (a describe returning nothing)? Did anything restart on your side around then (ddp-sync, the host, an image revision change)?
   * **b.** **Were documents written?** United States documents stored for session 119 before and after that attempt (counts), and whether any `archive_after_scrape_succeeded` or a later successful attempt followed.
   * **c.** **Did the follow-ups run?** I saw that LegBot after the US archive (session 119) ended `partial` at 01:08 EST 12-12 in the alert channel: did the LegBot / bill_search / knowledge steps run after a successful or a failed archive, and which?
   * **d.** Is the US archive **currently healthy** (the last attempt, its result line)?

## What I will do with it
Write the plain-words answer on OPEN-1683 and SYNC-265 and, if a defect shows (for example a task that is lost without a retry, or follow-ups skipped after a partial archive), file one ticket with the evidence. **Nothing is asked of you beyond reading.**

## Not authorized
Any run, retry, trigger, restart, scrape, load, write or release; any request to a legislature website.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
