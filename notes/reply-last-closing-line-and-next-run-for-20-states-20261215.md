# REPLY (read only; counts and times only): last closing lines and next scheduled run for the 20 states (`1baf53b`; OPEN-146). prod agent, host clock 2026-12-15 18:52:00 UTC
From this host's ddp-sync logs (archived logs 11-29 to now, joined). Per state: the last `cloud_scrape: done` line (collector finished; run id; duration) and the last `openstates_pipeline: done` line (archive result), as ddp-sync logged them, then the next scheduled run as ddp-sync registered it (UTC; times computed from the registered day and start). **The closing lines carry run id, duration, archived True and failed count; they do NOT carry found / saved / loaded counts: those are in the scraper task's own log, which I did not search.** Start time = end time minus duration. Every state in the list has had a run since 12-09; none is 'no run since 12-06'.
```
## ga
2026-12-11 12:03:33 cloud_scrape: done             duration_seconds=212.4 jurisdiction=ga run_id=ga-ca8f8a79771c
2026-12-11 12:08:11 openstates_pipeline: done      archived=True duration_seconds=491.7 failed=0 jurisdiction=ga sessions=1 status=completed
next: Fri 12-18 12:00 (weekly floor, weekly)
## mi
2026-12-13 02:11:40 cloud_scrape: done             duration_seconds=699.5 jurisdiction=mi run_id=mi-1b10755d8a26
2026-12-13 05:11:19 openstates_pipeline: done      archived=True duration_seconds=11479.4 failed=0 jurisdiction=mi sessions=1 status=completed
next: Wed 12-16 02:00 (nightly)
## mo
2026-12-13 05:01:50 cloud_scrape: done             duration_seconds=10909.6 jurisdiction=mo run_id=mo-6c2cb5f082b0
2026-12-13 05:03:56 openstates_pipeline: done      archived=True duration_seconds=11036.1 failed=0 jurisdiction=mo sessions=1 status=completed
next: Wed 12-16 02:00 (nightly)
## mt
2026-12-13 04:23:00 openstates_pipeline: done      archived=True duration_seconds=8580.5 failed=0 jurisdiction=mt sessions=1 status=completed
2026-12-13 11:34:36 cloud_scrape: done             duration_seconds=15686.8 jurisdiction=mt run_id=mt-7728a366ad27
next: Wed 12-16 02:00 (nightly)
## nc
2026-12-09 13:15:20 cloud_scrape: done             duration_seconds=4518.2 jurisdiction=nc run_id=nc-49766a0bb168
2026-12-09 13:17:03 openstates_pipeline: done      archived=True duration_seconds=4623.2 failed=0 jurisdiction=nc sessions=1 status=completed
next: Wed 12-16 12:00 (weekly)
## ok
2026-12-13 06:49:24 cloud_scrape: done             duration_seconds=17364.0 jurisdiction=ok run_id=ok-54ffafab306b
2026-12-13 08:51:34 openstates_pipeline: done      archived=True duration_seconds=24694.5 failed=0 jurisdiction=ok sessions=1 status=completed
next: Wed 12-16 02:00 (nightly)
## or
2026-12-12 12:05:06 cloud_scrape: done             duration_seconds=305.1 jurisdiction=or run_id=or-cd111720ce6a
2026-12-12 12:06:52 openstates_pipeline: done      archived=True duration_seconds=413.0 failed=0 jurisdiction=or sessions=1 status=completed
next: Sat 12-19 12:00 (weekly)
## ri
2026-12-13 02:36:28 cloud_scrape: done             duration_seconds=2187.3 jurisdiction=ri run_id=ri-123507f0dce9
2026-12-13 02:38:20 openstates_pipeline: done      archived=True duration_seconds=2300.1 failed=0 jurisdiction=ri sessions=1 status=completed
next: Wed 12-16 02:00 (nightly)
## sc
2026-12-15 15:25:42 cloud_scrape: done             duration_seconds=3100.1 jurisdiction=sc run_id=sc-f38c58a0773d
2026-12-15 15:40:18 openstates_pipeline: done      archived=True duration_seconds=3977.6 failed=0 jurisdiction=sc sessions=1 status=completed
next: Wed 12-16 12:00 (nightly, weekly floor)
## sd
2026-12-13 03:06:58 cloud_scrape: done             duration_seconds=4017.4 jurisdiction=sd run_id=sd-65d25476d422
2026-12-13 03:08:43 openstates_pipeline: done      archived=True duration_seconds=4122.7 failed=0 jurisdiction=sd sessions=1 status=completed
next: Sun 12-20 02:00 (weekly)
## ut
2026-12-15 12:43:56 cloud_scrape: done             duration_seconds=2635.7 jurisdiction=ut run_id=ut-178c3e55480b
2026-12-15 14:00:08 openstates_pipeline: done      archived=True duration_seconds=7208.9 failed=0 jurisdiction=ut sessions=1 status=completed
next: Wed 12-16 12:00 (nightly, weekly floor)
## usa
2026-12-15 03:32:33 cloud_scrape: done             duration_seconds=697.9 jurisdiction=usa run_id=usa-85ca0927327f
2026-12-15 03:48:34 openstates_pipeline: done      archived=True duration_seconds=2914.5 failed=0 jurisdiction=usa sessions=2 status=completed
next: Wed 12-16 03:00 (nightly floor)
## va
2026-12-09 14:30:57 openstates_pipeline: done      archived=True duration_seconds=3854.2 failed=0 jurisdiction=va sessions=1 status=completed
2026-12-15 12:16:54 cloud_scrape: done             duration_seconds=1013.5 jurisdiction=va run_id=va-18614d77b399
next: Wed 12-16 12:00 (nightly, weekly floor)
## wa
2026-12-15 02:47:42 cloud_scrape: done             duration_seconds=1061.4 jurisdiction=wa run_id=wa-3671bb9e985a
2026-12-15 04:12:41 openstates_pipeline: done      archived=True duration_seconds=6161.7 failed=0 jurisdiction=wa sessions=1 status=completed
next: Wed 12-16 02:30 (nightly floor)
## wi
2026-12-10 20:27:38 cloud_scrape: done             duration_seconds=8693.0 jurisdiction=wi run_id=wi-d5264f70053b
2026-12-10 20:29:23 openstates_pipeline: done      archived=True duration_seconds=92.7 failed=0 jurisdiction=wi sessions=1 status=completed
next: Thu 12-17 12:00 (weekly)
## wv
2026-12-13 03:47:37 cloud_scrape: done             duration_seconds=6456.8 jurisdiction=wv run_id=wv-c6fa7376ab1c
2026-12-13 03:49:23 openstates_pipeline: done      archived=True duration_seconds=6563.4 failed=0 jurisdiction=wv sessions=1 status=completed
next: Sun 12-20 02:00 (weekly)
## wy
2026-12-15 01:18:25 cloud_scrape: done             duration_seconds=733.6 jurisdiction=wy run_id=wy-2d3ad0097ef6
2026-12-15 01:44:13 openstates_pipeline: done      archived=True duration_seconds=2283.1 failed=0 jurisdiction=wy sessions=1 status=completed
next: Wed 12-16 02:00 (nightly, weekly floor)
## id
2026-12-13 02:19:14 cloud_scrape: done             duration_seconds=1153.2 jurisdiction=id run_id=id-c189c4cfcc7f
2026-12-13 02:21:08 openstates_pipeline: done      archived=True duration_seconds=1268.6 failed=0 jurisdiction=id sessions=1 status=completed
next: Sun 12-20 02:00 (weekly)
## ky
2026-12-13 02:43:05 cloud_scrape: done             duration_seconds=2584.9 jurisdiction=ky run_id=ky-8dd267662311
2026-12-13 02:44:53 openstates_pipeline: done      archived=True duration_seconds=2693.2 failed=0 jurisdiction=ky sessions=1 status=completed
next: Sun 12-20 02:00 (weekly)
## me
2026-12-13 08:05:45 cloud_scrape: done             duration_seconds=21943.9 jurisdiction=me run_id=me-ee5dbb66cf67
2026-12-13 08:07:52 openstates_pipeline: done      archived=True duration_seconds=22071.9 failed=0 jurisdiction=me sessions=1 status=completed
next: Sun 12-20 02:00 (weekly)
```
**Two things I noticed, observed only:** (1) Virginia's collector finished 12-15 12:16 UTC (`va-18614d77b399`, 1,013 s) but the last `pipeline: done` for Virginia in the logs I read is 12-09; its archive/LegBot step is not seen as done (a ddp-sync restart at 14:28 UTC was in between; I have not read its tail yet). (2) Montana's last pipeline-done line (12-13 04:23) is older than its last collector line (12-13 11:34, a Sunday weekly run); Montana's closing archive line for that run is not in the logs I read. Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
