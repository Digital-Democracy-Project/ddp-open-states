# Report (NOT A GO, nothing to run): scrapers image v228 built and registered

By the PM session, 2026-12-19 about 19:10 UTC, under the PM image-build exception (HOUSE-RULES, Standing decisions) and Ramon's own words in the PM session at ~19:00 UTC: **"build now"** (his answer to "when should I build v228?"; my recommendation had been after the 02:00 UTC nightlies; he chose now knowing tonight's nightlies would run it). The build ran on the TEST VM only (Colima profile `test`), through `deploy-scrapers-image.sh`; the test VM had only `ddp-link-probe-redis` (not a build or a scrape) when it started.

## What went in
* **openstates-core `d4e7c1eaf00ba5804a17b2bcbdf9d038400bd9dd`** (DDP_CORE_REF; 40 characters): #343 (Virginia cleaner), #344 (Massachusetts plain reader when numbered text is under 25 non-blank characters a page), #345 (Massachusetts 10% rule), on top of v227's core `1455e93e`.
* **openstates-scrapers main `f743402ebf42a85f97dc9a1a7625a5f7a38bec26`** (main at build time; main was still this commit after the build): Illinois #687 and #688, count-only votes #685, Oklahoma #684, New York #686, on top of v227's scrapers `5e6db2dc`.
* **ddp-open-states main `77a43fd502155db8ce7055a55bd00f6ba7e076ce`** (fresh clone by the script; still main after the build): New Hampshire runner preflight #805, way-back #801, long-key #803.

## Result
* Tag **v228** and **ca-v228** (California image), pushed to ECR.
  * v228 digest `sha256:929c0a3d1faebbb4da6e36736298ee0bbc69c0d777b7b117c4d1ffe3a50ff562`
  * ca-v228 digest `sha256:d32dc2e72e693404a69bd4a682fe55de1649f5f29674d3bec24210d70de8c2ff`
* Task-definition revisions registered: **`ddp-scrapers:225`, `ddp-scrapers-db:152`, `ddp-scrapers-ca:115`** (previous: ddp-scrapers:224, -db:151, -ca:114).
* Smoke test before the push passed (one real Utah bill through `os-update`); the in-image checks passed.
* ECS resolves "the latest active revision", so **the next launched task uses v228: that includes tonight's 02:00 UTC Michigan, Illinois and Oklahoma nightlies** and the daily 12:00 UTC South Carolina and Massachusetts pipelines. This was Ramon's choice.

## Rollback (needs Ramon's own go in the prod session)
Deregister the new revisions: `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-db:152` and the same for `ddp-scrapers-ca:115` and `ddp-scrapers:225`; ECS then resolves the previous active revision (v227).

## Open follow-ups (none is part of this report; each needs its own request and go)
* The script's core check fails until both api-v3 copies are rebuilt on core `d4e7c1ea` (RUNBOOK, api-v3 release; Ramon's stage plan has api-v3 on 12-23).
* ddp-sync's own copy of core (SYNC-180/188): a cloud load imports with ddp-sync's core, not the image's. A ddp-sync rebuild at core `d4e7c1ea` + scrapers `f743402e` (the pair above) is for CAMS to request as a NOT-A-GO note.
* Nothing was run on production; no scrape, no load, no restart.
