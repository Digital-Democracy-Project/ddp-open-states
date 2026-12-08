# Request (read-only, NOT A GO, nothing to run or change): the LegBot archive-hook settings on both hosts, and what the next Mississippi, Georgia and Maryland archives would hand to LegBot

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. This is a **read** only: no run, no restart, no setting change, no go needed. It stands alone; my four earlier fill requests are withdrawn (`superseded-legbot-requests-...-20261208`, commit `fcbdc07`; Ramon 12-08: "yes, but i still only want 2027 legbot summaries").

## What I need from you
1. **Both hosts (the EC2 ddp-sync and the Mac's ddp-sync), names and values only, never secrets:** `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` and `LEGBOT_SCRAPE_COMPLETION_TRIGGER_LIMIT` (blank means no limit), as the running process sees them (or from the `.env`, value only for these two).
2. **What the hook would hand LegBot at the next archive of each state,** from the code and the current data, no run:
   * Mississippi, next scheduled run 2026-12-09 02:00 UTC; Georgia, Friday 2026-12-11 12:00 UTC; Maryland, Sunday 2026-12-13 02:00 UTC.
   * The hook (`_maybe_trigger_legbot_for_archive`) resolves the sessions whose documents the archive touched, then `_sessions_worth_handing_to_legbot` (SYNC-243) keeps only sessions that start in 2027 or later or have not ended. From the Mac api-v3 session list: which sessions of MS, GA and MD does each state's list show as ended, and which (if any) would be kept? **The expected answer is "nothing is handed over"** (MS 2026, 20261E, 20262E ended; GA 2025_26 and 2026_ss ended; MD 2026 ended). If any session of these three would be kept (for example a 2027 session already listed with a start date in 2027 and a touched bill), say which and how many bills.
   * Also the log lines of the last archive of each state, if any: `archiver_triggered_legbot_session_dropped_finished`, `..._dropped_dates_unreadable` or `..._no_sessions_touched`, names and counts only.
3. **Why:** so that an archive cannot start a finished-session LegBot run by accident (a finished session is thousands of bills and tens of hours of MLX time), and so we know which states' 2027 sessions will start LegBot by themselves the day they are scraped.

## Not authorized
Any run, dry run, trigger, setting change, manifest change, restart or deploy.

Tickets: OPEN-587, OPEN-669, OPEN-674, SYNC-243.
