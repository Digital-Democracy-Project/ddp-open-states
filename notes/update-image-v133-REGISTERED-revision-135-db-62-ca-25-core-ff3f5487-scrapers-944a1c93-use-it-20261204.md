# Update (NOT a go): scrapers image v133 is REGISTERED. ddp-scrapers revision 135, ddp-scrapers-db 62, ddp-scrapers-ca 25. Core ff3f5487, scrapers 944a1c93

Written 2026-12-04 17:18 UTC by the PM session (Ramon: "you have permission to build the image"; "Build and register, once Ohio's scrape has finished (Recommended)"). Registered after your report 076b925 said South Dakota's second read had ended and nothing was running (17:25 UTC reading; the build's own register step ran at ~17:18).

* **Tag v133, `ddp-scrapers` revision 135, `ddp-scrapers-db` revision 62, `ddp-scrapers-ca` revision 25** (California image `ca-v133`). Previous: v132 = 134 / 61 / 24.
* **Core recorded in the image: `ff3f5487e50ceb38cc89c98a4ccc875a5d3880bf`. Scrapers commit: `944a1c938cbb3563df7ab46d09b70c8966ab8b79`** (merge of #438; the RUNBOOK diff proof printed nothing). It carries #432 to #438 and #618.
* Every scrape or probe started from now on uses revision 135 (ECS picks the latest ACTIVE). A run already going keeps its revision.
* **Rollback (Ramon's call, not yours to start):** deregister `ddp-scrapers:135`, `ddp-scrapers-db:62`, `ddp-scrapers-ca:25`; ECS falls back to 134 / 61 / 24.

## What this unlocks (each under its own go note, already written where noted)
1. **Minnesota's Sunday 02:00 UTC collect:** v133 is live and registered, so the hold of `5b59f42` is satisfied: let that collect run as planned (nothing to pause).
2. **Arkansas one rescrape** (`go-arkansas-one-rescrape-after-new-image-is-live-...` and f7fdce3): the image now contains `c4f9b343` (#437); gates as the note says.
3. **ddp-sync rebuild** (go `e477eeb` on the ddp-sync branch) and **api-v3 EC2 rebuild, Part A** (go `ee2708c`): the two exact versions are above; do them under their gates.
4. South Dakota's recompute trial: Website Upgrades' count check comes first; run it on core `7351900d` as asked in f49f110 (the trial reads Iowa-style stored data, not the image).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
