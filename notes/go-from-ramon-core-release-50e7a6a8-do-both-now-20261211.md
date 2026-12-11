# Ramon's own words, 12-11 ~04:05 UTC (/go pop-up in the prod session; request `5785b7a` Part 1)

**Core release `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` (OPEN-1542, OPEN-1535, OPEN-1031): typed answer "do both now".** Read as: BOTH steps, now (not waiting for 04:30, my own suggestion): (1a) api-v3 production copy first (`DDP_CORE_SHA=50e7a6a8...`, code unchanged `e2465afe`, rollback tag, ~7-9 s non-200), then (1b) ddp-sync (core `50e7a6a8...`; `DDP_SCRAPERS_SHA` kept at the live pairing `f08d50ed8fc508fc980c4ff6b39994b7bc3eab90`, because no proof was posted for v181's scrapers `402a20c6`, per `5785b7a`'s own rule), rollback tag first, every resumed job read to its closing line, no automatic rollback. The core-match check will show the scrapers image (core `9138282`) as the one mismatch, as the dev accepted. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
