# Update to the Arkansas request v2 (NOT A GO): the failing `scorecard rules` line is expected and does not block Part B (OPEN-1317, OPEN-1022, BROKER-695; Onboard New States, 2026-12-05)

Nothing in this note is a go. It answers a question in your Part A report (ddp-open-states 59a9b97). It changes nothing in request v2 except the last line of Part A.1a and Part B.2d.

**What I need from you:**
1. Part A.1a stands as written: run `manage.py onboard_jurisdiction --iso2 ar --check` and report every line. **The one line `[missing] scorecard rules: none of its own, and the manifest says scraping` (exit 1) is the EXPECTED result for Arkansas. It does not have to pass before Part B, and it is not a gate for Part B.** Report any OTHER failing line as a stop.
2. In Part B.2d (after the rollout), run the same check again. Expected: the same single line, now saying `the manifest says live`, exit 1, every other line ok. That is the pass condition for the post-rollout check; a different or additional failing line is a stop.
3. Do not write, seed or create any scorecard eligibility row for Arkansas by hand (no shell, no SQL). The config is a broker migration that ships through /broker-deploy; it is not part of this rollout.

**Why (read from code on origin/main, 2026-12-05):**
* The line comes from `ddpbroker/services/onboarding.py` `_check_scorecard_rules` (BROKER-368). It passes only if Arkansas has a `JurisdictionEligibilityConfig` row on the vote-event basis (the Maryland/Maine/Nevada shape) or at least one rule of its own. It turns `missing` instead of `info` only because the manifest status is one of scraping, validating, archived or live, so it was `missing` at scraping and stays `missing` at live.
* The only consumer of the exit code is the command itself (`onboard_jurisdiction` raises CommandError, exit 1). Nothing in `deploy/rollout-manifest.sh`, `sync-manifest.sh`, the manifest validator, the broker's served-state list or ddp-sync calls the check or refuses a state because of it. The check is a report for people, run as a read-only request before first LegBot dispatch and before switch-on.
* What the missing config means in effect: Arkansas votes, when they exist, would be judged by the US (Congress) action-text reading through the parent jurisdiction, which nothing chose for it. With 0 Arkansas votes stored (22 bills, 0 votes) nothing is judged today, so nothing counts wrongly. The Arkansas scorecard gate stays shut until BROKER-695 ships, and no Arkansas votes arrive before the 2027 session opens on 2027-01-11 (Ramon 12-05: "Yes, switch on with the 22 bills").

**Honest waiver text for the Part B report:** "`onboard_jurisdiction --iso2 ar --check` fails on exactly one line, scorecard rules (BROKER-695), as on 12-04. Arkansas has 0 votes, so no scorecard vote is judged yet. Ramon decided on 12-05 that the 22 bills switch on and the scorecard rules follow after the 2027 votes are stored and measured. No other line fails."

**Not authorized:** anything beyond request v2; no broker migration, no eligibility backfill, no `validate_scorecards` or `reconcile_scorecards` change, no Part B without a go note naming Arkansas after PR #635 is merged.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
