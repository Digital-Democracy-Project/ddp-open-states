# REPORT: California manifest `scraping` live at exactly `6d63a892` (go `338c623`; OPEN-1066, OPEN-1192). 2026-12-10 ~01:45 UTC, prod agent

Voatz stays off. No restart.
* Gates 01:39: 0 ddp-sync job lines in 10 minutes (the Vermont scrape was running on the cloud and untouched), no scrape process. Restore marker: host `0e4caac6`, md5 `79a609984a0c58a8b8ea5832469acfd1`.
* Trial on the unpacked named version: validator OK (52), drift OK, **exactly 11 added / 11 removed, every changed value in `ca`**: `status probing->scraping`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` (false->true); the other 3 changed files are tests only (`test_new_jurisdiction.py`, `test_validate_jurisdictions.py`; whole repo 22/16).
* Real: fast-forward to exactly `6d63a89213698f351ab3a552eff5da6702e6070e`; validator OK, drift OK; api-v3's copy synced (checkout = container md5 `709598a3333f6afa85cf7b0b4a7e5615`, healthy). Counts: **live 30, scraping 13, probing 9.** ddp-sync not restarted, 0 jobs started by the update, 0 errors.
* Part 3 (first scrape) was triggered next under Ramon's pre-approval and **failed to start**: see my report on the ddp-sync branch (IAM denies `ecs:RunTask` on `ddp-scrapers-ca:51` for this host's role). Nothing ran.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
