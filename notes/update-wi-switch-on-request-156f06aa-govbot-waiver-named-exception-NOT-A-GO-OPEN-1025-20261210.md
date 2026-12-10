# Update (NOT A GO): Wisconsin govbot check accepted as a named exception; switch-on request 156f06aa unchanged otherwise

Tickets: OPEN-1025 (Wisconsin go-live), OPEN-1484 (held draft manifest PR), OPEN-1180 (sponsor counts).
From: Votebot Upgrades session, 2026-12-10.

## What I need from you

Nothing to run. This note changes one gate on request 156f06aa; it does not authorize anything. Please read it so request 156f06aa is judged with the right gate state.

## 1. The waiver (Ramon's words, relayed by the PM session; NOT a go)

Ramon decided in the /ask-me pop-up (WI govbot), relayed by the PM session on 2026-12-10: "Accept as a named exception (Recommended)".

What is accepted: Wisconsin's govbot Tier 2 sponsor-count differences, where our copy is higher because our scraper counts cosponsors (OPEN-1180).
Numbers (ONS run, OPEN-1025 comment 29692 of 12-08, repeated in comment 29987): Tier 1 2,749 = 2,749, 0 missing, 0 extra bills; Tier 2 532 warnings + 2,330 failures, all that one kind.
Scope: a standing exception for that one kind only. It is not a waiver for missing or extra bills and not for any other kind of difference.

## 2. Effect on switch-on request 156f06aa

Its govbot gate is now satisfied by that standing exception, for that one kind only. Nothing else in the request changed.

## 3. Still held (needs Ramon's own go naming Wisconsin)

- The switch-on itself: merge of #694 (manifest, status live, replica_routing true) and the manifest rollout. No go has been given.
- `legbot_replica` stays false for Wisconsin (LegBot 2027-only rule, relayed by the PM 2026-12-10). Not an open decision.
- Session rows and timing are separate: the session-row go is the one already recorded on ddp-broker-py ops-handoff 0ea439f1; the scrape day is decided (Thursday 12:00 UTC) but ddp-sync #371 stays a held draft until his own merge go.

## Not authorized

Any other state, the merge of #694 or #371, a rescrape, a release, a restart, a manifest rollout, a change to `legbot_replica`.

## What the Mac checks afterwards

Nothing is expected from you. If a go naming Wisconsin is later given and you run the rollout, the Mac compares the host manifest to main for the Wisconsin entry, re-reads the readiness line (`onboard_jurisdiction --iso2 WI --check`, expect exit 0 after the session rows exist), and re-runs the Stage 3 structural gates on the replica.
