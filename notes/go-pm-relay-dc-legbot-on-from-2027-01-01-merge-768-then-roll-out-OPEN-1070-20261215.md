# GO (PM relay of Ramon's own words), DATED: D.C. LegBot on, ONLY on or after 2027-01-01 UTC (draft #768)

**When:** 2026-12-15 about 00:40 UTC (PM session host clock)

## His exact words
Pop-up: 'PRODUCTION: D.C. LegBot on, starting 2027-01-01 (draft #768) plus the D.C. scorecard recompute'. Ramon's answer: "Yes: LegBot on from 2027-01-01, plus the recompute after the members load (Recommended)".

## What is approved
(1) The LegBot setting for D.C. (draft #768, `legbot_replica` true) rolled out ONLY on or after 2027-01-01 UTC, after Review Tickets merges #768 on or after that date; the PM then writes the rollout note naming the merged main commit. (2) A D.C. scorecard recompute AFTER the D.C. Council members load (go note `go-pm-relay-dc-council-members-load...` on the ddp-broker-py branch) has run and been verified: its exact command and read-back come from Broker Upgrades' request note (NOT yet posted); that request is read against this go and the stricter reading wins.

## What is NOT approved
Anything before 2027-01-01 UTC for the LegBot setting; the members load itself (its own note); D.C. numbering; any LegBot trigger; tracked bills.

## Gates / Rollback
Prod's own checks. Voatz stays OFF. Revert the setting (needs Ramon's own go); recomputed scorecards can be recomputed again.

## How this note came about
Ramon answered this pop-up himself in the Project Manager session (his `/go` run) at the time above. This note is the PM's relay of his own words under the PM GO-note exception (one go per note, never broader than he said; it is a DATED go: nothing happens before the date). The prod agent still checks what is running first and asks Ramon at its own host if it wants his words there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
