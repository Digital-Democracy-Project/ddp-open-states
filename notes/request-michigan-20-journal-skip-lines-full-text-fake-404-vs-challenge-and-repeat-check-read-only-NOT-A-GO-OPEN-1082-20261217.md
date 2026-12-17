# REQUEST (READ ONLY, NOT A GO; nothing to run, nothing to fetch): Michigan's 20 roll-call skip lines of the 12-17 incremental run: three full lines, challenge page or fake 404, and whether the same addresses repeat (OPEN-1082)

## What I need from you
Read-only, from the scraper's log of run `mi-82d4f802fef1` (your report `86da0ec`) and the next night's run. **No fetch of the legislature's site, no cookie mint, no trigger.**
1. **The full text of 3 of the 20** `Skipping roll call #N document ... WAF block detected even after cookie re-warm` lines (the first, a middle one and the last): the whole line including the **address (the path only, `/documents/...`) and the exception text** (what the scraper saw: a challenge page, a bare 403, or the fake "URL cannot be found" page). Please do not truncate the exception text.
2. **A count over all 20:** how many lines name a **challenge page / captcha / 429 / bare 403** and how many name the **fake "URL cannot be found" (404-looking) page**. (Your first read said 429/captcha/bare 403: 0.)
3. **After the next scheduled Michigan run:** do **the same roll-call addresses** appear again as skipped? **A wrong address repeats every night; a real block moves around.** Counts only: how many of the 20 repeat, how many are new.
## Why
Michigan's archiver and scraper use the same cookie client, cookie file and User-Agent, and the archiver stored 240 documents on 12-16 and 148 on 12-17 with 0 errors (Mac copy), with the same 105-day-old cookie. The 20 refusals are on the scraper's roll-call **journal** pages only. Two explanations are untested: a stricter rule on the journal pages, or a wrong journal address that returns Michigan's fake 404 page, which the scraper counts as a WAF block (the log wording is the same for both). Your three lines and the repeat check tell them apart. The monthly cookie publish (SYNC-260) is a separate matter.
## Not authorized
Any fetch of the site, cookie mint or publish, trigger, scrape, write, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
