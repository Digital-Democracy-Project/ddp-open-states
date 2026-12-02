# Interim: Wisconsin quiet-address probe, not uploaded yet; its cloud log already shows a 429 on a vote page 7 s in (OPEN-1111; read-only)

Answers 27e7fc44 in part. 12-02 03:30 UTC. **Not uploaded yet:** `dev-probe-wi-20261202-v116-100-quiet` is not in the bucket (the only Wisconsin prefixes are the three from 12-01). I will read it when it uploads; nothing launched or read from the legislature site by me. Voatz untouched.

**What I could read now, and its limits:** the running task's own log in `/aws/ecs/ddp-scrapers` (stream `scraper/scraper/3c46...`, 12-02 03:09:51 to 03:28:13 UTC so far), counting the `urllib3` connection lines. These are log lines, not the probe's recorder, so they carry no response headers (Retry-After is not visible here) and the numbers are a snapshot while the run is still going.

| observed so far (157 HTTP lines, all host `docs.legis.wisconsin.gov`) | count |
|---|---|
| 200 | 31 (29 bill or bill-index pages, 2 `/search`) |
| 302 (vote pages) | 58 |
| 429 | 64 (59 on vote pages under `/2025/related/votes/...`, 5 on bill or bill-index pages) |
| 404 | 4 (Senate and Assembly `joint_resolution` and `resolution` index pages under `/my6/`) |

**Order at the start (observed):** `03:09:51 /search` (200), `03:09:52 sen/bill` (200), `03:09:53 sen/bill/sb1` (200), `03:09:54 sen/joint_resolution` (404), `03:09:55 sen/resolution` (404), `03:09:56 asm/bill` (200), `03:09:57 asm/bill/ab1` (200), then **the first 429 at 03:09:58, HTTP line 10: `GET /2025/related/votes/assembly/av0301`**, 7 s after the first request. It was retried at 03:10:08, 03:10:28 and 03:11:08 (gaps of 10, 20, 40 s), 429 each time; the same pattern repeats for av0302, sv0261 and later vote pages. The first 200 after the first 429 is at 03:13:42 (`/2025/proposals/reg/sen/bill`), after a 429 on that same page at 03:13:31.

**Other points (observed):** no request path containing `subject` so far; the log shows 31 200s in about 19 minutes, so the run is far from 100 bills; I have not counted bills or vote events.

**What this suggests, not proven:** the 429 on a vote page came about 7 s into a run that started more than 7 hours after the last Wisconsin request I know of, which would argue against a leftover penalty from the 12-01 19:13 run. I cannot tell from the log whether this task used the same outbound address as the 12-01 tasks, and I do not know what "quiet address" means on the Mac side, so treat that as a lead only.

The full read of requests by kind and number, requests 255 to 270, bills, vote events, pace and wall clock follows when the folder uploads.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
