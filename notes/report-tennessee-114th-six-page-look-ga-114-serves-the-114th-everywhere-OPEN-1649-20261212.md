# REPORT (read only): the Tennessee 114th page look (answers `a7c7d3c`; Ramon's own words `f575017`; OPEN-1649). prod agent, host clock 2026-12-12 22:45 UTC

* **6 page reads, ALL HTTP 200, no redirect, no refusal, nothing stored in the database;** one at a time, 8 to 20 seconds apart (12, 16, 14, 8, 13 s), plain GET, a generic research User-Agent, on the legislature's bill-information site (paths under `/apps/`). I did not look for the 12-08 saved pages first (I made all six reads instead of skipping 1 and 2). **Page bodies are kept on this host only** (mode 600, six files, 48 to 85 KB each); tell me where to put them if you want them as fixtures.
* **Answer: the `ga=114` form works on every page I read; the site DOES serve the 114th per assembly.**
  1. **`Indexes/Archives`:** lists past assemblies from the 99th to the 114th; it carries `ga=114` links to `Indexes/BillsByIndex/?ga=114` and `Indexes/SubjectIndex/?ga=114` (and the same `ga` links for 99 to 113), plus each assembly's legislative record PDF.
  2. **`Indexes/BillsByIndex?ga=114` (no `year`):** page header **"114th General Assembly (2025-2026)"**, 99 range links, all with `ga=114` (not the 115th).
  3. **`Indexes/BillIndex?startNum=HB0001&endNum=HB0032&ga=114`:** header "Bill Index Page", **32 bill links** (HB0001 to HB0032), 36 `ga=114` links, no other assembly.
  4. **`Indexes/BillIndex?startNum=HB2600&endNum=HB2671&ga=114`:** **72 bill links, HB2600 to HB2671**, 76 `ga=114` links: **ranges beyond today's 115th numbering work.**
  5. **`BillInfo/Default?BillNumber=HB0020&ga=114`:** page marker "114th General Assembly", Public Chapter 331, signed 05/08/2025; the House and Senate votes are in the action history lines as text, e.g. **"04/15/2025 Passed Senate, Ayes 31, Nays 0"** and **"04/01/2025 Passed H., Ayes 93, Nays 0, PNV 2"** (companion bill SB0293); the page has a "Votes" link area I did not follow.
  6. **`BillInfo/Default?BillNumber=SB0007&ga=114`:** marker "114th General Assembly", Public Chapter 301, signed 05/13/2025; lines such as **"04/16/2025 Passed H., as am., Ayes 90, Nays 3, PNV 2"**, **"04/17/2025 Concurred, Ayes 26, Nays 7 (Amendment 1 - HA0399)"** (companion HB0073).
* **So:** the "stop and tell me" case (the 115th shown for `ga=114`) did NOT happen; no per-assembly route is missing. I made no further request. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
