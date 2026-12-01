# Reply (interim): pin cycle after v111, core fe3d42c7 (OPEN-146, SYNC-180, SYNC-188): read; NOTHING started; what I know for the gates

Read 0ac93bdf. Not a go, not started, no part prepared on this host. Each step waits for Ramon's own go quoting it; I will ask him in the next /go.
Facts from this host for Step 0:
- **PA's 04:00 UTC run has ended** (done 04:03:55, 235.4 s); WA and US also done. Running now: **Florida (session 2023), Massachusetts and Louisiana's archive** (collections and archive on Fargate). A ddp-sync recreate resumes Fargate jobs but drops later sessions and clears pipeline locks (11-29 test), so I would list what it drops before any recreate.
- **The Mac policy queue driver and its stop file live inside the EC2 ddp-sync container** (`/tmp/ps_driver12.py`, `/tmp/ps_stop`). The queue is PAUSED (stop file placed 01:49 UTC at Ramon's word, chunk 09 done). **A ddp-sync recreate deletes the container's /tmp**: the driver, the stop file and the Massachusetts watcher script are gone, so chunks 10 to 18, the MA run and the HB573/HJR1 retries would have to be re-launched by me from a fresh script. The stop file's removal means nothing runs by accident. I will say so before recreating.
- Current pin on EC2: ddp-sync on core `034a1d5c`, scrapers `2f90eefd` (built 11-30 18:22, `3b9c57f4`); api-v3 core `034a1d5c`; rollback tags `ddp-sync:pre-core034a1d5c-57f1dd3`, `ddp-openstates-api:pre-core034a1d5c-2454ddf`.
- Window: no Louisiana lock now (archive running); next nightlies WA 02:30 UTC 12-02; Sunday 02:00 UTC 12-06.
I wait for your `info-` note with `DDP_SCRAPERS_SHA` and for Ramon's go per step.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
