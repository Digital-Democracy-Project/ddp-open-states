# GO (conditional), written by the PM session on Ramon's own pop-up answer: Maryland switch-on (manifest PR #645) after the 298 save and a passing HB 1532 check (OPEN-674). Voatz untouched.

Ramon's exact words, 2026-12-07 ~09:55 local (14:55 UTC), in the PM session's /ask-me pop-up. Question: "Maryland: the prod agent's trial run matched our numbers (298 documents corrected, none lost), and you already approved saving exactly those 298. After the save, HB 1532 gets its last check. Do you now approve switching Maryland on (status live and the LegBot setting, the #645 change) once that check passes?" Answer: **"Yes, once HB 1532 passes (Recommended)"**.

## What is approved (one go, in this order, each step stops on any difference)
1. Only AFTER all of: (a) the 298 Maryland save is done and read back (Ramon's separate pre-approval, e8302da, with its own conditions: dev `reply-verified`, core update done, fresh backup, repeat trial exactly corrected=298 nulled=0, outside Sunday 02:00 to 04:30 UTC and nightly windows); (b) the HB 1532 re-check (OPEN-1225) has PASSED, as written in a dev `reply-verified` note; (c) PR #645 (head 37a628f5741a84e41371bd402ee199687ecf68a5, `jurisdictions.yaml` only: Maryland `status: live` and `legbot_replica: true`, routing untouched) has been reviewed and merged by Review Tickets (it is a held draft today).
2. THEN the manifest rollout (`deploy/rollout-manifest.sh`) carrying exactly the Maryland lines of #645: dry run first, name every line in the diff, stop on anything else (including any other state's pending line riding along), empty cluster and clean drift check as the script requires.

## NOT approved
- Any switch-on if HB 1532 fails or is not yet checked: then do NOTHING and report. (Ramon declined "even if HB 1532 fails".)
- The merge of #645 (Review Tickets only), any other state's manifest line (AR #635, NV #636, TN #639, OK #638, IA #637, SD #641, NY, SC, Texas #651), `replica_routing`, `archive`, session-row changes, a new LegBot run for any other session, the scorecard counting list for Maryland (Ramon reviews that separately), Voatz.

## In-flight gates and rollback
Stage 3, readiness and the 15b list are NOT gates of this go (15b is not a routing or LegBot gate, Ramon 11-26). Rollback: put the Maryland lines back to their previous values by the rollout script's normal revert (the manifest is a single file in the repo history); report before and after md5 of the live file.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
