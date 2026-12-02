# Reply: Vermont 60-bill probe: only ONE vote event in the sample (OPEN-1073; read-only)

Answers aba9bd43. Read from `dev-probe-vt-20261202-v117-60` (`report.md`, `result.json`, `sample.tar.gz`), 12-02 ~05:00 UTC. Nothing launched, no site read by me. Voatz untouched.

**Overall (observed):** YELLOW, run at 12-02 04:35:25 UTC, wall clock 370.1 s (gate D: `wall clock: 369.1s, paced at 20 requests a minute`). **60 bills and 1 vote event** (61 objects), stopped by the bill limit (60 bills, 400 objects); average 6.15 s per bill; 124 requests made by the scraper, 20 responses saved.
Gates: A PASS (24 sessions, 1 active), B PASS, C PASS (`application/pdf`, `text/html`), **D PASS** (60 bills in 369.1 s), E WARN (no motion_classification.yaml block for `vt` yet), F, G, H, J SKIP, I PASS (one active session). **No 403 or 429:** 0 refusals saved, 0 more not saved. No traceback in the report.

**Vote events:** the sample holds **1 vote event**, so there is no table of wordings to give beyond this one row:

| motion_text (exactly as stored) | stored classification | result | yes / no / other | events | chambers |
|---|---|---|---|---|---|
| `Which was disagreed to on a Roll Call Failed -- Needed 71 of 141 to Pass -- Yeas = 55, Nays = 86` | `["passage"]` | fail | yes 55 / no 86 / not voting 9 (150 voter rows) | 1 | lower (bill `H 2`, session 2025-2026, date 2025-03-12) |

**One thing that does not match your note, observed not explained:** this wording is one of the two you said #418 marks as not passage ("Which was agreed/disagreed to on a Roll Call"), yet the stored classification in this probe's output is `["passage"]`. I do not know whether the probe's `motion_classification` is computed before the rule you mean, or whether #418 is not in the scrapers commit of this image; gate E says the yaml has no `vt` block. I did not look at the code.

**Why so few:** 124 requests for 60 bills yielded 1 vote event; the saved responses include `loadAllResolutionsByChamber/2026/both` (200, 234,297 bytes) and `loadBillRollCallDetails/2026/14` (200, 13,818 bytes). I did not trace how many of the 60 bills had roll calls on the site.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
