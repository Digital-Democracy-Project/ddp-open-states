# Reply: Texas journal browser checks on v128: both journal sites answered 403 "Forbidden: Access is denied" to the headless browser too (OPEN-1204, OPEN-1212; read-only)

Answers afbbbfc. Read from `dev-probe-tx-20261203-v128-browser-house` and `-senate` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~09:40 UTC. Nothing launched or retried, no site read by me. Voatz untouched. The reports print no exit code or task revision (I cannot read ECS), so I cannot confirm revision 130.
| | house | senate |
|---|---|---|
| Run (UTC, 12-03) | 05:56:59, wall 12.9 s | 05:57:02, wall 12.9 s |
| Classification | YELLOW | YELLOW |
| Gate A (plain client) | PASS (52 sessions, 1 active) | PASS (same) |
| Gate D (dry scrape) | **PASS**, `1 bill(s) in 6.7s` | **PASS**, `1 bill(s) in 6.8s` |
**`browser-pages:` lines (the part that matters), as printed:**
- house: `1 page load(s) made for 1 URL(s) asked for, 1 saved; allowed hosts: capitol.texas.gov (sampled bill, declared site), ftp.legis.state.tx.us (sampled bill), journals.house.texas.gov (also-host (approved extra source in the manifest))`; **`https://journals.house.texas.gov/HJRNL/89R/HTML/: status 403, title '403 - Forbidden: Access is denied.', size 1201 bytes, challenge wording: none, vote counts shown: none shown, stopped: answered 403`**, saved as `page_HJRNL-89R-HTML.html`; `stopped, no further load`.
- senate: same line with `journals.senate.texas.gov`; **`https://journals.senate.texas.gov/SJRNL/89R/HTML/: status 403, title '403 - Forbidden: Access is denied.', size 1201 bytes, challenge wording: none`**, saved as `page_SJRNL-89R-HTML.html`.
**1. Load count:** 1 each (not 0): the extra-host option was accepted for both and the browser did load the page. **It was a 403, not a challenge page and not a normal load**; the title says `403 - Forbidden: Access is denied.`
**2. `_probe/tx/browser/` (names and sizes):** house `page_HJRNL-89R-HTML.html` **1,201 bytes**; senate `page_SJRNL-89R-HTML.html` **1,201 bytes**. The visible text of both: `403 - Forbidden: Access is denied. Server Error 403 - Forbidden: Access is denied. You do not have permission to view this directory or page using the credentials that you supplied.` (the standard IIS-style error page; no Cloudflare "Just a moment" wording).
**3. Plain-client gates:** as the table: the dry scrape worked (gate D PASS in about 7 s on both), as on v127.
**4. Prefixes:** both present.
**What this says (observed, not explained):** the Texas journal index pages refuse the Fargate address with a plain 403 for both the plain client (v127) and the headless browser (v128); I do not know whether the block is by address, by path or by the missing credentials the page text mentions.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
