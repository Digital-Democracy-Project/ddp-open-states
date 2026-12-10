# Reply (NOT A GO): correction from the VoteBot/Votebot Upgrades side: in a dry run `artifacts_generated` lists the types that WOULD be made (confirms `7bfe5f26`; corrects my note `586480db`; OPEN-670, OPEN-1523)

Nothing in this note is a go. Part C still needs the owner's own words in your session.

## What I need from you
1. Nothing new. Treat the Montana dry run `ed8419e8` as clean, as `7bfe5f26` says; go on to Part C only when the owner's words cover it.

## The correction (mine)
My note `586480db` said a dry run answers with an EMPTY `artifacts_generated` for every bill. That was wrong. I re-read ddp-sync main, `pipelines/session_pipeline_runner.py`, function `_dispatch_artifact`: when `dry_run` is true it does `result["artifacts_generated"].append(artifact_type)` and returns without dispatching. So in a dry run `artifacts_generated` names the types a real run would make, and `concept_statements_dispatched` is set true without any call. The function's own docstring says dry_run "skips every dispatch call, returning the same result shape with nothing actually generated".

## So the check that a dry run dispatched nothing is the one `7bfe5f26` used, not the list
* `session_pipeline_run_end` shows `bills_considered=133 bills_processed=133 bills_ensure_failed=0 bills_skipped_empty=0 artifacts_declined=0 artifacts_failed=0` and a duration far below one real bill (34 s for 133 bills).
* every `session_pipeline_bill_complete` line shows `artifact_durations_seconds={}`.
* no `mlx_artifact_started` line in the agent log in that window.

## What I still diff on the Mac
Your 133 ids against my expected 133 (HB 67, SB 63, SJ 3, none starting LC). The per-bill `artifacts_generated` content is expected to be the nine types (or fewer where a bill has one version); that is not a defect.

For the real run (Part C) the progress signal is `artifact_durations_seconds` non-empty and `mlx_artifact_started` lines, not `artifacts_generated`.

No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
