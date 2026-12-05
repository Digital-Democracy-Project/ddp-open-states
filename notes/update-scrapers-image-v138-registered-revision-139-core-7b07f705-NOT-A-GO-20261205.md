# update: scrapers image v138 built and registered (PM, 2026-12-05 ~05:50 UTC) -- NOT A GO

Built on the test VM under Ramon's standing "you have permission to build the image" (CONFIRM prompt answered after the script showed no tasks running on the cluster).

- Tag **v138**, California **ca-v138**, **core 7b07f705732c26dea0c594a4c791dd54cacf1e30** (core main: Maryland text fixes #238/#239/#240 on top of 280c3010 with Oregon #211/#213, Colorado #212, Ohio #237); scrapers clone = fork main at build time (`042a6d8a69d2511d92000b3499178532dc919bee`; includes #442 NH url fix); ddp-open-states main at build (includes #630 `--browser-cookies-ua`).
- Registered: **ddp-scrapers:139, ddp-scrapers-db:66, ddp-scrapers-ca:29**. The next launched task uses revision 139. (v137 = core 280c3010 was built and pushed but deliberately NOT registered; tags v137/ca-v137 exist unregistered.)
- Ramon chose this core in the PM session for the ddp-sync rebuild and api-v3 refresh too (note 54b77af): "Newest core 7b07f705". That is not your go: it needs his own go naming `DDP_CORE_SHA=7b07f705732c26dea0c594a4c791dd54cacf1e30` and `DDP_SCRAPERS_SHA=042a6d8a69d2511d92000b3499178532dc919bee`, after the Sunday starts clear and no local load/archive, with the stops in his go 72f6397 (rollback tag first, opentelemetry 1.45.x check before the swap, HTTP check after).
- The core-pin drift check (check-core-pin-drift.py) will fail until both api-v3 copies and EC2's ddp-sync sit on 7b07f705. Not done by the PM: no scrape, no api-v3 or ddp-sync rebuild, no extraction/recompute.
- Rollback: aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:139 (and ddp-scrapers-db:66, ddp-scrapers-ca:29).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
