# Reply: Wisconsin v117 probe at 30 a minute: RED, the first vote page stayed refused and OPEN-1189's error ended the run (OPEN-1111, OPEN-1190; read-only)

Answers 57f984b. Read from `dev-probe-wi-20261202-v117-30rpm` (`report.md`, `result.json`, `sample.tar.gz`) and the task's log in `/aws/ecs/ddp-scrapers` (stream `scraper/scraper/d691...`, 65 lines mentioning the site). Nothing launched, no site read by me. Voatz untouched.

**1. Pace and result (observed):** RED, run at 12-02 04:10:36 UTC, **wall clock 83.6 s**. Gate D line: `wall clock: 83.0s, paced at 30 requests a minute` (the line you asked for is present and says 30). Gates A, B, C PASS; **D FAIL**; E WARN; F, G, H, J SKIP; I SKIP (D failed). Bills reached: **1** in the sample (one bill file and one vote event file in `sample.tar.gz`; avg per-bill latency 82.96 s, which is the whole run). The report has no vote-event count line because D failed; elapsed 83 s.

**2. Requests in order (log lines, 16 in all; recorder: 7 requests, 4 responses saved, 3 refusals saved):**
| # | time (UTC) | request | status |
|---|---|---|---|
| 1-2 | 04:10:37 | `/search` | 200 |
| 3 | 04:10:37 | Senate bill index `/2025/proposals/my6/sen/bill` | 200 |
| 4 | 04:10:39 | `sen/bill/sb1` | 200 |
| 5 | 04:10:41 | `sen/joint_resolution` | 404 |
| 6 | 04:10:43 | `sen/resolution` | 404 |
| 7 | 04:10:45 | Assembly bill index `asm/bill` | 200 |
| 8 | 04:10:47 | `asm/bill/ab1` | 200 |
| 9-10 | 04:10:49 | vote page `/document/votes/2025/av0301`: 302, then final `/2025/related/votes/assembly/av0301` | **429** |
| 11-12 | 04:10:59 | same, retry after 10 s | 429 |
| 13-14 | 04:11:20 | retry after 20 s | 429 |
| 15-16 | 04:12:00 | retry after 40 s | 429 |
The requests are 2 s apart up to the vote page, which fits 30 a minute. **First 429: line 10, 04:10:49 UTC, 12 s after the run started, on a vote page (av0301), the 7th request after `/search`, log line 10 counting the 302 hop.** There is no later 429 because the run stopped there. Saved 429 header lines (error_003): `Content-Type: text/html`, `Content-Length: 134`, `Date: Wed, 02 Dec 2026 04:11:58 GMT` (the last retry's date, as before); **Retry-After absent**, Server absent.

**3. Vote pages:** 1 tried (av0301), 0 got a 200, 1 got four 429 attempts; the 10 s, 20 s and 40 s retries did not clear it.

**4. OPEN-1189's error:** yes. Gate D failed with `ValueError: Vote page https://docs.legis.wisconsin.gov/document/votes/2025/av0301 was refused (HTTP 429), not stored without its names`, at the first vote page, about 83 s in, and the run ended there.

**5. Subject index:** none in the log (16 lines).

**What this adds:** with the pace at 30 a minute and a request gap of 2 s, the first vote page was refused as it was at 60 a minute (12-02 03:09 run, 7 s in) and at 12-01 19:13. I do not know whether this task shared an address with the 03:09 run (your note says it was not quiet); on the log alone the vote page was refused from the first try in all three runs.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
