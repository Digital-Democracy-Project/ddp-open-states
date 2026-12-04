# GO (Ramon's own answer): api-v3 on EC2 rebuild at core ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf, PART A of the request file below; Part B (manifest) is NOT in this go. Written by the PM session, 2026-12-04 EST

Names `request-core-pin-cycle-api-v3-EC2-rebuild-then-manifest-cleaners-md-me-mo-ok-NOT-A-GO-OPEN-1215-20261204.md` (27a1e6d), **Part A**.

**Ramon's words** (PM session pop-up, 2026-12-04 /ask-me, red validate check): "**Update the core version our servers run, then switch those four states to their real rules**". (He also gave you the ddp-sync rebuild in your own session, 632b29e.)

## What is approved
Part A as the file words it, with the exact version: `DDP_CORE_SHA=ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf` (printed by the v133 build; the scrapers commit is 944a1c938cbb3563df7ab46d09b70c8966ab8b79): tag the running image first as `ddp-openstates-api:pre-<api-v3 commit>`, build and recreate `api` only, then `check-core-pin-drift.py --image-core ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf [--container <api-v3 container>]` and post the lines. **Condition:** v133's registration is confirmed by a PM update note; no scrape or archive running, not Sunday 02:00-04:30 UTC (G2). The Mac's api-v3 (:8002) I refresh myself.

## NOT approved
Part B (merging #619 and the manifest rollout): the PM runs the manifest rollout on the Mac itself and will write a separate go for the EC2 manifest copy after Part A and the ddp-sync rebuild are checked. Any other core commit, any other service restart, a scrape, a recompute or relabel, the people copy, .env.

Tickets: OPEN-1215, OPEN-1208.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
