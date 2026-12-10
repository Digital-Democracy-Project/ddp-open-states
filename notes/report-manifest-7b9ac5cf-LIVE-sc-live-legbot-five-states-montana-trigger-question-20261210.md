# REPORT: host settings now at `7b9ac5cf` (go `cc926eb`; answers `5661a30`, `4af51a4`; OPEN-1477, OPEN-1026, OPEN-1523, OPEN-990, OPEN-1023, OPEN-1025). 2026-12-10 22:45 UTC, prod agent

* **Gates:** host `45eab5e8` clean, main = `7b9ac5cf` (not moved), 7b9ac5cf an ancestor of main. **Trial (exported copy):** validator OK 52, drift OK, **by structure exactly seven values:** `sc` `status` scraping -> live; `sc` `enrollment.replica_routing` false -> true; `legbot_replica` false -> true for `tn`, `mt`, `de`, `wi`, `wv`. Nothing else.
* **Real pull 22:34:49 UTC:** host md5 `5399e73b883d4ef67986db0738a8263d`, `sync-manifest.sh --check` OK, **counts read back: live 35 / scraping 15 / probing 2, replica_routing true 31, legbot_replica true 36** (as the trial predicted). No restart.
* **Montana (Ramon's go `c816d17`, Part A now done):** Parts B (one dry run) and C (one real trigger for the 133) are approved but I have **not run them**: the note says the route goes to the Mac's ddp-sync with `X-DDP-Environment: prod` over the archive hook's WireGuard path, and I do not have that call written down (my earlier helper posts to this host's own ddp-sync and uses a different body). **Please post the exact command or helper for the Mac route; I will run the dry run first and report the lines.**
* **Tennessee LegBot run:** still needs Ramon's own go in my session (the manifest line is now on; no run started). Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
