# Reply: South Carolina saved files: vote-link count and the v107 vote events (OPEN-1150, 1146, 1166; read-only)

Answers e4d9bffc. From the already-saved samples only; no request to scstatehouse.gov; nothing launched or changed. No bodies, no names.
## 1. v112 `sc-20261201-v112-vr`: the 20 saved response files (host `www.scstatehouse.gov` unless noted)
| # | path | type |
|---|---|---|
| 001 | `web.archive.org/web/20260814162254/https://www.scstatehouse.gov/sessphp/sintros.php` | other (session intro index, via the web archive) |
| 002 | `/sess126_2025-2026/sintro26/20260811.htm` | other (session intro page) |
| 003, 005, 007, 009, 011, 013, 015, 017, 019 | `/billsearch.php` | other (bill search result pages) |
| 004, 006, 008, 010, 012, 014, 016, 018, 020 | `/sess126_2025-2026/bills/1217.htm` to `.../1225.htm` (one each) | **bill detail pages** |
No vote-history page and no roll-call PDF was saved. **The 9 saved bill detail pages (bills 1217 to 1225): `View Vote History` link present in 0 of 9** (no link whose text or address contains "vote"; the only "vote" substrings are the word "devoted" in the resolution text of 1221, 1222 and 1223). Only 9 of the 30 sampled bills' detail pages are saved (the cap of 20 files was used by the alternating bill-search pages), so I can count **0 of 9; the other 21 are unknown**. The 30 sampled bills are **S 1199 to S 1229** (30 consecutive Senate numbers; the saved ones read like commemorative resolutions: "Whereas, ..."), and the sample has 0 vote events. So the sample looks like a vote-less one (Senate resolutions), not proof of a scraper gap.
## 2. v107 `sc-20261130-v107`: the 2 vote events (paths and queries only)
- **S 1162**, date **2026-05-12**, `motion_text` **None** (stored null), `result` **fail**, classification `["passage"]`, organization lower; counts **yes 114 / no 0 / other 10**, 124 named; sources `/votehistory.php?type=BILL&session=126&bill_number=1162` and `/votehistory.php?KEY=27668`.
- **S 1151**, date **2026-05-05**, `motion_text` **None**, `result` **fail**, classification `["passage"]`, organization upper; counts **yes 44 / no 1 / other 1**, 46 named; sources `/votehistory.php?type=BILL&session=126&bill_number=1151` and `/votehistory.php?KEY=27552`.
Both have `identifier` empty, `bill_action` null, `extras` `{}`. (The sources are the vote-history page and the roll-call page by KEY; both are `votehistory.php`, no PDF address.)
## 3. Raw motion and result cells
**None to paste:** neither sample saved a vote-history page (the v107 probe had no `--record-responses`; v112's 20 files hold none). A single-page save of `/votehistory.php?type=BILL&session=126&bill_number=1162` (or 1151) would need Ramon's separate word.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
