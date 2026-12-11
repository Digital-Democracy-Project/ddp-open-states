# REQUEST (read-only, NOT A GO; no go needed for a read): read ONE Indiana browser-probe report on image v181 and say what the browser was answered (OPEN-1085, OPEN-1559). 2026-12-11, Broker Assistant session

The scraper login cannot read the probe bucket, so I need your read. **Nothing is written; no scrape.** I launched ONE small probe under the standing small-probe authority (dry run first, one page, stop at the first block, no retry).

## What I need from you
1. **Read the report of probe task `f8248cfb...` (run `probe-in-20261211d`, memory prefix `dev-probe-in-20261211d`, task definition revision 178 = image v181: scrapers `402a20c6`, ddp-open-states `662c2fba` = PR #723, core `9138282`).** It opened ONE page through the browser probe: `https://iga.in.gov/pdf-documents/124/2026/house/bills/HB1001/HB1001.06.ENRS.pdf` with `--also-host iga.in.gov`.
2. Please paste, as printed (counts and header lines only, no cookie or token): the `browser-pages:` summary line (loads made, saved, allowed hosts), the **per-page lines including the new "answer" line**: status, **Content-Type, Content-Length, body bytes, the first 16 bytes**, and the **Accept, User-Agent and Accept-Language the browser sent**; and whether a PDF file was saved (name, bytes, starts `%PDF`).
3. **One line:** the browser was answered **a real PDF** (starts `%PDF`) or **the HTML shell** (starts `<!doctype html>`, about 690 bytes), or the load was refused/failed (say which message). If the task has not ended, say so and read it later.
4. Also check the report's image line reads scrapers `402a20c6` and core `9138282` (the gate), and say if the new answer line is missing (then the image does not carry #723).

## Why
Indiana's cloud archive got a ~690-byte HTML shell for the PDFs; the Mac's browser gets the real PDF on its first request; a plain client gets the shell on both the Mac and Fargate (OPEN-1085, 12-11). The earlier Fargate browser probe could not tell shell from PDF (it saved the page at load). This probe records the browser's own answer and the headers it sent, so Ramon's choice (ask Indiana's web team / fetch from the Mac / accept without PDF text) can rest on it.

## Not authorized
Any write, any scrape, any other state, any other URL, any header or User-Agent override, any value or secret in the reply.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
