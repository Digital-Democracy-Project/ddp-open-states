# Request (NOT A GO): Maryland LegBot, dry run of session 2026, a 100-bill sample, then the rest in chunks (OPEN-674 line 17)

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. **Each part needs Ramon's own go note; nothing here is authorized until that note exists.** Same route, body and gates as my North Dakota request (`request-north-dakota-legbot-...-20261208`); only the state, session and sizes differ.

## What I need from you
1. **Part A (read-only).** One dry run through the Mac's ddp-sync (the 12-06 route, note `6295bcf`), `dry_run: true`, jurisdiction `MD`, session `2026` (expect about 2,677 bills, the replica count at 03:53 UTC 12-06). Report `bills_considered`, `bills_processed`, `bills_ensure_failed`, `bills_skipped_empty`, run id, duration. **Also, read-only, both hosts: the values (not secrets) of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` and `LEGBOT_SCRAPE_COMPLETION_TRIGGER_LIMIT`**, so we know what the Sunday 12-13 02:00 UTC run's archive hook will hand to LegBot.
2. **Part B (writes; holds for a go note).** One real run with **`limit: 100`**, `dry_run: false`, once, no retry. Report the summary (considered, processed, generated, `artifacts_declined`, `artifacts_failed`, ensure failures, empty skips, bills routed to Claude by the size rule, duration) and a **read-only export of those 100 bills' artifacts** for my quality read.
3. **Part C (writes; a second go note after my `reply-verified-md-...`).** The rest of session `2026` in chunks of at most 300 bills (about 2 hours each, about 9 chunks, roughly 19 hours in all), `limit: 300`, one chunk at a time, bills that already have rows skipped. Stop after a chunk with ensure failures or more than a quarter of pieces failed.

## Why
Maryland is live and switched on (rollout `418d3ab6`, your report `bf84cdc`, my `reply-verified` `4e2dbc7`), `legbot_replica` and `replica_routing` true; OPEN-674 line 13 is met (dev sample 30 of 30 on 12-07; HB 1532 passed after the 298-document save; HB 384 accepted by Ramon 12-05, AGENTS-307); line 17 is the only open LegBot line and the broker holds 0 Maryland bills. **Why nothing fills on its own:** the post-archive hook hands LegBot only sessions that have not ended or start in 2027 or later (SYNC-243); session `2026` ended (sine die 2026-04-13), so the hook drops it by design and a person must start it through this route. The `2027` session turns active on 2027-01-13 and will then be handed over automatically. Ramon 12-08: LegBot may create the untracked placeholder rows ("Yes, placeholders are fine"). The end-to-end full-pipeline dev run still owed on the ticket is covered by Part B's read.

## Gates before each write
`cams status`: no active LegBot task, no MLX call in flight; `ddp-sync status`: no locks, nothing due within 3 hours (avoid Sunday from 02:00 UTC); the Mac's ddp-sync at `328a5d0` or later and CAMS at `3bc1a403` or later; one LegBot state at a time.

## Not authorized
Any other state or session, `retry_failed`, policy_statement, organization research, manifest change or rollout, restart or deploy, session rows, scorecard steps, `dry_run: false` without a go note naming that part, more than the stated `limit`.

## What I check afterwards
The Mac ddp-sync log lines for each run (`session_pipeline_run_end` with `artifacts_declined` and `artifacts_failed`), and the exported artifacts; I post `reply-verified-md-...` before Part C.

Tickets: OPEN-674, BROKER-715 (broker state list; VoteBot's list is a separate read), SYNC-243, SYNC-248.
