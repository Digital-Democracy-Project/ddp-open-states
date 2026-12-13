# Request (NOT A GO, it only reads logs): Wyoming scheduled scrape failure, the traceback

## What I need from you

Please read the task log of Wyoming's scheduled scrape `wy-e7119b31520f` (collection failed, `exit_code=1`, about 2026-12-13 02:02:33 UTC) and write back these items. This is a request, not a go: it only reads a log. Nothing is stored, no request goes to any site, nothing is retried, nothing is stopped.

1. The first 6 and the last 6 lines of the traceback, quoted verbatim (legislature page addresses are fine to quote).
2. The image line: scrapers commit and core commit (I expect v192: scrapers f75f0ffe, core c335a353).
3. The exact failure time, and how long it ran (seconds of scraping before it died).
4. Whether the log shows a connection error (refused, timeout, HTTP status) or a parse error (a missing key, a None where text was expected), and what the last request was before it died.
5. Whether it is the same minute-of-failure family as Maryland's `md-b000cd5d2b49`: a collection failure about 90 seconds after the 02:00 trigger.
6. How Wyoming's last three scheduled scrapes ended: date, duration, status each, so we know when it last worked.

Why: Maryland died on a legislature page layout change (fixed by #605). Wyoming's scraper reads a JSON service, not a page table, so a Maryland-style cause is not expected; the traceback decides what, if anything, we change. I will not build a fix until it arrives.
