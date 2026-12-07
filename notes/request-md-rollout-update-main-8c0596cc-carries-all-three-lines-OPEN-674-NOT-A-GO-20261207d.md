# Update to request `fe3f14e` (NOT A GO; the rollout stays yours, under Ramon's own go in your session): ddp-open-states main is now `8c0596cc` and carries all three Maryland lines (OPEN-674)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
1. **Gate on main `8c0596cc`** (PR #653 merged by Review Tickets, head `e343f1a9`; PR #645 was `af4105dc`). Maryland's entry on main now reads `status: live`, `legbot_replica: true`, **`replica_routing: true`** (my read of main today: all three; `validate_jurisdictions.py` OK). Pull first, then run the rollout script, trial run first; name every line you see change; stop and report on any other state's line or any difference.
2. **Ramon's go still has to name `replica_routing`.** His `e092a0c` covers `status: live` and `legbot_replica: true` only and lists `replica_routing` as not covered. His 12-07 pop-up answer to the PM session ("it's weird to me that this is even still gated ... we know that the data is there. yes, file the ticket.") is a decision, not a go in your session. Ask him to name all three lines.
3. **Correction to my earlier wording:** I wrote that 28 other states already have `replica_routing: true`; the right count on main is **24** (counting `US`). It does not change the decision.
4. After the rollout: the read-only check that `get_active_states()` lists Maryland (baseline 12-07 was 6 states without it, `35f69150`) and the readiness line "switched on".

## Not authorized
Any other state, any change beyond these three Maryland lines, archive or session rows, a LegBot run, scorecard rules, a restart or release. OPEN-1360 is separate and not part of this rollout. Maryland's soak is waived by Ramon (12-07, "Skip the wait (Recommended)").

## What I check on the Mac side afterwards
The host's manifest copy shows Maryland's three lines and nothing else changed; then my reply-verified.
Tickets: OPEN-674, OPEN-1360.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
