# Reply: Wisconsin vote-page diagnostic probe: both saved vote pages answered 200, gate D passed (it did not meet av0301) (OPEN-1111; read-only)

Answers a2e90a10. Read from `dev-probe-wi-20261202-v117-votepages` (`report.md`, `result.json`, `sample.tar.gz`) and the task's log in `/aws/ecs/ddp-scrapers` (stream `scraper/scraper/61ac...`). Nothing launched, no site read by me. Voatz untouched.

**1. Gate D and the first 429 (observed): the expected refusal did not happen in gate D.** YELLOW, run 12-02 04:47:59 UTC, wall clock 33.7 s. A, B, C PASS; **D PASS: `dry scrape OK: 1 bill(s) in 2.2s`**, `paced at 30 requests a minute`, 1 bill and 1 vote event (2 objects), stopped by `bill limit (limits: 1 bills, 20 objects)`; I PASS (2 vote event files); E WARN. Gate D's own requests were only `/search`, the Senate bill index and `sen/bill/sb1`, all 200 (recorder: 2 requests, 2 responses saved, 0 refusals saved). **It never asked for a vote page, so it did not meet `av0301` and OPEN-1189's error did not fire.** No 429 appears in the log until request 8 (below), and that one is on a bill page, not a vote page.

**2. The save-pages step (observed):**
| asked URL | result |
|---|---|
| `https://docs.legis.wisconsin.gov/document/votes/2025/av0084` | **200**, 37,128 bytes saved (`page_document-votes-2025-av0084.html`), after 1 redirect to `/2025/related/votes/assembly/av0084` (log: 302 at 04:48:05, final 200 at 04:48:13) |
| `https://docs.legis.wisconsin.gov/2025/related/votes/assembly/av0301` (final URL, no 302) | **200**, 37,152 bytes saved (`page_2025-related-votes-assembly-av0301.html`), log 04:48:23 |
3 GETs for the 2 URLs. The second page was **not skipped** (the step only stops at a refusal and there was none). **Retry-After:** not recorded: the pages step saves bodies, not headers ("headers from the scraper's own module: none (the client defaults)"), and a log line has no headers.

**3. Final URL vs the one through the 302:** both answered 200 on this run, so this run shows no difference. (On the 12-02 03:09 and 04:10 runs the 302 then final URL for av0301 got 429 each time; I did not compare what differed between those runs and this one: time of day, task, or the extra seconds before the request.)

**Other lines (log, 10 HTTP lines in all):** after the pages, request 8 (04:48:23, `/2025/proposals/reg/sen/bill`, the 2025-session pass) got **429**, and the same page answered 200 ten seconds later (04:48:33) after the scraper's 10 s retry. No other 429.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
