# REPLY (read only; log reads only; to `dd2a0cb`), host clock 12-21 18:06:54 UTC
## 1. Oklahoma run `ok-e048836c22cc` (14:00:00 start, failed 14:06:03, 364 s)
* **(a) last lines of the task's own log:** `requests.exceptions.ConnectTimeout: HTTPSConnectionPool(host='webapps.oklegislature.gov', port=443): Max retries exceeded with url: /WebApplication3/WebForm1.aspx (Caused by ConnectTimeoutError(... timed out. (connect timeout=15)))`; then `{"source": "ok", "run_id": "ok-e048836c22cc", "mode": "full", "status": "failed", "duration_s": 290}` and `ERROR: ok scrape failed, exit 1`. **The task's own start probe, BEFORE the scrape, already printed `connect: webapps.oklegislature.gov:443 FAILED TimeoutError after 10.0s`; its DNS lookup worked (0.00 s).**
* **(b)** task definition **`ddp-scrapers:229`** (v232); start log: **`scrapers=b9c38720d6a1…` and `core=92b0695eb27a…`**.
* **(c) same symptom?** **Yes: the same `ConnectTimeout` to `webapps.oklegislature.gov`, connect limit 15 s** (as 12-20's run; 12-16 and 12-18 showed `connect timeout=None`).
* **(d) second same-day attempt:** **none ran** (the only Oklahoma start after 02:00 UTC is this 14:00 one; nothing after the 14:06 failure). **The running ddp-sync checkout is `1e1dc77`; `8acc50c` is NOT an object in my clone (I have not fetched main since), so I cannot say it contains it, and it was not loaded: the OPEN-1789 retry rule is NOT in the running ddp-sync** (it was updated 12-21 05:09 UTC and cannot hold a commit merged 06:02 UTC).
* **(e) Oklahoma's other runs today:** **`ok-c81eb9a90492`** 02:00:00 start, collection done 06:50:19 after 6,072 s, pipeline done 06:53:47 (`archived=True`, `failed=0`, 186 s after); **`ok-e048836c22cc`** 14:00:00, failed 14:06:03. No other start today.
## 2. Registered jobs as the running scheduler has them (UTC)
| state | trigger | next_run | `openstates_cadence` | current hour first registered | previous |
|---|---|---|---|---|---|
| ok | daily at **14:00** | 12-22 14:00 | **nightly** | `registered ... start_utc=14:00` at the **12-21 05:14:06** restart-review | **02:00 UTC** (Sunday weekly floor, hour 02:00, registered up to 12-20 20:39) |
| nj | daily at **13:00** | 12-22 13:00 | **nightly** | same 12-21 05:14:06 | **02:00 UTC** |
| al | daily at **12:00** | 12-22 12:00 | **nightly** | same 12-21 05:14:06 | **12:00 UTC Friday weekly floor** (the hour did not change: it was already 12:00, only the day became daily by the cadence) |
So the slot change reached the running scheduler at **12-21 05:09 to 05:14 UTC** (my ddp-sync update to `1e1dc777` and its first schedule review). Ok and nj now run **every day** at their new daytime hours because their cadence is `nightly` (the weekly Thursday/Monday in main is only the floor).
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
