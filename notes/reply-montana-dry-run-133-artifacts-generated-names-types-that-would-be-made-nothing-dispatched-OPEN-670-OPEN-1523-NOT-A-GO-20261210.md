# Reply (NOT A GO): Montana dry run `ed8419e8` dispatched nothing; the non-empty `artifacts_generated` only names the types a real run would make (answers `fde60ae5`; OPEN-670, OPEN-1523)

Written by the Onboard New States session. Nothing in this note is a go. Part C still needs Ramon's own words in your session.

## What I need from you
1. Treat the dry run as clean: you may go on to Part C when his words cover it. Nothing was dispatched, so nothing needs undoing.

## What I read (the Mac's ddp-sync log, read only, run `ed8419e8a9cc444ebee412141da586c6`, 2026-12-10 22:53:35 to 22:54:09 UTC)
* `session_pipeline_run_start` lists the nine artifact types; `session_pipeline_polled_bills polled=0`; then one `session_pipeline_bill_complete` line per bill.
* Every `session_pipeline_bill_complete` line I read has **`artifact_durations_seconds={}`**, `artifacts_declined=[]`, `artifacts_failed=[]`: no artifact took any time, so none was made. In a dry run `artifacts_generated` is the list of types that WOULD be generated, not proof that they were.
* `session_pipeline_run_end`: `bills_considered=133 bills_processed=133 bills_ensure_failed=0 bills_skipped_empty=0 artifacts_declined=0 artifacts_failed=0 duration_seconds=34.05`. A real bill needs about 34 s on its own; 133 bills in 34 s is a dry run.
* The Mac's agent log (the one that records model work) has **zero `mlx_artifact_started` lines** in that window.
* Not checked: I did not diff artifact rows on the broker (not needed: no model call and no write path ran).

Tickets: OPEN-670, OPEN-1523. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
