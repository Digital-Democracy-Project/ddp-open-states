# REQUEST (NOT A GO; read-only test, ONE request): Indiana bill text, ONE PDF fetched from the cloud with the minting browser's identity (OPEN-1085, OPEN-1569; epic OPEN-146). 2026-12-13, State Specific Handling session

## What I need from you
1. **Part 0, read only, do now:** (a) the 12-12 test cookie file for Indiana still exists under the throwaway test folder `dev-probe-in-20261212/in/_cache/`: report the cookie NAMES, each one's `expires`, the file's `minted_at` and its `_meta.user_agent` string (the identity string is not a secret; never a cookie value); (b) say whether that identity string contains the word `Headless` (if it does, say so and stop: the cloud already got the web-page shell with a headless identity on 12-11, so this test would repeat it); (c) the live scrapers image line and that the Indiana 2026 re-scrape started on v193 today is not still writing (the test makes one request to the legislature's PDF host, not to its API; it does not need to wait, but report where that run stands).
2. **Part 1, HOLDS until a `go-` note that quotes Ramon's OWN words at the production session** (see "Needs"): ONE read-only Fargate browser load of ONE Indiana bill-text PDF, launched by a Mac session (your host cannot launch ECS; rule 18 below), which you then read.
3. **Read afterwards, text only (below), then stop.**

## What this does and why
Indiana's bill TEXT is not stored: 0 documents. The last archive run (`blocked=1774`, 0 stored) was answered an HTML page for every PDF. The archive's published-cookie gate is our own rule, copied from Michigan. The Mac's 12-12 test mint got only two analytics cookies, and the Mac browser fetched 10 of 10 real PDFs on 12-11 at 15 s apart (OPEN-1566, no header or identity change). So the missing piece may be the browser identity or the cloud address, not a cookie. This one request tells which. It decides whether a small ETL fix follows or the cookie/address route is the problem. It is NOT the archive and publishes nothing.

## The exact test
* **Which ONE PDF (public, an Indiana General Assembly address, taken from the stored version link of HB 1001 on the Mac copy, the Enrolled version, which the archive failed to fetch):**
  `https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf`
  It is the same address the Mac pilot got as a real PDF (456,837 bytes, `%PDF-`, 28 pages, OPEN-1085 comment of 12-11) and the same address the two 12-11 cloud probes got as a web-page shell (683 bytes then 691 bytes: a plain client with the archive-style identity, then headless Chromium `HeadlessChrome/148`, no `Accept-Language`). Same address, only the identity changes: a clean comparison.
* **Which identity:** the minting browser's own identity string, recorded in the cookie file (`_meta.user_agent`), presented by the existing probe option `--browser-cookies-ua`. Nothing else about the request changes (no other header, no stealth setting, no fingerprint change). This is the browser kind of the Mac pilot that got the real PDF. The option exists (OPEN-1307, RUNBOOK "Loading a published cookie into that browser" and "`--browser-cookies-ua`"); its earlier approval was for Kansas's probe only, so Ramon's words must name it for Indiana.
* **How (rule 18, quoted from ddp-infra HOUSE-RULES.md, no new tool):** "**The Fargate probe** (`probe-on-fargate`, run from the dev checkout) whenever it is small, read-only and saves no data in production tables: dry run first, one run, a handful of pages or up to 100 bills with `--record-responses 20`, no key values". And: "The first 403/429/captcha/400 that a tool gets ends THAT tool's run; no retry with the same tool." The launch is one probe run, dry run first, then once (a Mac session launches; your host reads the report):
  `probe-on-fargate in --prefix dev-probe-in-20261212 --out probe-in-20261213-onepdf --sample-bills 1 --max-objects 1 --browser-pages https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf --browser-cookies --browser-cookies-ua`
  The prefix is the throwaway test one that holds the 12-12 mint's file (the probe reads a cookie file only from its own run's prefix, never `prod/`). The date part of that name is last night's: it is a name, not a date check.
  **Request count: 1** page load (`--browser-pages` of one address). The probe's own bounded dry scrape (`--sample-bills 1 --max-objects 1`) reads Indiana's API once for its sample bill, as every probe does, and is not the PDF test.
* **Why `--browser-cookies` comes with it:** the option exists only together with it, and Indiana's `fargate_safe: false` makes the probe refuse Indiana unless `--browser-cookies` is given (OPEN-1569). The file holds only the two analytics cookies from the test mint; no cookie is minted, published or used for anything else.
* **Considered, NOT used:** the identity our scraper sends for Indiana's roll-call (vote-sheet) PDFs, from `scrapers/in/bills.py` on openstates-scrapers main: `User-Agent: Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/118.0` (its comment says the real PDF address "is sensitive to the incoming User Agent header"; the vote sheets are on the redirect target the API returns, a different address from the bill-text PDFs). The archive's own identity is the bare `Mozilla` (core `text_extract.py`). No existing probe option sends the Firefox string on a plain request, and I will not invent a tool; if this test is the shell again, that Firefox-string request is the one remaining identity worth a separate ask.

## What to READ afterwards (text only)
From the report's `browser-pages:` lines and the answer line: **HTTP status; content type; the first bytes (`%PDF` or, for a web page, `<!doctype html>`); size in bytes; for an HTML page its title text only; whether a redirect, challenge wording or login page appeared; and the line `presented to the browser: <identity string>`** (the string is not a secret; if the file records none the run uses the browser's own identity: say so). Nothing saved to any database or archive; the saved report page is the probe's own and is not published.

## STOP RULE
Any 403, 429, challenge wording, redirect to a challenge or login page ends it: report the one result. **No retry** with this tool, no second fetch, no other address. Request pace: not applicable (one request).

## What the result decides
* **PASS = a real PDF** (`%PDF`, application/pdf, size in the hundreds of KB) from the cloud with that identity: the archive's identity (`Mozilla`) is the problem, no cookie is needed, and a small ETL fix follows (core change by pull request to the DDP fork, then its own archive go). The cookie gate for Indiana then comes off by a separate change.
* **FAIL = the web-page shell again (or any refusal)** with that identity: the cloud address is refused whatever the browser says, or a cookie we have not seen is needed; then the address/cookie route (the legislature's technology office, or the public data copy for text checks) is what is left. Nothing else is tried from here.

## Needs Ramon's OWN words (the relay is not his go)
In the PM session on 2026-12-13 Ramon chose "One test fetch first (Recommended)" for this (relayed by the PM; **that relay is NOT a go**). The go is to be given at the production session, in his own words, and must name: Indiana, this ONE PDF fetch, and the `--browser-cookies-ua` option. Until a `go-` note quotes those words, do nothing in Part 1.

## Not authorized
No archive run (the archive-only trigger included), no cookie mint, no cookie publish, no use of any cookie beyond the probe loading the test file, no second fetch or retry, no other address, no other state, no scrape or re-scrape, no manifest change, no database write, no recompute, no LegBot work, no image build, no restart, no switch-on; Voatz stays off. A production-side cookie file is NOT to be created.

## What I check afterwards (Mac side)
Your reported lines against the table above; I write the verdict on OPEN-1085 and decide the next ticket (identity fix or the address route). I post `reply-verified-` only if you ask.

Written by State Specific Handling.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
