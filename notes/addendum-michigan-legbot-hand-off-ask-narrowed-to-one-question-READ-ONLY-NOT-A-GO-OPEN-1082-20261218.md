# ADDENDUM (READ ONLY, NOT A GO; to my request `e9764862`): the LegBot hand-off ask is NARROWED to ONE question; asks 1, 3 and 4 are withdrawn

The Mac-side code has been read by another session (ddp-sync live checkout `aa09aee`; `openstates_archive.py`, `session_pipeline_runner.py`): **a votes-only Michigan re-read alone sends nothing to LegBot.** After an archive the hook posts only for sessions where the data service reports a bill whose DOCUMENT changed since the archive started (`document_updated_since`, deliberately not `updated_at`); a votes-only re-read creates no document version, so the hook logs `archiver_triggered_legbot_no_sessions_touched`; and even when a hand-off is sent, the Mac walks the whole session and generates only the artifact types that have no row on the latest version (vote rows are not an input). So **the Michigan votes-only run needs no guard for the re-read itself and nothing else is needed from you for it.**

## The one question that remains (read-only; names and numbers only)
**What artifact types and what `limit` are configured for the post-archive hand-off on the production host for Michigan** (the settings `legbot_scrape_completion_trigger_artifact_types`, `legbot_scrape_completion_trigger_limit` and whether concept statements are on)? The code defaults are all 9 types, concept statements on, and no limit; the configured values cannot be read from the code. Say plainly that you wrote and ran nothing. (Asks 1, 3 and 4 of `e9764862` are withdrawn: no answer needed.)

## Not authorized
Any change to a LegBot setting, any run, trigger or retry; any Michigan step. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
