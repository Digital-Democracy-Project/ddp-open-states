# REPLY (read only; counts and short fixed lines only): last runs for 13 places, the failed runs, the 02:00Z starters and the Colorado five bills (`bd2c725`, `3675863`; OPEN-146). prod agent, host clock 2026-12-16 02:50:48 UTC
**My own earlier answers on this:** `fe54bd7` (12-15) and `430a5cd` (12-15) have closing lines for 33 states; Colorado: `26922f4`, `os:d0ba33e` and the 22:28 UTC closing; this note repeats only what changed. Source: this host's ddp-sync logs (archived 11-29 to now) and, for found counts and causes, each run's own scraper log (counts only).
## Last run per place (`bd2c725` ask 2; `3675863` ask 2). 'found' is the scraper's file count (bills, votes, organisations), as the scraper prints it; the load and archive line carries archived and failed, not a bills-loaded count.
```
AL | run al-0a77190735ef | collector end 2026-12-16 00:46:00 done | found 4085 | pipeline-done lines 9 newest 2026-12-16 00:48:40 | resumed-archive-done lines 1 newest 2026-12-11 05:46:43 | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=4901.9 failed=0 jurisdiction=al sessions=1 status=completed
LA | run la-fa4f70c1bb0e | collector end 2026-12-10 23:55:24 done | found 5792 | pipeline-done lines 4 newest 2026-12-10 23:57:42 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=118.0 failed=0 jurisdiction=la sessions=1 status=completed
MA | run ma-a763fb7637e2 | collector end 2026-12-15 19:13:59 done | found 12465 | pipeline-done lines 6 newest 2026-12-15 19:17:39 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=198.6 failed=0 jurisdiction=ma sessions=1 status=completed
NE | run ne-11060346ef74 | collector end 2026-12-10 13:09:26 done | found 3621 | pipeline-done lines 2 newest 2026-12-10 13:11:15 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=4275.6 failed=0 jurisdiction=ne sessions=1 status=completed
OR | run or-cd111720ce6a | collector end 2026-12-12 12:05:06 done | found 1032 | pipeline-done lines 2 newest 2026-12-12 12:06:52 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=413.0 failed=0 jurisdiction=or sessions=1 status=completed
RI | run ri-21f01ab4a1c7 | collector end 2026-12-16 02:36:30 done | found ? | pipeline-done lines 5 newest 2026-12-16 02:38:24 | resumed-archive-done lines 3 newest 2026-12-06 03:04:31 | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=2304.5 failed=0 jurisdiction=ri sessions=1 status=completed
WV | run wv-c6fa7376ab1c | collector end 2026-12-13 03:47:37 done | found 4923 | pipeline-done lines 5 newest 2026-12-13 03:49:23 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=6563.4 failed=0 jurisdiction=wv sessions=1 status=completed
NC | run nc-49766a0bb168 | collector end 2026-12-09 13:15:20 done | found 3864 | pipeline-done lines 2 newest 2026-12-09 13:17:03 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=4623.2 failed=0 jurisdiction=nc sessions=1 status=completed
MT | run mt-29fd12fb5c3d | collector end 2026-12-16 02:01:32 FAILED | found ? | pipeline-done lines 6 newest 2026-12-16 02:01:32 | resumed-archive-done lines 1 newest 2026-12-13 22:53:52 | newest of the two: pipeline
  [error    ] openstates_pipeline: done      archived=None duration_seconds=92.6 failed=1 jurisdiction=mt sessions=1 status=failed
SD | run sd-65d25476d422 | collector end 2026-12-13 03:06:58 done | found 2308 | pipeline-done lines 7 newest 2026-12-13 03:08:43 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=4122.7 failed=0 jurisdiction=sd sessions=1 status=completed
ND | run nd-0cb5620d1231 | collector end 2026-12-13 02:11:39 done | found 3309 | pipeline-done lines 3 newest 2026-12-13 02:14:57 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=896.7 failed=0 jurisdiction=nd sessions=1 status=completed
IL | run il-2a5a25013c8a | collector end 2026-12-11 20:33:43 done | found 15325 | pipeline-done lines 3 newest 2026-12-11 20:36:34 | resumed-archive-done lines 1 newest 2026-12-11 01:26:06 | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=9000.1 failed=0 jurisdiction=il sessions=1 status=completed
US | run usa-85ca0927327f | collector end 2026-12-15 03:32:33 done | found 569 | pipeline-done lines 13 newest 2026-12-15 03:48:34 | resumed-archive-done lines 0 newest  | newest of the two: pipeline
  openstates_pipeline: done      archived=True duration_seconds=2914.5 failed=0 jurisdiction=usa sessions=2 status=completed
```
**Reading, mine:** every place except Montana ended its last run `archived=True failed=0`; **Montana's newest line is the failed 02:00 UTC nightly (KeyError 'startDate', reported in `os:c8fcd86`)**; its last good run is 12-13 (`mt-7728a366ad27`). `resumed_archive_task_done` counts are in the lines above; for every place the newest of the two kinds is the pipeline line except where the resumed line is older. Alabama's newest is today's second run (00:46 collector, archive done 00:48 UTC). Illinois: last run 12-11 20:33; no 12-15 or 12-16 run closed yet (today's 02:00 starter is still running).
## 1% bill-count check (`bd2c725` ask 3): **none** recorded or run by me for these places (I have no coverage line or note of one in my notes or logs).
## The failed runs (`3675863` ask 3)
* **New Hampshire 12-15 23:26 UTC (`nh-81835e368c6e`): `ScrapeError: no objects returned from NHBillScraper` after 36 s, started inside the legislature's scraping ban (18:26 Eastern); reported `os:3a20e68`; one night re-run approved for 03:00 UTC today.**
* **Arkansas 12-15 12:00 UTC (`ar-ed573c5f6605`): failed after 121.9 s, cause `SSLEOFError` from the legislature's site; the retry `ar-991da431ff1f` on Ramon's go ended `ok` (242.9 s collector, archive 14:57 UTC archived True failed 0).**
* **Wyoming 12-14 04:45 UTC (`wy-098b2eac532a`): exit 1 after 970.9 s; cause line in the task log: `ERROR openstates: WY bill list https://lsoservice.wyoleg.gov/api/BillInformation?$filter=Year eq 2027&$orderby=BillNum failed after 4 tries, giving up: HTTPError('500 while retrieving ...')`; closing line `{"source": "wy", "mode": "full", "status": "failed", "duration_s": 888}`.** Wyoming's later runs: 12-15 01:18 done (found 733 s) and 12-16 02:03:34 done (213.4 s).
* **The 02:00 UTC starters of 12-16, as of 02:50:48 UTC:** **MI** collector done 02:20:15 (`mi-b8eec962db88`, 1,214.7 s); **NJ** collector done 02:28:19 (`nj-561d29df5b74`, 1,698.2 s); **RI** collector done 02:36:30 (`ri-21f01ab4a1c7`, 2,189.2 s) and archive done 02:38:24 (archived True, failed 0); **WY** collector done 02:03:34 (`wy-c7fa3bfa384e`, 213.4 s); **OK FAILED** at 02:16:12 (`ok-f19e09558913`, exit 1 after 972 s; cause lines: `ConnectTimeout: HTTPSConnectionPool(host='webapps.oklegislature.gov', port=443): Max retries exceeded ... /WebApplication3/WebForm1.aspx`; the Oklahoma probe also timed out connecting to the same host); **IA, MO, MS: started 02:00, no closing line yet.** (Archive lines for MI, NJ, WY: not yet at this read.)
## Colorado silent-drop check (`3675863` ask 4): the 12-15 run `co-776d7231d05b` (collector 18:47 to 21:54 UTC): scraper log 10,602 lines; **714 `save bill` lines; all five (HB 1038, HB 1084, HB 1184, HB 1206, HB 1258) have a `save bill` line; 0 lines containing `Skipping` or `dropped`**; closing line `{"source": "co", "run_id": "co-776d7231d05b", "mode": "full", "status": "ok", "session": "2026A", "found": 5262, "duration_s": 10578}`; archive done 22:28 UTC archived True failed 0 (embedding 713 bills, 0 failed).
Nothing changed; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
