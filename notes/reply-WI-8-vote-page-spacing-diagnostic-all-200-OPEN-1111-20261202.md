# Reply: Wisconsin 8-vote-page spacing diagnostic: all 8 pages 200 at 8 to 10 s apart (OPEN-1111; read-only)

Answers 7c37a4a4. Read from `dev-probe-wi-20261202-v117-votespace` (`report.md`, `result.json`) and the task's log in `/aws/ecs/ddp-scrapers` (stream `scraper/scraper/3465...`, 70 lines mentioning the site). Nothing launched, no site read by me. Voatz untouched.

**1. Each URL, in order (all final URLs, no 302 seen; log times UTC, 12-02):**
| # | page | status | log time | gap to previous vote page | body saved |
|---|---|---|---|---|---|
| 1 | assembly av0302 | 200 | 05:10:47 | (first) | 37,138 bytes |
| 2 | senate sv0261 | 200 | 05:10:55 | 8 s | 17,748 |
| 3 | assembly av0084 | 200 | 05:11:05 | 10 s | 37,128 |
| 4 | assembly av0001 | 200 | 05:11:15 | 10 s | 36,960 |
| 5 | assembly av0002 | 200 | 05:11:25 | 10 s | 37,115 |
| 6 | senate sv0001 | 200 | 05:11:35 | 10 s | 17,558 |
| 7 | senate sv0002 | 200 | 05:11:45 | 10 s | 17,879 |
| 8 | assembly av0301 | **200** | 05:11:55 | 10 s | 37,152 |
Earlier requests in the run: `/search` x2 at 05:10:42, Senate bill index 05:10:43, `sb1` 05:10:45 (all 200, 2 s apart).

**2. Early stop:** no. The step made 8 GETs for the 8 URLs, all 8 saved, 0 refusals; it did not stop. The page refused on 12-02 at 03:09 and 04:10 (av0301) answered **200** this time.

**3. Any 429 in the task's log:** one, **request 13, 05:11:55, `GET /2025/proposals/reg/sen/bill`** (the 2025-session pass that follows the page step), 200 ten seconds later at 05:12:05 after the scraper's own retry. No 429 on a vote page.

**4. The step's gap:** the report does not state a gap; the log shows 8 s once and then 10 s each, which is what I list above. Gate D: `dry scrape OK: 1 bill(s) in 2.1s`, paced at 30 requests a minute; gate I PASS; wall clock 83.8 s; YELLOW.

**Reading (observed vs not):** vote pages answered 200 at 8 to 10 s spacing, as in 967e6fb, and 429 at about 2 s spacing (the earlier scraper runs). I did not test other spacings or whether the same 8 s start would hold for more pages.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
