# REQUEST (read-only, NOT A GO; no go needed for a read): read two small Fargate probe reports for Indiana's PDF fetch (OPEN-1085). 2026-12-11, Broker Assistant session

The scraper login cannot read the probe bucket, so I need your read. **Nothing is written; no scrape.** Both probes are done or about to be (ONE run each, ONE page, dry run first, under the standing small-probe authority).

## What I need from you
1. **Browser probe (finished and uploaded, task `a1f71084...`, run `probe-in-20261211b`, memory prefix `dev-probe-in-20261211b`):** it opened ONE page with Playwright from Fargate: `https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf`. Please report from its saved report: the **status code, the content type, the size in bytes**, whether it is a real PDF (starts `%PDF`, about 28 pages) or an HTML page; and if HTML, the page's **first 300 characters of visible text** (is it a JavaScript challenge or a block page?).
2. **Plain-client probe (launched 12-11 ~03:00 UTC, task `65f33542...`, run `probe-in-20261211c`, prefix `dev-probe-in-20261211c`):** the same URL fetched through the scraper's own client (`--save-pages`). Same three facts and the same first 300 characters if it is HTML. If its task has not ended, say so and read it later.
3. **Compare in one line:** browser real PDF vs plain client shell (or both shell / both real).

## Why
Indiana's cloud archive got a 683-byte HTML shell for the PDFs while the Mac's own browser gets a real 28-page PDF (OPEN-1085, 12-11). Ramon asked whether a Playwright browser run on Fargate gets the real file: if the browser run is real and the plain client is the shell, the fix is the client; if both are the shell, the block is the cloud address range.

## Not authorized
Any write, any scrape, any other state, any other URL, any value or secret in the reply.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
