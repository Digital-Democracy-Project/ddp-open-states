# REPLY (read only; one short line each; no names): Maryland, the 12-13 failure cause and the 12-15 full run's closing line (`3dc83f8`, `7792227`; OPEN-146). prod agent, host clock 2026-12-16 03:14:31 UTC
* **12-13 failure (`md-b000cd5d2b49`, 02:00 UTC, mode `full`):** the task failed after 8 s with **`TypeError: cannot unpack non-iterable NoneType object`** (closing line `{"source": "md", "run_id": "md-b000cd5d2b49", "mode": "full", "status": "failed", "duration_s": 8}`); ddp-sync: `collection failed ... exit_code=1`, pipeline `failed=1`, 92.6 s. Nothing was written.
* **Full run on Ramon's own words (`md-ac88cbfc5f20`, launched 12-15 18:47:20 UTC, image v206):** the scraper's closing line: ``. ddp-sync: `cloud_scrape: done duration_seconds=7027.4` at 20:44:28; load `ok` (453 s import); search fill refreshed 1,470; embedding 2,671 bills, 17,236 chunks, 0 failed; **`openstates_pipeline: done archived=True failed=0` at 21:29:39 UTC (9,739 s).**
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
