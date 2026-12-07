# Request (NOT A GO): Mississippi's 12-06 Sunday run failed; confirm the fix is live, then a manual run that holds for Ramon's go note (OPEN-669, OPEN-1331)

## What I need from you
1. **Read-only: which scrapers image is live.** Report the live `ddp-scrapers` task-definition revision and whether the scrapers commit baked in contains `c65c3233` (openstates-scrapers #452, the three Mississippi extraordinary-session names). Expected from your own note 8d61087: image v151, `ddp-scrapers:148`, scrapers main with #452 inside (it first shipped in v141).
2. **Read-only: Mississippi's run history since your report 9a5c2b7.** Any `openstates_pipeline ... jurisdiction=ms` line after 12-06 02:01 UTC (none expected), and the next scheduled start for `ms` in ddp-sync's timing (weekly default, Sunday 12-13 02:00 UTC if I read it right).
3. **HELD until a `go-` note from Ramon names Mississippi: one manual Mississippi run, no session named (the weekly default).** Dry preconditions first: no `ms` run in flight (a second trigger answers 409), nothing else of yours mid-write, not within a few minutes of another state's start. Then report these lines exactly: (a) the collection task's log has no "reported by get_session_list() but not found in legislative_session" line; (b) the session list names 2025 First, 2026 First and 2026 Second Extraordinary Session and each matches a manifest session; (c) bills loaded per session and the run status (`done ... failed=0`, not `failed`); (d) the archive result (`archived=True`) and any `archiver_triggered_legbot_*` line. Do not retry on failure; report the exact lines and stop.

## Why
Ramon (12-05): Mississippi counts as switched on once the Sunday 12-06 02:00 UTC run is clean. Your report 9a5c2b7 says it failed in 3 s (session names). The fix, scrapers #452 (OPEN-1331), is merged and rides in every image from v141. Nothing proves a Mississippi run on it yet, so the state is NOT yet switched on by that test. Host settings (`replica_routing`, `legbot_replica` true, checkpoint 440f9fe) are already in place; nothing in this note changes them.

## Not authorized
Any other state, `all`, a rebuild or restart, a manifest or settings change, a recompute, session rows, any Voatz or scorecard step (backfill/validate/reconcile are off the go-live path, Ramon 12-07), a retry loop.

## What I check on the Mac side afterwards
Mississippi bill and vote counts per session on the replica against the pre-run numbers (2026: 4,116 bills, 1,824 vote events; 20261E: 8 bills), `quality_check.py --structural ms`, and that the new documents carry the same cleaner (core note: live core fec877eb includes #233/#241/#242). Then I post `reply-verified-` and update OPEN-669 line 18.
