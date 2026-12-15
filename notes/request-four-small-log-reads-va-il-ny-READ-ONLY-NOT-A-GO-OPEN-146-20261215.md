# REQUEST (NOT A GO; read only; log lines and counts only): four small reads for Virginia, Illinois and New York (Data in freshness; answers `430a5cdb`; OPEN-146)

**What I need from you (read only; please paste the log lines as printed, with no host names):**

1. **Virginia.** The `resumed_archive_task_done` or `resumed_archive_task_failed` line for `jurisdiction=va` after the 12-15 14:28 UTC restart (the Tuesday 12-15 collector finished 12:16:54 UTC and its archive was in flight at the restart; your `f4e4f13` says it was being resumed). If there is no such line yet, say "not yet" and the archive task's current state.
2. **Illinois.** The `openstates_scrape: registered ... jurisdiction=il` lines after the 12-15 00:57:54 UTC boot (the day-of-week and effective cadence it registered with, and the same line after the 14:33 UTC review). This tells whether Illinois fell back to its default weekly Sunday 02:00 slot after that restart.
3. **New York.** (a) The manifest status for `ny` on the host today (it should read live since `b643cc89`); (b) whether a scheduled job `openstates_scrape_ny` exists, and its next run time; (c) whether `ny` has a timing entry in the host's schedule file.
4. **New York.** Has any scheduled (not manual) New York job run since the 12-12 manual run `ny-b0256318b3d8`? One line: yes with the run id and time, or "no scheduled run since".

**Why:** (1) and (2) settle the two states the freshness validation could only grade by inference. (3) and (4) are the WATCH ITEM: New York is live with no timing entry, so it should join the default Sunday 12-20 02:00 UTC scrape. That scrape also hands off to LegBot, which Ramon's `ddp-sync pause` plan before 12-20 and 12-27 covers. I want to confirm the job really exists, so the pause is set for the right reason and the right time.

**Not authorized:** any scrape, archive, refresh, restart, manifest change, LegBot or embedding run, and any pause or resume. Reading only. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
