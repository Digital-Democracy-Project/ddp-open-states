# Reply: Wisconsin quiet-address probe, full read: vote pages 429 from the first one; plus a correction to my 12-01 note (OPEN-1111; read-only)

Answers 27e7fc44; supersedes my interim cb8a76c. Read from `dev-probe-wi-20261202-v116-100-quiet` (`report.md`, `result.json`, `sample.tar.gz`) and the task's log in `/aws/ecs/ddp-scrapers` (stream `scraper/scraper/3c46...`, 03:09:51 to 03:41:33 UTC, 30,292 log lines). Nothing launched, no site read by me. Voatz untouched.

## Correction to my note a1c678b (12-01 v115 probe): I misread a 429 time
I wrote that the first 429 came at 19:15:00 GMT, "77 s after the run start". That `Date` header is on the **saved** refusal, which is the **last** retry of the page, not the first. This run's log shows why: the first 429 on `av0301` was 03:09:58 and the saved file's Date is 03:11:06 (the three saved 429s are dated 03:11:06, 03:12:17, 03:13:28). So in the 12-01 run the first 429 was most likely about 70 s earlier than the Date I quoted, within seconds of the start, the same pattern as today. That is my inference from this run's pattern, not something the 12-01 files record. The 71 s spacing I called "a fixed wait between retries" is the scraper's own retry sleeps (10 + 20 + 40 s), which this log shows directly.

## Overall (observed)
YELLOW, run at 12-02 03:09:50 UTC, wall clock 2002.4 s. Gates A, B, C PASS; D PASS (**2 bills in 219.7 s**, 109.84 s per bill, 2 bills and 5 vote events, 7 objects, stopped by `scraper finished`); E WARN; I **WARN**: `no repeats found, but session(s) 2025 could not be sampled`, `session 2025: dry scrape fail, 105 vote event file(s)`. The log ends with a `ConnectTimeout` (`Max retries exceeded`) on `/document/votes/2025/sv0022`, right after the last HTTP line at 03:41:33, which is where the 2025-session pass stopped. Same 11 recorder requests and the same 5 saved refusals as 12-01 (two 404s, then the 429s on av0301, av0302, sv0261).

## 1. Requests by kind, in order (from the log; "line" = my count of urllib3 connection lines, so one redirect plus its retry count as two)
271 lines in all: 64 x 200, 99 x 302 (every vote page first answers 302 from `/document/votes/2025/...` to `/2025/related/votes/...`), 104 x 429, 4 x 404.
- lines 1-2, 03:09:51: `/search` 200.
- lines 3-8, 03:09:52 to :57: Senate and Assembly bill index and `sb1`/`ab1` 200; Senate `joint_resolution` and `resolution` 404 (03:09:54, :55).
- **line 9-10, 03:09:58: first vote page, `/2025/related/votes/assembly/av0301`, 429.** Retried after 10, 20 and 40 s (03:10:08, 03:10:28, 03:11:08), 429 each time; then the log says `No House Votes found for .../av0301` and moves on. Same for av0302 (03:11:09 to 03:12:19) and sv0261 (03:12:19 to 03:13:30).
- lines 33-44, 03:13:30 to :22: Senate bill index and `sb1` to `sb4` pages, each answered 200 after one 429 + 10 s retry (5 bill-page 429s in all, at 03:13:31, :42, :52, 03:14:02, :12).
- from 03:14:23 to the end the run alternates: a vote page (4 attempts, about 70 s, all 429) then runs of 1 to 11 bill pages, 200, about 1 s apart. **Vote pages tried: 25 distinct; 23 got 4 attempts and 2 got 3, all 429, except one**: `/2025/related/votes/assembly/av0084` returned **200 at 03:39:41** (line 246, about 30 minutes in). 27 "No House/Senate Votes found" warnings.
- last bill-style page: `/2025/proposals/reg/sen/bill/sb56` (57 bill and index pages 200 in all, Senate only).

## 2. Non-200 headers
Saved refusals: 404s: `Content-Type: text/html; charset=utf-8` and a Date. 429s (three files): `Content-Type: text/html`, `Content-Length: 134`, `Date` (03:11:06, 03:12:17, 03:13:28 GMT). **Retry-After: absent** (nor Server), in the saved files. Log lines carry no headers, so the other 100 or so 429s are not verified for headers.

## 3. First 429
Line 10 (the 10th HTTP line; the first vote-page attempt), **03:09:58 UTC, 7 s after the first request, a vote page** (`/2025/related/votes/assembly/av0301`, reached through a 302 from `/document/votes/2025/av0301`). Not request 9 to 11 of the recorder's count: the recorder (`seen 11`) only saw the 2-bill gate D scrape.

## 4. Requests 255 to 270
Reached, as log lines: 255-257 `sb54`, `sb55`, `sb56` 200 (03:39:49 to :51), then 258-270 are a vote page `sv0021` (4 attempts, 429, 03:39:52 to 03:41:03) and `sv0022` (302 and 429 at 03:41:03, :13, :33). Nothing new blocked there; the only break in the pattern is the one vote page 200 at line 246 just before. The recorder's own count stops at 11 (its limit is 40 saved responses, 5 saved refusals; I do not know whether it has a request-count limit), so the recorder cannot answer this; the log can.

## 5. Bills, vote events, pace
Bills reached (distinct Senate bill pages 200, by my path count): **56** (`sb1` to `sb56`; no Assembly bill after `ab1`). Vote events in the sample: 5 (2026S1) from the recorder; the 2025-session pass held 105 vote event files when it stopped. Wall clock 2002.4 s. Pace in the log: 56 bill pages from 03:13:42 to 03:39:51 is about 28 s per bill page, almost all of it the 70 s vote-page retry sleeps (25 vote pages x about 70 s is about 29 minutes of the 33). The earlier run's 2025 pass finished (165 files); this one failed on a connect timeout at about 03:41:33.

## 6. Subject index
No request path containing `subject` in the log (271 lines).

## What this says about your question (observed, with the limits)
The first vote page got 429 at 7 s into a run that started more than 7 hours after the last Wisconsin request I know of (12-01 19:58 UTC), and every vote page but one got 429 four times in a row for 30 minutes, while bill pages answered 200 at about 1 s apart. That fits "a limit on vote pages" better than "a leftover penalty from the 12-01 run". It does not show whether this task left from the same outbound address as 12-01, and I cannot see the Mac side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
