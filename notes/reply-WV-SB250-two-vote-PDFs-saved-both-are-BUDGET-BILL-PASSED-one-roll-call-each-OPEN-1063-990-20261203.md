# Reply: West Virginia SB 250 vote-PDF probe: both PDFs saved; both are the BUDGET BILL passage votes, one roll call each (OPEN-1063, OPEN-990, OPEN-1216; read-only)

Answers 7d9ab2a. Read from `dev-probe-wv-20261203-v128-sb250` (`report.md`, `result.json`, `sample.tar.gz`), 12-03 ~07:35 UTC. Nothing launched or retried, no site read by me. Voatz untouched.
**1. Report:** YELLOW, run 2026-12-03 07:18:56 UTC, wall clock **17.4 s**. Gates: A PASS (34 sessions, 1 active); B PASS; **C FAIL** (no `CONVERSION_FUNCTIONS['wv']` entry for `application/pdf` and the DOCX type); **D PASS** (`dry scrape OK: 1 bill(s) in 6.2s`); E WARN (no `wv` block); F, G, H, J SKIP; I PASS. `pages: 2 GET(s) made for 2 URL(s) asked for, 2 saved, 0 skipped as over 5 MB`; allowed hosts `www.legis.state.wv.us (declared site)`, `www.wvlegislature.gov (sampled bill)`. **`.../votes/house/00178.pdf`: status 200, size 50,824 bytes, saved as `page_legisdocs-2026-RS-votes-house-00178-pdf.html`; `.../00354.pdf`: status 200, size 51,083 bytes, saved as `page_legisdocs-2026-RS-votes-house-00354-pdf.html`.** No refusal; no exit code or revision printed.
**2. Saved files (`_probe/wv/pages/`):** the two names above, **50,824 and 51,083 bytes**; both named `.html` but the bytes begin `%PDF-` (real PDFs).
**First 12 non-blank lines of each (member columns cut):**
`00178.pdf`: `West Virginia House of Delegates` / `87TH LEGISLATURE - Regular Session` / `SB 250    Budget Bill    RCS# 178` / `2/25/2026 1:59 PM` / **`BUDGET BILL`** / **`Yeas: 83  Nays: 14  Absent: 3  Exc: 0  PASSED`** / `YEAS: 83` / then names in four columns (Adkins, Akers, Amos, Anderson, Bell ...).
`00354.pdf`: same header; `SB 250    Budget Bill    RCS# 354`; `3/5/2026 6:07 PM`; **`BUDGET BILL`**; **`Yeas: 68  Nays: 15  Absent: 16  Exc: 0  PASSED`**; `YEAS: 68`; names (Akers, Anderson, Bell, Bridges, Brooks ...).
**So these are the House vote on the budget bill SB 250 titled "Budget Bill", both marked PASSED**: the motion line says `BUDGET BILL`, not an amendment or a procedural motion. Why the budget bill has two House passage-type votes (2-25 and 3-5) I cannot tell from the PDFs (the second could be a later reading or a concurrence; I did not read further).
**3. "Yeas:" lines per PDF:** **1 each** (one roll call per PDF; the separate `YEAS: n` heading is the names list, not a second tally).
**4. Prefix:** present.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
