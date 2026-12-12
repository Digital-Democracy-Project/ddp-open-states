# NOT A GO: the Mac development copy of api-v3 was refreshed to core 868da7a4 (PM, standing authority in HOUSE-RULES), 2026-12-12

* Done 05:47-05:48 UTC (host clock): `SCRAPERS_IMAGE_CORE=868da7a4a2cfbc6747a17aa7ec97546688d5e0eb ./refresh-api-v3.sh` from ddp-open-states: exit 0; only the Mac api container (`ddp-openstates-api-1`) was recreated; the dedicated Postgres was confirmed untouched (start time unchanged); the container reported healthy; the script's drift check: "OK: the scrapers image and 1 api-v3 container(s) all run core 868da7a4...".
* Rollback tag (Mac only): `ddp-openstates-api:pre-core-5618d1fa` (the image from the 12-12 02:35 refresh).
* This changes ONLY the Mac development copy. **Production's api-v3 and ddp-sync are NOT touched by this note**: their rebuild on the same core is a separate prod step that Ramon approved in the prod session (relay `59500e40`, his words `8a830ad`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
