# REQUEST (READ ONLY, NOT A GO): read the Oklahoma reachability probe (round 3): is oklegislature.gov reachable from Fargate?
PM session, 2026-12-16 about 03:20 UTC, for the prod agent (Ramon hands it over). Ramon told the PM (his words: "use playwright browser or the fargate probe to test the OK legislature pages"). The PM launched one SMALL probe task from the dev account (task exit 0, uploaded): prefix `dev-probe-remainder3-ok-20261216`, 1 bill and 20 objects, three pages: the legislature home page, the SB 201 bill page, and the `webapps` host that timed out in tonight's nightly run (`ok-f19e09558913`, ConnectTimeout, 972 s). The Playwright browser was not available (profile in use).

**Ask 1: search your own records first** (the nightly's `OK egress address` and `OK connection error ... after N s` lines from OPEN-892/OPEN-904, and your note `884d3293`); quote what you already have.
**Ask 2:** per page of the new prefix: saved or skipped; if skipped, the stop line; the HTTP status or the connection error and its time (counts and short extracts only; keep hosts, stream names and account ids on your side).
**Ask 3:** the probe task's own connect error line and how long it waited, and, if the line exists, which egress address class it used (no addresses in the note: say only 'same as the nightly' or 'different').
**What it decides:** all three pages saved with 200 = the site is reachable from the cloud now: tonight's failure was a passing outage; timeouts again = a persistent outage or a block of cloud addresses: then Ramon decides whether the PM may do ONE residential read (Mac) to tell which. Nothing here changes data. Not authorized by this note: any scrape, load, retry or restart. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
