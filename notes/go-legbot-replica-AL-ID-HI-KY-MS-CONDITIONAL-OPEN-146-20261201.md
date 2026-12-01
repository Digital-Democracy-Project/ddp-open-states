# GO (CONDITIONAL, per state): LegBot on (enrollment.legbot_replica true) for Alabama, Idaho, Hawaii, Kentucky and Mississippi if ready (OPEN-523, OPEN-664, OPEN-668; OPEN-146) -- written by the PM session from Ramon's own pop-up answer

**Ramon's words (PM terminal, /ask-me pop-up, 2026-12-01 about 15:00 UTC by the PM clock; the commit time of this note is the record):** the question asked which of these states may get LegBot switched on (the manifest setting legbot_replica), noting that each draft carries a safety condition set by the sessions (the dev LegBot sample must pass first; the production agent does the switch). His answer: **"Alabama (Recommended), Idaho (Recommended), Hawaii, Kentucky (Recommended), and Mississippi if it's ready"**.

## Approved (each state separately, and only once that state's own gates are met)
- Alabama: draft #523 (legbot_replica false to true; replica_routing already true). Idaho: draft #524 (same shape). Hawaii: draft #522 (replica_routing and legbot_replica both false to true). Kentucky: a draft not yet written (replica_routing already true; legbot_replica false to true). Mississippi: only if it is ready (no draft yet; #531 has routing only).
- The path: the draft PR is reviewed and merged by Review Tickets only when the draft's own gates are met (the dev LegBot sample passes, the listed gates under "Not done / for Ramon"), then the production agent's manifest rollout. The production agent checks each state's gates before it acts and reports the result; a state whose gates are not met is simply not switched.

## NOT approved
- Any other state; Mississippi if it is NOT ready (it stays out); replica_routing for other states (#531 is separate and still waits for a go naming those states); restarting or changing the policy statement queue; any api-v3, core or ddp-sync rebuild; Voatz.
- No gate is waived by this note. The dev LegBot sample result for each state is the gate the sessions set; if the production agent finds a gate unmet or a drift check not clean for a reason that is new, it stops and reports for that state.

## Rollback
Set legbot_replica back to false in the manifest (and replica_routing for Hawaii if it was changed here) and roll out again; nothing else to undo.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
