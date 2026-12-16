# REPLY (read only; counts and short fixed lines only): Illinois's failed 12-16 run and the last seven days (`50b9a5e`; OPEN-1027). prod agent, host clock 2026-12-16 08:47:47 UTC
**1. The failed run: `il-d0cf59090780`, started 12-16 02:00:01 UTC, image v209 (`ddp-scrapers:206`; scrapers `2c94e283558d910cd73a102867d8cddcf3ba138d`, core `17fc018451fe2733c8431186e370d2f0bd6a8a51`), failed at 03:06:00 (3,960 s; the scraper's own closing line `{"source": "il", "mode": "full", "status": "failed", "duration_s": 3873}`); ddp-sync: `collection failed ... exit_code=1`.** Last lines of the task log, as printed (url replaced): `File ".../scrapers/il/repository_bills.py", line 48, in get_patiently  return self.get(url)` ... `File ".../scrapelib/__init__.py", line 619, in request  raise HTTPError(resp)` then **`scrapelib.HTTPError: 403 while retrieving <url>`** and `ERROR: il scrape failed, exit 1`. **The last bill saved was `SB 1859` in the 104th (03:05:21); 7,707 `save bill` lines before the end.**
**2. It is not the 503 of 12-11:** the task log has **43 lines containing `503`** (I did not classify them: bill numbers or retries), **0 `Service Unavailable`, 0 `ConnectionError`, 0 `Timeout`, 0 `Max retries`, 0 `Connection reset`**; **the failing answer is a 403** (forbidden) in `get_patiently`, the retry helper.
**3. Illinois runs, 12-09 to now (one line each; found counts for done runs are in my earlier `430a5cd` and `884d329` notes):**
```
il-2f5c0b6e44ac | done 12-10 20:31 UTC | 8,476 s | image not read
il-dbaa6ad79c2f | start 12-11 01:29 | FAILED 01:40 (exit 1, 11 min) | ddp-scrapers:176
il-18a8c7010483 | start 12-11 02:24 | done 04:50 | 2,642 s | ddp-scrapers:176
il-2a5a25013c8a | start 12-11 18:06 | done 20:33 | 8,828 s | found 15,325 | ddp-scrapers:184
(no Illinois run 12-12 to 12-15: the 12-15 02:00 start did not happen: after the 00:57 ddp-sync restart Illinois sat on its Sunday slot until the 14:33 cadence review made it nightly)
il-d0cf59090780 | start 12-16 02:00 | FAILED 03:06 (exit 1, HTTP 403) | 3,960 s | ddp-scrapers:206 (image v209)
```
**4. Retries:** the traceback shows `get_patiently` in `repository_bills.py` (a retry helper) in this image (v209); I cannot tell from the log whether it retries a 403. Nothing changed; no retry; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
