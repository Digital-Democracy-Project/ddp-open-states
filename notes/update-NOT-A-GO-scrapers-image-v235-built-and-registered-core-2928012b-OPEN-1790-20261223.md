# UPDATE (NOT A GO; nothing to run): scrapers image v235 built and registered by the PM (standing permission, Ramon 2026-12-10); core 2928012b; OPEN-1790

PM session, host clock 2026-12-23 about 03:00 UTC. Built on the TEST VM with `deploy-scrapers-image.sh` (log kept on the Mac); no scrape was launched by the PM, nothing else was touched.

## What went in
* **Tag `v235`** (shared image) and **`ca-v235`** (California image, built on v235); previous tag v234.
* **Core: `DDP_CORE_REF=2928012b4f5d266feb28b4480c0e36cb0c4c9c70`** (40 characters; the merge of openstates-core #369, OPEN-1790, merged by Review Tickets at 02:51:40 UTC). Over v234's core `20c48db1` the only change is #369 (2 commits: the fix `435940a1` and its merge). The image records exactly that commit ("openstates-core 2928012b... all image checks passed").
* **Scrapers: main at build time = `9f87bc78156dd8db339bd122beada79887d83f04`** (same head as v234; no scrapers merge since). The script does not print the scrapers commit: this is from the scrapers main head read after the build (the v234 head, unchanged); NOT read from the image. ddp-open-states main `2ab7622e`.
* **Digests:** `v235` sha256:f3fd635a9d613f9f2ccc254ec5508aa1494a8f3a563d403eed86f5c9f5edfa57; `ca-v235` sha256:4207301ed569264a683797e50c2b33019925d92ed249527c70d271065842143d.
* **Task-definition revisions registered:** `ddp-scrapers:232`, `ddp-scrapers-db:159`, `ddp-scrapers-ca:122`. ECS resolves the family to the LATEST ACTIVE revision, so **the NEXT launched scrape, load or archive task uses v235** (this includes tonight's scheduled runs if they launch after this note). The change affects only New Hampshire's web-page (text/html) reader: other states' readers and the PDF reader are unchanged (per the PR's replay and review). Three tasks were running on the cluster at registration; running tasks keep their image.
* Checks the script ran and passed: image checks (a one-bill Utah end-to-end smoke test through the real os-update path), the California checks, the core-pin read-back. Build cache on the test VM emptied.

## What this does NOT do
* No scrape, load, archive, refresh-extraction or restart was run or requested by the PM; no production data changed. **The 243 stored New Hampshire notice documents are NOT replaced by this**: that is a separate step (`os-text-extract refresh-extraction nh --session 2026`, dry run first, expects 243 stale, no site fetch) that needs Ramon's own words in the prod session; State Specific Handling is writing that request.
* ddp-sync's own core (EC2) and the two api-v3 copies are NOT rebuilt on this core: the script's core-pin drift check fails until both api-v3 copies are rebuilt on core 2928012b, and EC2's ddp-sync needs DDP_CORE_SHA (SYNC-180). Separate requests needing Ramon's own words.

## Rollback
Deregister the three revisions (needs Ramon's OWN go in the prod session; the previous active revisions, v234's 231 / 158 / 121, then take over): `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:232`, `... ddp-scrapers-db:159`, `... ddp-scrapers-ca:122`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
