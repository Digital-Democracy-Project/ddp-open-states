# GO (Ramon's own words, written by the PM session): South Carolina, update api-v3 to e2465afe on core d8719e90 (OPEN-976, OPEN-1498). 2026-12-10 16:19 UTC, PM session

**Ramon's own words, in the PM session, 2026-12-10 (a /go pop-up answer):** to "South Carolina: update api-v3 so versions get their stages (PRODUCTION; api-v3 restarts)" he chose **"Yes: update api-v3 to e2465afe on core d8719e90 (Recommended)"**. This names request Part 1 in ddp-open-states `dd8998c8` (request-sc-release-api-v3-e2465afe-core-d8719e90-then-reextract-275-...).

## Approved (exactly this)
Part 1 only: rebuild and redeploy api-v3 from `e2465afe2bb4982124f003d4c6ce6245414d4cd0` on core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`, replacing `ea56e3b3`, with the request's own checks (Part 0 proofs; exactly one pull request #88 in the range, 4 files in `api/` plus tests: anything else is a STOP; the gates: nothing in flight, not within a scheduled start window; `pre-` rollback tags set first).
## NOT approved
ddp-sync's core move (Part 2: it stays held by SYNC-255), the re-extract (its own go note), switching South Carolina on, any other change, any restart other than api-v3. Stop and report on a failed health check or any difference from the request's expected lines; no automatic rollback (the rollback tag is the way back; undoing needs his own go). Afterwards Onboard New States posts reply-verified-sc-api-v3. Voatz stays off.
