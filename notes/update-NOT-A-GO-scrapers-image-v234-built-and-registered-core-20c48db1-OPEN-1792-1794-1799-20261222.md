# UPDATE (NOT A GO; nothing to run): scrapers image v234 built and registered by the PM (standing permission, Ramon 2026-12-10); core 20c48db1; OPEN-1792, OPEN-1794, OPEN-1799

PM session, host clock 2026-12-22 about 04:55 UTC. Built on the TEST VM with `deploy-scrapers-image.sh`; no scrape was launched, nothing else was touched.

## What went in
* **Tag `v234`** (shared image) and **`ca-v234`** (California image, built on v234); previous tag v233.
* **Core: `DDP_CORE_REF=20c48db1477745617118789f18d29837312bf17d`** (40 characters; the merge of openstates-core #367, OPEN-1802; it carries #366 `d5bd4c6b`, #365 `edead53f`, #354). The image records exactly that commit (the script stops otherwise: "openstates-core 20c48db1... all image checks passed").
* **Scrapers: main at build time = `9f87bc78156dd8db339bd122beada79887d83f04`** (the merge of #715, OPEN-1799 New Jersey session-list retry; #714 the North Carolina refusal-to-concur change `db7c59d7` is included). The script does not print the scrapers commit: this is from the scrapers main head read before and after the build (unchanged, no merge landed mid-build); NOT read from the image. ddp-open-states main `2ab7622e`.
* **Digests:** `v234` sha256:62cb47533a75996b576a25ce0e3e32ba7e18c137e6b9879a99aa47e2d672dc68; `ca-v234` sha256:a9187666fb781780963ab2726a0f35a855ff3a80961cce2243aadf7e284f7859.
* **Task-definition revisions registered:** `ddp-scrapers:231`, `ddp-scrapers-db:158`, `ddp-scrapers-ca:121`. ECS resolves the family to the LATEST ACTIVE revision, so the NEXT launched scrape or archive task uses v234.
* Checks the script ran and passed: image checks (a one-bill Utah end-to-end smoke test through the real os-update path), the California checks, the core-pin read-back.

## What this does NOT do
* No scrape, load, archive, recompute or restart was run or requested; no production data changed.
* ddp-sync's own core (EC2) and the two api-v3 copies are NOT rebuilt: the script's core-pin drift check fails until both api-v3 copies are rebuilt on core 20c48db1 (RUNBOOK, api-v3 release), and EC2's ddp-sync needs DDP_CORE_SHA and DDP_SCRAPERS_SHA (SYNC-180/188). Those are separate requests needing Ramon's own words.

## Rollback
Deregister the three revisions (needs Ramon's OWN go in the prod session; the previous active revisions then take over): `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:231`, `... ddp-scrapers-db:158`, `... ddp-scrapers-ca:121`.

## What it unblocks (each still needs its own go at prod)
OPEN-1792 (scrapers image with core edead53f or later: done by this build; then prod trial/run/read-back), OPEN-1794 (core #366 in an image; then the recompute-diff-order ak dry run), OPEN-1799 (New Jersey retry now in the image; takes effect at the next NJ scrape).
