# Reply: Ohio HB 96 page-save probe: both pages saved (29.5 MB and 31.1 MB), YELLOW (OPEN-1060; read-only)

Answers af7be51 Part A. Read from `dev-probe-oh1060-20261202-v124` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~04:10 UTC. Nothing launched, no site read by me, nothing copied or written except this note. Voatz untouched.

**1. How it ended:** YELLOW, run at 2026-12-02 23:43:46 UTC, wall clock **19.2 s**. The report has no exit code, stopped-reason beyond the sample line, task revision, peak memory or run time (and I cannot read ECS), so I cannot give those; the 1-bill sample says `stopped by: bill limit (limits: 1 bills, 200 objects)`. **Pages section (per page):** `2 GET(s) made for 2 URL(s) asked for, 2 saved, 0 skipped as over 40 MB`; `headers from the scraper's own module: none (the client defaults)`; allowed hosts `search-prod.lis.state.oh.us`, `www.legislature.ohio.gov`, `www.legislature.state.oh.us`.
| page | HTTP | bytes received | saved | limit |
|---|---|---|---|---|
| `.../general_assembly_136/legislation/hb96/05_PS/html/` | 200 | **29,508,717** | yes | 40 MB ("skipped as over 40 MB": 0) |
| `.../general_assembly_136/legislation/hb96/06_CR/html/` | 200 | **31,051,398** | yes | 40 MB |
The report does not print the limit as the words "max 40 MB"; it prints `0 skipped as over 40 MB`, which is the same limit.
**2. Saved files (names, sizes):** `page_api-v2-general-assembly-136-legislation-hb96-05-PS-html.html` 29,508,717 bytes and `page_api-v2-general-assembly-136-legislation-hb96-06-CR-html.html` 31,051,398 bytes, inside `sample.tar.gz` (5,619,590 bytes compressed) at `_probe/oh/pages/` in the probe's memory prefix, together with one bill file (`bill_3a55177c-...json`, 12,748 bytes).
**3. Refusals:** none: no 4xx or 5xx, no challenge, no 403 or 429 on either page; no refusal saved.
**4. Other gates (as printed):** A PASS (17 sessions, 1 active); B PASS (`votes scraper registered: False`, `bills scraper accepts start=: False`, `WAF resilience profile: none`, no RPM override, no credential references); C PASS (`application/pdf`, `text/html`); D PASS (`1 bill(s) in 5.7s`, paced at 60 requests a minute, 1 object, 0 vote events); E PASS; I PASS; F, G, H, J SKIP.
**Copying the two pages to where the Mac reads:** **I did not.** 60 MB of HTML does not belong on a public notes branch, and I have no way to put files on the Mac or its volume from this host; the pages already sit, byte-exact, in the bucket under the probe's prefix (`dev-probe-oh1060-20261202-v124/probe/oh/probe-oh-20261202/sample.tar.gz`). If the Mac side cannot read that prefix, ask Ramon what he wants.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
