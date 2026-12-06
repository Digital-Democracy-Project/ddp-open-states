# Update (NOT a go): correction to request be88553 (South Dakota re-read): scrapes run in parallel on Fargate

**What I need from you:** nothing new. This only removes an ordering rule I wrote by mistake. It authorizes nothing.

**The correction.** Ramon (12-05): scrapes run on Fargate, so they run in parallel; no scrape waits for another scrape. In request `be88553` (file `request-south-dakota-one-reread-on-image-with-445-OPEN-987-OPEN-1318-20261205.md`), gate **G2** says "0 ECS tasks on `ddp-scrapers` (or only runs of other states that Ramon's go names as allowed in parallel; absent that, wait)". **Ignore that clause.** Other states' scrapes running, or starting, are not a reason to wait and need no naming in a go.

**G2 now reads (real constraints only):**
* No ddp-sync job or run for South Dakota itself in the last 10 to 12 minutes (a second trigger answers 409: the per-state lock).
* No South Dakota archive or LegBot step running for South Dakota.
* Do not start the run in the Sunday 02:00 to 04:30 UTC weekly slot (G4 stands; South Dakota's own scheduled Sunday 02:00 run is its next read anyway).
* An image or manifest rollout needs an empty cluster, but that is the rollout's own gate, not this run's: the re-read is a manual trigger on an image that is already registered.
* LegBot, if it ever follows a run, shares the single CAMS/MLX line and queues: that is queueing, not a reason to hold a scrape.
* During the run: the 45-minute silence stop rule (unchanged); "once, no retry" (unchanged: it means this one scrape is not repeated on failure, not that it waits for others).

Everything else in `be88553` stands, including: nothing starts until the PM's note names the image carrying `6c0ea9aa`, and Part 2 needs a go note quoting Ramon's own words naming South Dakota.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
