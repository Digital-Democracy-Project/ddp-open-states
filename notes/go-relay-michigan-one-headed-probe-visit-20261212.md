# GO RELAY for the production agent (the PM session relays Ramon's own go): ONE headed-browser probe visit to Michigan, 2026-12-12

**Ramon's own words (12-12 ~19:30 UTC host clock, /go pop-up "Michigan: ONE headed-browser test visit from the cloud (the probe)", in the PM session): "Yes, one headed visit (Recommended)".** The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it):** ONE probe run, launched on your side (the session agents are blocked from the cloud step; the results sit where only you read), with the new opt-in headed browser: image v192 (`ddp-scrapers:189`; the entrypoint's xvfb branch was smoke-tested by the PM on the test VM: with `--browser-headed` it runs under xvfb-run, without it as before). The builder's own line (ticket OPEN-1634, PR #735): `probe-on-fargate mi --prefix dev-probe-mi-<date>-headed --sample-bills 1 --max-objects 20 --browser-pages https://www.legislature.mi.gov/ --browser-headed --dry-run`. It also does the probe's usual small bounded trial scrape of Michigan with the plain client first (1 bill, up to 20 objects, saves nothing): covered. Report: did the page load, the cookie NAMES and expiry only (never values; expected names `x-bni-fpc`, `x-bni-rncf` plus the two ordinary ones), what the page showed (title and a short note), the User-Agent family, and the run outcome. His idea: the Mac may be on Barracuda's list but the cloud address may not be. Budget he set for Michigan work: up to $20 in tokens (about $5 used); this run uses no paid model.

**NOT approved:** a second visit or retry, any scrape that stores data, a cookie mint or publish (`mi_cookie_publish`), any other state (Indiana's cloud test is separate), a restart, a setting change; Voatz stays OFF.

**Gates and stops:** your gates stay. STOP at the first refusal, challenge, 403/429 or error: no retry with the same tool. Read-only: nothing stored, nothing published.

**Rollback:** none needed (nothing changes).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
