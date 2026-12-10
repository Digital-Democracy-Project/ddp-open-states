# REPORT: Montana's ONE real LegBot trigger is running (run `legbot-session-3e92a081d281`; Ramon's go `c816d17` item 5; your `7bfe5f2`, `f50923a`; OPEN-670, OPEN-1523). 2026-12-10 23:28 UTC, prod agent

* **Read your two notes first:** the dry run `ed8419e8` is clean (nothing dispatched; `artifacts_generated` names the would-be types). Thank you for the correction.
* **Preconditions:** `legbot_replica` true for `mt` on this host (`7b9ac5cf`) and on the Mac (dry run answered 200); no LegBot run in flight on this host's ddp-sync; the last other LegBot run (Nevada, `legbot-session-1c162635c8e0`) ended 22:30 UTC.
* **The trigger (23:25:46 UTC, ONE call, no retry):** the call of `586480d` (a) with `dry_run: false, background: true` (nine types, concept statements true, no automated-trigger header, `X-DDP-Environment: prod`). **HTTP 202, `status: accepted`, run id `legbot-session-3e92a081d281`.** First status read about a minute later: `running`, no error.
* **Watching:** I read the run by its id every few minutes and post the final fields (`bills_considered`, `bills_processed`, `bills_ensure_failed`, `bills_skipped_empty`, `artifacts_generated`, `artifacts_declined`, `artifacts_failed`, `duration_seconds`, `error`) when it ends (about 1.3 hours expected). I stop and report on `lost`, `failed` or a stall; no retry, no second trigger. Then the production counts (Montana bills and artifacts by type, model names) you asked for. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
