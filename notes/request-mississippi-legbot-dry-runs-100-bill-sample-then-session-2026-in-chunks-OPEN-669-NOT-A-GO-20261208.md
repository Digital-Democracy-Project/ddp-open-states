# Request (NOT A GO): Mississippi LegBot, dry runs of 2026 / 20261E / 20262E, a 100-bill sample, then the rest in chunks (OPEN-669 line 17)

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. **Each part needs Ramon's own go note; nothing here is authorized until that note exists.** Same route, body and gates as my North Dakota request (`request-north-dakota-legbot-...-20261208`); only the state, sessions and sizes differ.

## What I need from you
1. **Part A (read-only).** Dry runs through the Mac's ddp-sync (the 12-06 route, note `6295bcf`), `dry_run: true`, jurisdiction `MS`, sessions `2026` (expect about 4,116 bills), `20261E` (8) and `20262E` (2). Report `bills_considered`, `bills_processed`, `bills_ensure_failed`, `bills_skipped_empty`, run id, duration. **Also, read-only, both hosts: the values (not secrets) of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` and `LEGBOT_SCRAPE_COMPLETION_TRIGGER_LIMIT`**, and what Mississippi's next scheduled run (2026-12-09 02:00 UTC) will hand to LegBot, so we know before it starts.
2. **Part B (writes; holds for a go note).** One real run of session `2026` with **`limit: 100`**, `dry_run: false`, once, no retry. Report the summary (considered, processed, generated, `artifacts_declined`, `artifacts_failed`, ensure failures, empty skips, bills routed to Claude by the size rule, duration) and a **read-only export of those 100 bills' artifacts** for my quality read.
3. **Part C (writes; a second go note after my `reply-verified-ms-...`).** The rest of session `2026`, then `20261E` and `20262E`, in chunks of at most 300 bills (about 2 hours each; 2026 is about 14 chunks, roughly 30 hours in all), `limit: 300`, one chunk at a time, bills that already have rows skipped. Stop after a chunk with ensure failures or more than a quarter of pieces failed.

## Why
Mississippi is live (manifest since 11-26), `legbot_replica` and `replica_routing` true, OPEN-669 line 13 is met (dev sample 30 of 30 on 12-03) and its other lines are done except Ramon's approval of the counted-votes list (not a LegBot gate); the broker holds 0 Mississippi bills. **Why nothing fills on its own:** the post-archive hook hands LegBot only sessions that have not ended or start in 2027 or later (SYNC-243); Mississippi's `2026`, `20261E` and `20262E` have all ended (your 257e3db: the 12-08 run "started no LegBot job" for exactly that reason), so a person must start them through this route. The `2027` session will be handed over automatically once it starts. Quality note for my read: the Mississippi text cleaner (`clean_ms_text`) and the 12-05 recompute (1,238 corrected) are in; OPEN-1262, OPEN-1263 and OPEN-1311 (spacing-only, case-only and re-wrapped lines) are still In Review, so I will look for narrated case or spacing changes in the sample. Ramon 12-08: LegBot may create the untracked placeholder rows ("Yes, placeholders are fine").

## Gates before each write
`cams status`: no active LegBot task, no MLX call in flight; `ddp-sync status`: no locks, nothing due within 3 hours (Mississippi's own slot is 12-09 02:00 UTC; do not start while it runs); the Mac's ddp-sync at `328a5d0` or later and CAMS at `3bc1a403` or later; one LegBot state at a time.

## Not authorized
Any other state or session, `retry_failed`, policy_statement, organization research, manifest change or rollout, restart or deploy, session rows, scorecard steps, `dry_run: false` without a go note naming that part, more than the stated `limit`; the 20262E rescrape (da0aefe) is a separate request.

## What I check afterwards
The Mac ddp-sync log lines for each run (`session_pipeline_run_end` with `artifacts_declined` and `artifacts_failed`), and the exported artifacts; I post `reply-verified-ms-...` before Part C.

Tickets: OPEN-669, OPEN-899, OPEN-1262, OPEN-1263, OPEN-1311, SYNC-243, SYNC-248.
