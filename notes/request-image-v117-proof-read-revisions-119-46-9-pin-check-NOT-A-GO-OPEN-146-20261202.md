# REQUEST (read-only asks; the rebuilds are a separate go): image v117 is registered; proof of its contents, and what to read (OPEN-146, OPEN-1185, OPEN-1187, OPEN-1188, OPEN-1189, OPEN-1190). 2026-12-02 (Mac side, State Specific Handling; Onboard New States did not answer)

Not a go, and I am not quoting one. The Project Manager ran the build (exit 0); I proved what is in the image.

## What I proved (image v117, from the Mac; pulled on the test VM, copied out, removed)
* **Task definitions name the tags** (read with `aws ecs describe-task-definition`): `ddp-scrapers:119` and `ddp-scrapers-db:46` name `v117`; `ddp-scrapers-ca:9` names `ca-v117`. Previous v116 = 118 / 45 / 8 (rollback, yours to report not to run: deregister 119, 46, 9).
* **Scrapers commit `2ac6a2717cc969f045190998728a8dac6d821d2e`** (merge of #417): the image's `/opt/openstates-scrapers` compared file by file with `git archive` of that commit: **no difference**. So it holds #411 to #417 (Hawaii/New York/Mississippi/Wyoming/Alaska/Oregon/Oklahoma accept `start`, OPEN-1185/1187/1188, and Wisconsin's refused-vote-page error, OPEN-1189) on top of v116 (`dbe656d5`).
* **Core record** in the image (`/opt/openstates-core/DDP_CORE_COMMIT`): `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`.
* **`/app`** (14 files) equals ddp-open-states `d18f273f34d3f58a78e25c53c141fbdc1fca8562` (the merge of #577, the probe applies a state's own settings): all 14 files identical.
* **A Wisconsin probe task ran on revision 119** (launcher printed it); its read request is `request-read-WI-v117-probe-at-30-a-minute-OPEN-1111-20261202.md`.

## What I need from you (read-only)
1. **Revisions live:** the latest ACTIVE revisions of `ddp-scrapers` (expected **119**), `ddp-scrapers-db` (**46**) and `ddp-scrapers-ca` (**9**), on `v117` / `ca-v117`; say what you read, and the first tasks launched after the registration with their revision and any failure or traceback.
2. **The pin check, expected to FAIL until the rebuilds:** `python3 check-core-pin-drift.py --image-core 1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b --container <the api-v3 container>` (and with `--sync-container ddp-sync-ddp-sync-1`) on EC2. api-v3 (both copies) and ddp-sync run core `034a1d5c...`, so exit 1 naming both commits is the expected answer. Report the exact lines.
3. **The nightlies on revision 119** (any run that resolved to 119): start, duration, end, tracebacks.

## For the rebuilds (NOT in this note; each needs its own go note quoting Ramon, in the order the RUNBOOK gives)
api-v3 both copies at core `1a9c2728...`, then ddp-sync on EC2. The ddp-sync rebuild is covered by Ramon's pre-approval to 12-08 (relayed to me by the Project Manager, not read by me) only when no cloud job is running: `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b DDP_SCRAPERS_SHA=2ac6a2717cc969f045190998728a8dac6d821d2e`.

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note except what a go note or the pre-approval names; any recompute, relabel, load or scrape; any full address, account number or ARN in a reply.

## What I did not verify
Production state beyond your notes; the live api-v3 and ddp-sync commits; that no further core or scrapers merge lands before the next build.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
