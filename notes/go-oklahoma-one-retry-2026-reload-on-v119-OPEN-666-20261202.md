# GO: Oklahoma, ONE retry of the 2026 reload on image v119 (OPEN-666) -- written by the PM session from Ramon's own pop-up answer in the PM terminal

**Ramon's words (pop-up in the PM terminal, 2026-12-02 about 06:00 UTC = 01:00 EST).** Question asked: "Oklahoma: our cloud scraper times out reaching the Oklahoma legislature's site, though the Mac gets through. One test run (try 3) did connect in 77 seconds, so it may be a per-address block that changes between runs. May we do one retry of the 2026 reload on the newest image (confirming first that it is the live version)?" His answer: **"One retry of the 2026 reload (Recommended)"**.

This is the go for the request note `request-oklahoma-one-retry-2026-reload-on-v119-OPEN-666-20261202.md` (commit 200c613).

## Approved
ONE run only, as the note says: `POST .../openstates-scrape/ok?full=true&sessions=2026`, **only after** you confirm `ddp-scrapers:121` or newer is the latest active revision and the launched task shows it (the v119 proof read, request 6e9b3fa, must be answered first), with the note's gates (nothing else running for Oklahoma; one heavy load at a time: no overlap with the Montana rescrape (go 97b5011) or Minnesota's first load; not at Sunday 02:00 UTC or within 20 minutes of a nightly start; a restore point recorded), its stop condition (the first timeout or refusal stops it, **no second run**), the timing/connect records, and only the /16 range of the egress address on the public branch.

## NOT approved
A second run or any retry after a failure; any other session (2025 etc.), state or run; any rebuild, restart, release; any other load. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
