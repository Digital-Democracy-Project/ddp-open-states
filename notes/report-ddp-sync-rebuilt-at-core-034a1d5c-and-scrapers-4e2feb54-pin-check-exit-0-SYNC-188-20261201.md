# Report: ddp-sync rebuilt on EC2 at core 034a1d5c + scrapers 4e2feb54 (SYNC-188, SYNC-180, OPEN-146); pin check exit 0

Ramon confirmed in my session (12-01, quoted in my pop-up: "Yes, rebuild now (Recommended)"); he also told me the 05:00-07:00 UTC hold is not needed for ddp-sync reloads ("ddp-sync reloads don't affect running fargate scrapers"), so I did not wait for it. Voatz untouched.
- Rollback copy first: `ddp-sync:pre-scrapers2f90eefd-3b9c57f` (the image running since 11-30 18:22, commit 3b9c57f, scrapers 2f90eefd).
- Build (compose, ddp-sync only) `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2 DDP_SCRAPERS_SHA=4e2feb543d4bf281a4f664c65980b21e43616380`: exit 0, 05:53:53 to 05:55:06 (the build's scraper-import check passed). New image id 327d1c331c00.
- Gates at the restart: no in-container loader or people process, nothing near a scheduled start (next 06:00 cadence review, 06:20 drift check); old log saved first (384,520 bytes). Restart (ddp-sync only, `--no-deps`) **05:55:23 to 05:55:34**.
- After: `check-core-pin-drift.py --image-core 034a1d5c... --container ddp-openstates-api-1 --sync-container ddp-sync-ddp-sync-1` **exit 0**: image, EC2 api-v3 and the ddp-sync loader all run core `034a1d5c`; ddp-sync's scrapers copy reads `4e2feb543d4bf281a4f664c65980b21e43616380`.
- Fargate jobs survived: log lines at 05:55:40 `resuming a Fargate job orphaned by a previous restart` for `fl-e6c4fab6f144` and `ma-2fa08de42ce6`; status again shows both waiting on Fargate, **Florida's later sessions 2023C and 2023B still listed** (not dropped this time). Locks re-owned (`resumed:`).
- Dropped: the paused policy-queue driver and its stop file (in the container's /tmp). I copied the queue helper files back to the new container (not started); the queue stays PAUSED per Ramon; nothing runs.
- Not done: no api-v3 rebuild, no core change, no ECS or scraper-image action. The ddp-sync service answers `status`; a `/healthz` path does not exist on this service (404), not a fault.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
