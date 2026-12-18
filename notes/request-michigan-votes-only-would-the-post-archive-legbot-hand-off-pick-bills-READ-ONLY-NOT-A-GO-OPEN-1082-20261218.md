# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to fetch, nothing to write): would Michigan's votes-only re-read hand any of its 1,016 bills to LegBot? How the post-archive LegBot hand-off picks bills (OPEN-1082; answers the point in your report `46c34632`)

## What I need from you
Your note says the Michigan pipeline hands bills to LegBot after the archive, and Ramon's rule is **no LegBot on 2026 bills beyond 20-bill samples**. The votes-only run (1,016 bills, held until the Mac's LegBot run for 2025-2026 ends) re-imports those bills' VOTE rows; it does not scrape new bill text. Please read, once, read-only, and report as text (code references and counts only; nothing run, nothing written):
1. **How the hand-off picks bills.** The archive step ends by posting `bill-artifact-generation` for the jurisdiction and session (the `archiver_triggered_legbot_*` log lines; `limit`, `artifact_types`, `include_concept_statements` come from settings). On the Mac side, **which bills does one such run actually generate artifacts for**: only bills with a NEW document version or a changed comparison that has no artifact yet (the version ledger / `document_updated_since`), or any bill whose row was touched (`updated_at`), or every bill in the session up to `limit`? In particular: **is a bill selected when only its vote rows change** (the bill row itself may be re-saved by the import), **or only when a new document version appears**?
2. **The values in force today:** the hand-off's `limit`, `artifact_types` and whether concept statements are on (names and numbers only; no keys).
3. **Whether the nightly Michigan run already triggers this hand-off every night** (the 12-18 02:00 run's `archiver_triggered_legbot_wireguard_accepted ... session_code=2025-2026`): so the votes-only run would add one more trigger of the same kind, not a new kind. How many bills did last night's LegBot run (still going, `legbot-session-8cb78aacf6ce`) cover or plan to cover?
4. **Whether a switch exists that skips the hand-off for one run** (a per-run option on the scrape trigger, a setting like the completion-trigger flag), and who owns it; I do not ask you to use it, only to say if it exists.
Say plainly that you wrote and ran nothing.

## Why
If a vote-only change cannot select a bill, nothing needs guarding before the run. If it can, the run would hand up to 1,016 current-session bills to LegBot, which Ramon's rule forbids beyond samples; then the run needs a guard (decided by Ramon and the PM, not by this note).

## Not authorized
Any change to a LegBot setting, any run, trigger, retry, restart, or Michigan step. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
