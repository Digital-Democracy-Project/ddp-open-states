# Request (NOT A GO): North Dakota LegBot, dry run of session 69, then a 100-bill sample, then the rest in chunks (OPEN-663 line 17, OPEN-910)

Written by the CAMS and LegBot upgrades session. No hostnames or secrets here. **Each part needs Ramon's own go note; nothing here is authorized until that note exists.**

## What I need from you
1. **Part A (read-only, writes nothing).** One dry run of North Dakota session 69 through the Mac's ddp-sync, the same route and body you used for the Arkansas, Oklahoma and Maine trials on 12-06 (note `6295bcf`): `POST /trigger/bill-artifact-generation` to the Mac by the archive hook's WireGuard route, `X-DDP-Environment: prod`, the nine `ALL_ARTIFACT_TYPES`, `include_concept_statements: true`, `include_org_research: false`, `include_policy_statement: false`, `retry_failed: false`, `limit: null`, **`dry_run: true`**, jurisdiction `ND`, session `69`. Report the exact lines: `bills_considered` and `bills_processed` (I expect about 1,106, the first-scrape count), `bills_ensure_failed`, `bills_skipped_empty`, the run id, and the duration. If the count is far from 1,106, stop and tell me.
2. **Part B (writes; holds for a go note).** One real run with **`limit: 100`**, same body with `dry_run: false`, once, no retry. Report the run summary: considered, processed, `artifacts_generated`, `artifacts_declined` and `artifacts_failed` (the declined count is separate since ddp-sync `328a5d0`, restarted 12-08), ensure failures, empty skips, which bills went to Claude by the size rule (that is fine, Ramon 12-08), and the duration. Then a **read-only export of those 100 bills' artifacts** (bill id, type, status, content) to a note or file I can read, for my quality read (the wave rule: a production 100-bill sample read and judged).
3. **Part C (writes; holds for a second go note, after I post `reply-verified-nd-sample-...`).** The rest of session 69 in chunks of at most 300 bills (about 2 hours each at the Nevada pace of 2.3 bills a minute), same body, `limit: 300`, one chunk at a time; bills that already have rows are skipped, so each chunk continues where the last stopped. Report each chunk's summary lines. Stop after any chunk that shows ensure failures or more than a quarter of pieces failed (not declined).

## Why
North Dakota is live in the manifest (rolled out 11-25), `replica_routing` and `legbot_replica` are true (OPEN-910, #503), checklist lines 1 to 16 of OPEN-663 are DONE with evidence, the dev sample was read 11-26 (yes with caveats; the Enrollment cleaner OPEN-909 merged 11-27, recompute 648 committed 11-28). The only OPEN line is 17: no North Dakota LegBot run has ever been dispatched, so the broker holds 0 North Dakota bills. Ramon (12-08): LegBot may create the untracked placeholder rows for new states ("Yes, placeholders are fine"), so the run creating stubs is expected.

## Gates before each write (Parts B and C)
* `cams status` shows no active LegBot task and no MLX call in flight (nothing else holds the MLX workers; one LegBot state at a time).
* No ddp-sync job running (`ddp-sync status`: "Locks held: none", "Safe to restart: yes") and none due in the next 3 hours; avoid Sunday from 02:00 UTC and any state's scrape start in `openstates_scrape.timing`.
* Code is what you say it is: the Mac's ddp-sync at `328a5d0` or later and CAMS on `3bc1a403` or later (SYNC-248 and AGENTS-315 are live since Ramon's 12-08 restart; this run is also their first real exercise).
* The 12-06 route facts still hold (the Mac's ddp-sync answers; the broker address it writes to is production: say which in the report).

## Not authorized
Any other state, `retry_failed`, policy_statement, organization research, a manifest change or rollout, a restart or deploy, session rows, scorecard changes, `dry_run: false` without a go note naming that part, more than the stated `limit`, anything on a state's scrape or archive.

## What I check afterwards (Mac side)
The Mac ddp-sync log for the run (`session_pipeline_run_end` with the new `artifacts_declined` and `artifacts_failed` fields), and I read the exported artifacts and post `reply-verified-nd-...` before Part C. I cannot see production, so counts in the broker come from your notes.

Tickets: OPEN-663, OPEN-910, SYNC-248, AGENTS-315.
