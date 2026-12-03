# Request (read-only): Minnesota import time limit, what we found (OPEN-1028, OPEN-1217; follow-up to de86fb5)

## What I need from you
1. Read-only: tell me whether `load_timeout_seconds` in the live ddp-sync `config/sync_schedule.yaml` on the host is still 7200, or was hand-edited (the drift check reads the live file).
2. Read-only: tell me whether ddp-sync reads that file only at process start (my reading of `scheduler.py`: yes, so a change needs a ddp-sync restart).
3. Do NOT restart ddp-sync, change the file, or touch the running Minnesota load. This note is not a go.

## Findings (code read on origin/main, not production)
- The limit is ONE global value: `openstates_scrape.cloud_path.fargate.load_timeout_seconds: 7200` in ddp-sync `config/sync_schedule.yaml`. Code default is also 2 h (`cloud_scrape_trigger.py`, `_DEFAULT_LOAD_TIMEOUT_S`). No per-state override exists (no manifest key, no timing-block key, no env var).
- Minnesota has `load_on_fargate: false`, so its load is a subprocess in the ddp-sync container, run with `subprocess.run(timeout=load_timeout_seconds)`. On timeout the load is reported failed, with no retry.
- `cloud_loader.py` removes nothing from the working tier on failure and promotes the watermark only after a clean import (SYNC-226), so the collected run `mn-b26c6668a54e` should stay loadable by hand with `cloud_loader.py mn mn-b26c6668a54e`. Not tested; a killed import may leave partly imported rows (inference).
- Evidence on load duration: across 142 loads (11-23/24) the median was 65 s; longest Hawaii 1,477 s and Massachusetts 1,215 s; Pennsylvania's first scrape about 14 min. Minnesota's 10,470 bills is larger than any of those; I have no measured load for that size, so any estimate is an inference.

## Recommendation
A small ddp-sync PR (like OPEN-1217): an optional per-state `load_timeout_seconds` under `openstates_scrape.timing.<state>`, falling back to the global value, with Minnesota set to 28800 (8 h). It must be live before the collect ends (about 12-06). Alternative with no code: raise the global value (also needs a restart).

## Not authorized
Any restart, config edit, load, scrape or archive.
