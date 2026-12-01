# GO: switch LegBot on (enrollment.legbot_replica true) for Alabama, Idaho, Hawaii and Kentucky NOW, then a couple of bills through the ddp-sync trigger from EC2 per state; CAMS monitors (OPEN-523, OPEN-664, OPEN-668, OPEN-667; OPEN-146) -- written by the PM session from Ramon's own Slack reply

**Ramon's words (Slack DM thread, 2026-12-01 10:55:32 EST = 15:55 UTC; thread parent = the PM's question "LegBot trial ... How do you want the first state handled?"):** **"Switch on all of them and have the production agent run a couple of bills through the DDP-sync trigger from EC2. Have the cams session agent monitor and report any concerns"**. "All of them" = the four states in that question: Alabama, Idaho, Hawaii, Kentucky. This supersedes the conditional go b0ce90f (which waited on a separate dev trial that cannot run: the gate is the manifest setting itself).

## Approved
- Set `enrollment.legbot_replica: true` for **Alabama** (draft #523), **Idaho** (draft #524), **Hawaii** (draft #522; also sets `replica_routing` true) and **Kentucky** (draft #571): the draft PRs are reviewed and merged by Review Tickets under this go, then the production agent's manifest rollout (the Mac's checkout is re-read per call by file time; no ddp-sync restart is needed or approved).
- After the flip, per state: run **a couple of bills** (two or three) through the ddp-sync trigger from EC2 and report each result (run ids, outcome, any error).
- The CAMS and LegBot upgrades session monitors the first LegBot runs for these states and reports any concerns on ddp-sync notes/ops-handoff.

## NOT approved
- Mississippi (not ready: no draft, no 2026 session row, OPEN-759 undecided: "if it's ready" in the earlier answer still stands) or any other state; replica_routing for any other state (#531 is separate); a ddp-sync restart or rebuild; changes to the policy queue; model or budget changes; Voatz.
- Open gates the sessions had listed (fix tickets In Review, the govbot waiver for Alabama, BROKER-233 Voatz organizations for scorecards) were in the DM he answered; this go does not claim they are met. The production agent reports in its reply note any listed gate that is still unmet so Ramon sees it; those gates concern scorecards and Alabama's waiver, not the manifest switch.

## Rollback
Set legbot_replica back to false for the state (and replica_routing for Hawaii if it was changed here), re-pull the manifest on the Mac and EC2; a LegBot run in flight can be stopped through ddp-sync's own controls. Switch a state back off on any problem.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
