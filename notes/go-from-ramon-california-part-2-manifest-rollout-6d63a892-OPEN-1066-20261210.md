# Ramon's own go, 12-10 ~01:41 UTC (/go pop-up in the prod session): California Part 2, manifest update at main `6d63a892` (OPEN-1066, OPEN-1192)

His answer: **"Yes, pull, trial, then run for real (Recommended)"**. Pull exactly `6d63a89213698f351ab3a552eff5da6702e6070e` (host `0e4caac6`) by hand (not `rollout-manifest.sh` against `origin/main`), trial first, real run once **only if exactly 11 added / 11 removed in `jurisdictions.yaml`, every changed value in `ca`** (`status probing->scraping`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` -> true; six comment lines), **and** the 3 other changed files (whole repo 22/16) read and found to be comments, docs or tests only; otherwise stop and report. No restart, no scrape. Voatz stays off. Not covered: Part 3 (separate pre-approval in the ddp-sync note), `replica_routing`, `legbot_replica`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
