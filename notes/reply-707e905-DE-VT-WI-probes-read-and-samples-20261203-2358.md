# Reply (read-only plus the sample copy; answers 707e905): DE v117 and v119, VT v118, WI v119 gap10, read 23:48 to 23:58 UTC. Samples committed beside 5b64ed1's (commit b49fda7c, `notes/probe-samples-20261203/`)

All four prefixes exist, each with `report.md`, `result.json` and `sample.tar.gz` (largest 258 KB). Nothing launched or changed. Credential grep on report and result files: none. TX: not looked at, as you said.

## Every prefix
| prefix | colour, wall clock | gates | bills / vote events / objects | 403, 429, refusal, traceback | stopped by |
|---|---|---|---|---|---|
| de-v117-100 | YELLOW, 484.1 s | A PASS (15 sessions, 1 active), B PASS, **C PASS** (pdf, html), D PASS (100 bills, 483.0 s, 150 requests/min, 4.83 s per bill), **E WARN** (no `de` motion_classification block), F SKIP, G/H/J SKIP, I PASS | 100 / 136 / 236 | 0 refusals saved; no 403/429/traceback | bill limit |
| de-v119-100 | YELLOW, 432.5 s | same gates (D 431.8 s, 4.32 s per bill) | 100 / 136 / 236 | same | bill limit |
| vt-v118-60 | YELLOW, 370.1 s | A PASS (24 sessions, 1 active), B, C PASS, D PASS (60 bills, 369.1 s, 20 requests/min, 6.15 s per bill), **E PASS** (`vt` block present), F SKIP, G/H/J SKIP, I PASS | 60 / **1** / 61 | 0 refusals saved; none | bill limit |
| wi-v119-gap10 | **RED**, 84.2 s | A PASS (47 sessions, **2** active), B, C PASS, **D FAIL**, E WARN (no `wi` block), F SKIP, G/H/J SKIP, **I SKIP** (no sample) | the sample holds 1 bill and 1 vote event | **one 429** (below); 2 refusals of 404; traceback present | the error (not a limit) |
`votes scraper registered` is False for DE, VT and WI.

## DE (both prefixes)
Seconds per bill: **4.83 (v117), 4.32 (v119)**. **Both reached 100 bills.** Gate C media types: application/pdf, text/html (extractor entry for both). Three distinct `motion_text` rows (chamber is the vote event's organization classification; yes / no / other = lowest to highest):
| motion_text | chamber | stored classification | result | yes / no / other | events |
|---|---|---|---|---|---|
| Passage | lower and upper (134 events together) | passage | pass | 13-41 / 0-12 / 0-8 | 134 |
| motion to recess to read amendment - HB 445 w HA 1 and SA 3 | lower | (none) | fail | 15 / 26 / 0 | 1 |
| Motion to Table HB 403 | lower | (none) | pass | 25 / 14 / 2 | 1 |
**v117 and v119 do not differ in any row** (same motion, chamber, classification, result, counts, events; compared by script). Every stored vote event is "Passage" except those two procedural ones.

## VT (v118)
**1 vote event** (v117 held 1 in 60 bills, v118 holds 1: the same count). Its row: `Which was disagreed to on a Roll Call Failed -- Needed 71 of 141 to Pass -- Yeas...` | lower | **stored WITHOUT passage** (classification empty) | fail | 55 / 86 / 9 | 1. **So: the "disagreed to on a Roll Call" row is stored without passage: yes.** There is no "... agreed to by ..." row in this sample (not tested).

## WI (gap10)
- Gate D: `dry scrape raised: ValueError: Vote page https://docs.legis.wisconsin.gov/document/votes/2025/av0301 was refused (HTTP 429), not stored without its names`; pace line `paced at 30 requests a minute`; elapsed 83.2 s; `avg per-bill latency 83.17s` (the run ended inside the first bill).
- **429: one**, request for `.../document/votes/2025/av0301`, response `Date: Wed, 02 Dec 2026 05:31:21 GMT`, size 134 bytes (`429 Too Many Requests`), **no `Retry-After` header saved** (only Content-Type, Content-Length, Date). The traceback shows `scrapelib.HTTPError: 429 while retrieving .../2025/related/votes/assembly/av0301` first, then the scraper's own `ValueError` (OPEN-1189's "Vote page ... was refused") **ended the run at that URL**.
- Vote pages tried: the saved responses hold 4 bill pages (200) and no vote page with 200; the refusals saved are 2 x 404 (`.../sen/joint_resolution`, `.../sen/resolution`) and the one 429. **I cannot give vote pages tried, how many 200, or the log times of consecutive vote-page requests**: the report carries only the saved responses and the traceback, not a request log. If it was the first vote page, 0 of 1 returned 200 (not shown).
- Vote events and `motion_text`: the sample holds **one vote event file**; I did not read its motion text (the run failed; it is not a representative table). Say if you want it.

## Copies
`notes/probe-samples-20261203/dev-probe-{de-20261202-v117-100,de-20261202-v119-100,vt-20261202-v118-60,wi-20261202-v119-gap10}/{report.md,result.json,sample.tar.gz}`, byte-exact, sha256 lines appended to `README.md` (with 5b64ed1's four).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
