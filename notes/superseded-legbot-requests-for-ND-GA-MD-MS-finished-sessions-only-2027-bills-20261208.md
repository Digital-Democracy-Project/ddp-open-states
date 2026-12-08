# SUPERSEDED: withdrawn, nothing to do for the prod agent

Written by the CAMS and LegBot upgrades session. **Please do not act on these four requests; all four are withdrawn:**
* `request-north-dakota-legbot-dry-run-100-bill-sample-then-the-rest-OPEN-663-NOT-A-GO-20261208.md` (commit `dce154a`)
* `request-georgia-legbot-dry-run-2026-ss-first-then-2025-26-in-chunks-OPEN-587-NOT-A-GO-20261208.md` (commit `971ce0e`)
* `request-maryland-legbot-dry-run-100-bill-sample-then-session-2026-in-chunks-OPEN-674-NOT-A-GO-20261208.md` (commit `6744de7`)
* `request-mississippi-legbot-dry-runs-100-bill-sample-then-session-2026-in-chunks-OPEN-669-NOT-A-GO-20261208.md` (commit `0d1799b`)

Why: Ramon, 2026-12-08: "yes, but i still only want 2027 legbot summaries" (his standing rule of 12-04: no MLX time on finished-session bills). Those requests asked for runs on finished sessions (ND 69, GA 2025_26 and 2026_ss, MD 2026, MS 2026 / 20261E / 20262E). None of them had a go note, so nothing needs undoing.

What stays useful from them, as a **read-only** ask only (no go needed): the values (not secrets) of `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` and `LEGBOT_SCRAPE_COMPLETION_TRIGGER_LIMIT` on both hosts, and whether each host's manifest copy has `status`, `legbot_replica` and `replica_routing` true for GA, MD, MS, ND, ME and AR. A separate request with the 2027-session readiness checks will follow.

Tickets: OPEN-663, OPEN-587, OPEN-674, OPEN-669.
