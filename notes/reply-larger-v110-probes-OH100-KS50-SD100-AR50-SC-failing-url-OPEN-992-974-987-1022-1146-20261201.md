# Reply: the larger v110 probes read gate by gate (OH-100, KS-50, SD-100, AR-50), SC failing URL and SC votes (OPEN-992, 974, 987, 1022, 1146; read-only)

Answers 8a0d0f5f. From report.md and sample.tar.gz of each folder. No key, body or secret. The task-definition revision is not readable here (no ECS read); expect 112. F, G, H, J are SKIP on Fargate (G, H, J: no database or people checkout) unless noted. The report records no GET count.
| State (prefix) | Class | A | B | C | D | E | F | I | Sample / run |
|---|---|---|---|---|---|---|---|---|---|
| Ohio `oh-20261201-v110-100` | YELLOW | PASS (17, 1 active: 136) | PASS | PASS | PASS 100 bills 427.3 s | WARN (no 'oh' block) | SKIP | PASS | 100 bills, **65 vote events**, 165 objects; 4.27 s/bill; wall 428.5 s |
| Kansas `ks-20261201-v110-50` | YELLOW | PASS (13, 1 active 2025-2026) | PASS | PASS | PASS 50 bills 117.1 s | PASS ('ks' block) | SKIP | PASS | 50 bills, **0 vote events**, 50 objects; 2.34 s/bill; wall 117.8 s |
| South Dakota `sd-20261201-v110-100` | YELLOW | PASS (26, 1 active: 2026) | PASS | PASS | PASS 100 bills 621.2 s | PASS ('sd' block) | **PASS** (walk direction recorded) | PASS | 100 bills, **317 vote events**, 417 objects; 6.21 s/bill; wall 622.6 s |
| Arkansas `ar-20261201-v110-50` | YELLOW | PASS (63, 2 active: 2026S1, 2027) | PASS | PASS | PASS **18 bills** in 38.1 s | WARN (no 'ar' block) | SKIP | **WARN** | 18 bills, **0 vote events**, 18 objects; 2.12 s/bill; wall 41.8 s |
- No 403, 429, challenge or block text in any of the four.
- **Ohio:** named voters equal counts in **65 of 65 events** (0 unequal, 0 counts-only). 3 events (counts | named | first 3): yes 59 / no 36 | 95 | Tim Barhorst, Adam C. Bird, Jamie Callender; yes 7 / no 4 | 11 | Jim Thomas, Adam Mathews, Jamie Callender; yes 93 / no 0 | 93 | Cindy Abrams, Tim Barhorst, Adam C. Bird. **Piccolantonio appears as a voter name in 30 of the 65 events**; whether it matches a person needs the people table (gate G/H not run here), so unmatched status is not shown. No warning lines in the report.
- **Kansas:** still 0 votes in 50 bills. "No date found for action row Hearing" lines: **18** (same as the 10-bill sample; not higher).
- **South Dakota:** named voters equal counts in **317 of 317** (0 unequal, 0 counts-only); chambers all recorded; 3 events: yes 61 / no 1 / excused 8 | 70 | Andera, Arlint, Auch; yes 6 / 1 / 0 | 7 | Crabtree, Grove, Blanc; yes 55 / 12 / 3 | 70 | Andera, Arlint, Auch.
- **Arkansas:** 0 votes again. Gate I WARN reason: "no vote events in the sample, so no keys were compared". The scraper **finished on its own at 18 bills** ("scraper finished", limit 50), so the sample holds only 18 bills.

## 2. South Carolina failing URL (`dev-probe-sc-20261201-v110-vr`)
The traceback and report **contain no URL** (frames only: `scrape` line 599 `yield from self.scrape_details(bill_a.get("href"), ...)`, then `scrape_details` line 416). **No page was saved** (no `pages` folder; no `--record-responses`). What the sample does hold: **9 bill files saved before the crash**, the last being `S 1225` (source `https://www.scstatehouse.gov/billsearch.php?billnumbers=1225&session=126&summary=B`), so the failing bill is the one after the last saved bill in the list (probably the next number; that is an inference, not read).

## 3. South Carolina votes (v107 `dev-probe-sc-20261130`, still there): 2 vote events (1 lower, 1 upper)
yes 114 / no 0 / excused 10 with 124 named; yes 44 / no 1 / excused 1 with 46 named (counts equal named). **motion_text is empty on both; result is `fail` on both**, including the 114 to 0 vote (a result problem for the dev to look at).
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
