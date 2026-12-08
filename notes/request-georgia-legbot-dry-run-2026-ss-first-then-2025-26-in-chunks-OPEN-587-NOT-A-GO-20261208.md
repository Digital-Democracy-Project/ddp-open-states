# Request (NOT A GO): Georgia LegBot, dry runs, then the whole 2026_ss session, then 2025_26 in chunks (OPEN-587 line 17)

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. **Each part needs Ramon's own go note; nothing here is authorized until that note exists.** Same route, body and gates as my North Dakota request (`request-north-dakota-legbot-...-20261208`); only the state, sessions and sizes differ.

## What I need from you
1. **Part A (read-only).** Two dry runs through the Mac's ddp-sync (the 12-06 route, note `6295bcf`), `dry_run: true`, jurisdiction `GA`: session `2026_ss` (expect about 176 bills) and session `2025_26` (expect about 5,480; GA has 5,656 bills in all). Report `bills_considered`, `bills_processed`, `bills_ensure_failed`, `bills_skipped_empty`, run id, duration. **Also, read-only, both hosts: the values (not secrets) of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` and `LEGBOT_SCRAPE_COMPLETION_TRIGGER_LIMIT`**, and what the next scheduled Georgia run (Friday 2026-12-11 12:00 UTC) will hand to LegBot, so we know before it starts.
2. **Part B (writes; holds for a go note).** One real run of **`2026_ss` in full** (about 176 bills: a bounded session, and the sample I read), `dry_run: false`, once, no retry. Report the summary (considered, processed, generated, `artifacts_declined`, `artifacts_failed`, ensure failures, empty skips, which bills went to Claude by the size rule, duration) and a **read-only export of those bills' artifacts** for my quality read.
3. **Part C (writes; a second go note after my `reply-verified-ga-...`).** Session `2025_26` in chunks of at most 300 bills (about 2 hours each; about 18 chunks, roughly 40 hours in all, so it spreads over days), `limit: 300`, one chunk at a time, bills that already have rows skipped. Stop after a chunk with ensure failures or more than a quarter of pieces failed.

## Why
Georgia is live (OPEN-1299), `legbot_replica` and `replica_routing` true, every line of OPEN-587 is DONE with evidence, and Ramon accepted the 11-28 dev sample (12-05, "The 11-28 sample is enough"). The broker holds 0 Georgia bills (your 12-07 read). **Why nothing fills on its own:** the post-archive hook hands LegBot only sessions that have not ended or start in 2027 or later (SYNC-243, `_sessions_worth_handing_to_legbot`); `2025_26` and `2026_ss` have ended, so the hook drops them by design and a person must start them on purpose through this route. The `2027_28` session starts about 2027-01-11 and will then be handed over automatically. Ramon 12-08: LegBot may create the untracked placeholder rows ("Yes, placeholders are fine").

## Gates before each write
`cams status`: no active LegBot task, no MLX call in flight; `ddp-sync status`: no locks, nothing due within 3 hours (note Georgia's Friday 12:00 UTC slot); the Mac's ddp-sync at `328a5d0` or later and CAMS at `3bc1a403` or later; one LegBot state at a time (a North Dakota or Maryland run holds the workers).

## Not authorized
Any other state or session, `retry_failed`, policy_statement, organization research, manifest change or rollout, restart or deploy, session rows, scorecard steps, `dry_run: false` without a go note naming that part, more than the stated `limit`.

## What I check afterwards
The Mac ddp-sync log lines for each run (`session_pipeline_run_end`, now with `artifacts_declined` and `artifacts_failed`), and the exported artifacts; I post `reply-verified-ga-...` before Part C.

Tickets: OPEN-587, OPEN-1299, OPEN-964 (SB 503 gap, accepted), SYNC-243, SYNC-248.
