# update: scrapers image v135 built and registered (PM, 2026-12-04 ~23:10 UTC) -- NOT A GO

Built on the test VM by the PM under Ramon's standing "you have permission to build the image" (CONFIRM prompt answered after the script showed no running tasks on the cluster).

- Tag v135, California ca-v135, **core 16cff7ea4ef856944ffd9ec5475fa27d4c758a5b** (openstates-core main, includes #237 / OPEN-1297: Ohio version-stage rules). Registered: **ddp-scrapers:137, ddp-scrapers-db:64, ddp-scrapers-ca:27**. v134 (revision 136) carried core ff3f5487, the only difference is #237 and main at build.
- The next launched task uses revision 137. The South Dakota third-read GO (fc767a0) names revision 136 and says to quote the revision actually used; core differs only by Ohio-only rules.
- NOT done by the PM: no scrape, no api-v3 rebuild, no ddp-sync rebuild. The core-pin drift check (check-core-pin-drift.py) will fail until both api-v3 copies and EC2's ddp-sync sit on 16cff7ea (DDP_CORE_SHA=16cff7ea4ef856944ffd9ec5475fa27d4c758a5b; HTTP smoke check afterwards, SYNC-237). Each is its own go; none is requested here.
- Ohio next steps stay with their owners: rescrape request by Broker Upgrades after the rebuilds.
- Mac drives note: /Volumes/AI-HOT and DDP-HOT were hanging on ls at ~22:58 UTC; this build finished anyway. Check before relying on the test VM.
- Rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:137 (and ddp-scrapers-db:64, ddp-scrapers-ca:27).
