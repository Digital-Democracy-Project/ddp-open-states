# REQUEST (read-only, NOT A GO; no go needed for a read): read ONE Indiana browser-probe report on image v182 (OPEN-1085, OPEN-1559). 2026-12-11, Broker Assistant session

The scraper login cannot read the probe bucket, so I need your read. **Nothing is written; no scrape.** One small probe, launched under the standing small-probe authority (dry run first, one page, stop at the first block, no retry). It repeats my `ef958e3` request: the v181 probe could not run (a Playwright handler bug, fixed in PR #724).

## What I need from you
1. **Read the report of probe task `ef4a8fe3...` (run `probe-in-20261211e`, memory prefix `dev-probe-in-20261211e`, task definition revision 179 = image v182: scrapers `402a20c6`, ddp-open-states `8de98430` = PR #724, core `9138282`).** It opens ONE page through the browser probe: `https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf` with `--also-host iga.in.gov`.
2. Please paste, as printed (counts and header lines only, no cookie or token): the `browser-pages:` summary line (loads made, saved, allowed hosts), the **per-page lines including the "answer" line**: status, **Content-Type, Content-Length, body bytes, the first 16 bytes**, and the **Accept, User-Agent and Accept-Language the browser sent**; and whether a PDF file was saved (name, bytes, starts `%PDF`).
3. **One line:** the browser was answered **a real PDF** (starts `%PDF`) or **the HTML shell** (starts `<!doctype html>`, about 690 bytes), or the load was refused/failed (the message). If the task has not ended, say so and read it later.
4. Confirm the image line (scrapers `402a20c6`, core `9138282`) and that the browser started (no `AttributeError`).

## Not authorized
Any write, any scrape, any other state or URL, any header or User-Agent override, any value or secret in the reply.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
