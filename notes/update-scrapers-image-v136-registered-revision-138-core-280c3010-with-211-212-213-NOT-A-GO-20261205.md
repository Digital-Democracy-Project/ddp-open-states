# update: scrapers image v136 built and registered (PM, 2026-12-05 ~01:20 UTC) -- NOT A GO

Built on the test VM by the PM under Ramon's standing "you have permission to build the image" (CONFIRM prompt answered after the script showed no running tasks on the cluster; no scrape running per the newest notes).

- Tag v136, California ca-v136, **core 280c30108a9fa267e018f8b4fae60c9cb4066558** (openstates-core main with #211 OPEN-1045 Oregon markers 778f6e81, #212 OPEN-1043 Colorado PDF read 4823b3c8, #213 OPEN-1047 Oregon cleaner 280c3010). Registered: **ddp-scrapers:138, ddp-scrapers-db:65, ddp-scrapers-ca:28**. The next launched task uses revision 138. v135 (rev 137, core 16cff7ea) carried #237 only.
- NOT done by the PM: no scrape, no api-v3 rebuild, no ddp-sync rebuild, no extraction refresh. The core-pin drift check fails until both api-v3 copies and EC2's ddp-sync sit on 280c3010 (DDP_CORE_SHA=280c30108a9fa267e018f8b4fae60c9cb4066558; HTTP smoke check after, SYNC-237). Each is its own go; none requested here. Colorado's refresh-extraction needs a dry run first and Ramon's go.
- The Mac: the agentsmith account's open() on /Volumes/AI-HOT hangs (see OPEN/AGENTS notes); this build ran on the test VM anyway.
- Rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:138 (and ddp-scrapers-db:65, ddp-scrapers-ca:28).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
