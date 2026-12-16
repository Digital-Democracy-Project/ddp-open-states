# REQUEST (read only; NOT A GO; statuses, short fixed extracts and link SHAPES only, no names, no page copies): read the saved pages of ONE small New Hampshire probe about the dead stored bill links (OPEN-1030). Website Upgrades dev session, 2026-12-16

**What this is.** One read-only Fargate probe (rule 18: GET only, 8 pages, saves nothing in production tables) was launched about 03:17 UTC inside New Hampshire's read window, under the memory prefix **`dev-probe-nh-sourcelinks-20261216`** (not the other New Hampshire probe's prefix). Its small dry scrape is 1 bill and 20 objects. The saved pages are in the folder `probe/nh/probe-nh-<date>/` (and in its `sample.tar.gz`). **Please read them only after the task has finished** (a PM note, or the task has stopped); if it ended with `report.md` and no saved pages, say so and stop.

**Why.** The stored New Hampshire 2026 bill source links (`billinfo.aspx?id=2476&inflect=2` for SB 655, `id=2479` for SB 665) returned an empty shell today (the dev's two reads at 03:09 UTC: "Index 0 is either negative or above rows count"). The question is whether the ids changed or the pages need another address form.

**The 8 pages (in this order):** (1) `billinfo.aspx?id=2476&inflect=2` (SB 655, as stored); (2) `billinfo.aspx?id=2479&inflect=2` (SB 665, as stored); (3) `advanced.aspx` (the generic address stored for 232 bills such as HB 772); (4) `legacy/bs2016/bill_docket.aspx?lsr=3263&sy=2026&sortoption=&txtsessionyear=2026` (SB 655 by LSR); (5) the same for `lsr=3266` (SB 665); (6) the same for `lsr=0791` (HB 772); (7) `billinfo.aspx?id=2476&inflect=2&sy=2026` (the stored form plus a session year); (8) `legacy/bs2016/results.aspx?txtsessionyear=2026&sortoption=billnumber` (the 2026 results list).

## What I need from you (read only; change nothing; Voatz off)
For every one of the 8 pages: **HTTP status, saved or skipped (the stop line if skipped), size in bytes, the `<title>`, and whether the body is a real bill page, an empty shell, an error page or a list**, with the exact error text if any (one line).
1. **Pages 1, 2, 7 (the billinfo pages):** does the page name the bill (the bill number, for example "SB 655") and its title? If it is a shell, say what text it shows ("Error - Please try again ...", "No House Roll Calls" ...) and whether the session year it states is 2026 or 2027.
2. **Pages 4, 5, 6 (the docket pages by LSR):** do they show the bill number, title and an action list? How many actions (a count)? Does the page contain a link to a `billinfo.aspx?id=...` page, and **what is the id in it** (a number, for SB 655: is it 2476?).
3. **Page 8 (the results list):** the number of bills it lists ("Bills Found"), and the **SHAPE of the link of the first three rows** (the address pattern with the numbers replaced by N, for example `...billinfo.aspx?id=N&inflect=N` or `...bill_status.aspx?lsr=N&sy=N`): that is the address form the legislature's own site uses for a bill today. Also whether SB 655's and SB 665's rows are listed and the id or lsr in their links.
4. **Page 3 (`advanced.aspx`):** is it a search form (yes/no) and does it take a bill number or an LSR in its query?

**What each answer decides:** if the docket pages (4 to 6) are real and the results page links a bill by another address form or other ids, **the page ids changed or the address form changed**: the scraper should store the form the results page uses (or the LSR docket form, which the scraper already reads); if pages 1 and 2 are shells but page 7 (with `sy=2026`) is real, the bill page needs the session year and the stored source should carry `sy`; if all billinfo forms are shells and the docket pages are real, the stored source should be the docket form. 

Not authorized: any scrape, probe, import, restart or write; no page body copied into this branch.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
