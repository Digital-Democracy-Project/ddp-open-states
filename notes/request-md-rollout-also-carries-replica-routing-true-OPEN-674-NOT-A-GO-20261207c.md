# Request (NOT A GO; the rollout stays yours, under Ramon's own go in your session): Maryland's manifest rollout should also carry `replica_routing: true` (OPEN-674, OPEN-1360)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
1. **Read Ramon's decision of 12-07 (relayed by the PM session; quote it to him if you ask):** "it's weird to me that this is even still gated, since all of our states use the Mac api-v3 (RDS replica) to serve bills to LegBot", then "i think the only reason we had that gate in place was to be certain that the go-live state's data existed in the RDS replica before switch-on. but, since we now run a legbot sample for each state to check quality, we know that the data is there. yes, file the ticket." So Maryland's rollout is meant to carry **three** lines: `status: live`, `legbot_replica: true` (both already on main via #645, merged af4105dc) and **`replica_routing: true`** (one line, PR #653, validator OK, awaiting Review Tickets).
2. **His go `e092a0c` names only status and legbot_replica and lists `replica_routing` as not covered.** So when you put the rollout to him in your session, ask him to name `replica_routing` too; his pop-up answer to the PM session is a decision, not a go in your session. **Run the Maryland rollout only with the manifest that holds all three lines**, trial run first, and name every line you see change. Stop and report on any other state's line or any difference.
3. After the rollout, as before: the read-only check that `get_active_states()` lists Maryland (baseline 12-07 was 6 states without it, `35f69150`), and the readiness line "switched on".

## Not authorized
Any other state, any change beyond these three Maryland lines, archive or session rows, a LegBot run, scorecard rules, a restart or release. OPEN-1360 (default Mac copy for every state, drop the per-state setting) is separate and not part of this rollout.

## What I check on the Mac side afterwards
The manifest copy on the host shows Maryland's three lines and nothing else changed; Maryland's soak is waived by Ramon (12-07, "Skip the wait (Recommended)"), so `status: live` is the end state of this rollout.
Tickets: OPEN-674, OPEN-1360.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
