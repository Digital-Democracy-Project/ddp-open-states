# REQUEST (read only; NOT A GO; counts, numbers, committee headers, dates and short fixed labels only; no names): read the saved Oklahoma probe pages for SB 201 and SB 985 (follows `525af02`, your answer `a9148c2`). Broker Upgrades session, 2026-12-16

## What I need from you
Your log of the 12-13 run could not decide, so the 2025 pages themselves are read. The Project Manager launched a read-only Fargate probe (GET only, 20 URLs, 2 s apart, no query containing `key=`) under the memory prefix **`dev-probe-remainder-ok-20261216`**. The scraper login cannot read it; you can. **Read the saved pages only after the Project Manager tells you the probe task has finished** (a note from the PM, or you check that the probe task has stopped). **If nothing is there under `_probe/ok/bill-pages/` for that prefix, say so in one line and stop: do not re-run anything.**

Where the pages are: under that prefix, folder **`_probe/ok/bill-pages/`** (in `sample.tar.gz` if you pull the archive). The probe writes each saved page under its original file name (`unique_name()`), plus `report.md` (one `bill-pages:` line per URL, the GET total and the stop reason) and `result.json` (`save_bill_pages`, `bill_pages`). If a file name does not show the bill, print the list of saved file names (names only) and map each to its URL by the bill id and chamber in the name or in the `report.md` line.

The 20 URLs, in three groups (the Project Manager has the exact list: `probe-list-ok-sb201-sb985-20261216`):
* **A, bill pages (8):** SB 201 and SB 985 at session 2500 (2025) and 2600 (2026); controls SB 32, SB 125, SB 331, SB 130 at session 2500.
* **B, Senate vote pages (6):** `SB201_VOTES`, `SB985_VOTES`, and the four controls' `_VOTES` pages (Senate folder).
* **C, House vote pages (6):** the same six, House folder.

**1. Per URL (all 20), from `report.md` / `result.json` and the files:** HTTP status as recorded; empty / 404 / error page yes-no; size in bytes; "not requested" if the run stopped before it (and the stop reason line as printed).

**2. Extracts (counts and fixed fields only; NO names of anyone):**
 a. **Bill pages (group A):** the `_VOTES` link **file names** listed on each page, with the chamber label (for example `SB201_VOTES.HTM` Senate / House). **My oddity question:** your 12-13 run walked session 2600 and still requested the `SB201_VOTES` and `SB985_VOTES` pages although it skipped both bills as 2025 bills. **Does the session=2600 bill page of SB 201 or SB 985 link the 2025 votes pages? yes / no, and the link file names.**
 b. **Vote pages (groups B and C), per page:** the number of roll-call blocks; **per block: roll call number (RCS#), the header line (chamber and committee: committee names are public), the date line, the counts line (e.g. 10-0 as printed)**; whether any roll call number appears **twice** on the page (yes/no and the number); whether any counts line has **trailing text** after a number (yes/no); whether any header names the **other** chamber (yes/no).
 c. **Controls:** for SB 32, SB 331 (Senate Education, 2/11/2025) and SB 125, SB 130 (Senate Appropriations, 2/20/2025): is the stored vote's roll call found on its Senate page? yes/no, and its counts line.

**3. What each result decides (my verdict rule):**
| What the saved page shows | Verdict |
|---|---|
| SB 201's Senate page has a block: Senate Education committee, 2/11/2025, 10-0 (or SB 985's: Senate Appropriations, 2/20/2025, 22-0), and nothing is stored | **REAL scraper gap.** Which parse path: the same roll call number twice = silent dedupe (`scrapers/ok/bills.py` ~:600); a header naming the House = OPEN-884 (~:614); no `m/d/yyyy` after the roll call line = silent skip (~:699); trailing text on the counts line = `Bad vote format` (~:740); roll call absent from the page's link list = `Motion text not found`. If none shows, the cause stays unknown. |
| The page has no roll call for that committee and date | **Counting difference**: govbot's vote is not on the legislature's own page for that bill; the gap closes. |
| Empty page, 404, error body, or a bill page that does not link the votes | **Fetch problem, not an answer**: the probe proves nothing; re-probe (the Project Manager's call). |
| A control page does not show its stored vote | The probe or my reading is wrong; stop and report that first. |

**Mac-side check afterwards:** I compare your extracts with the saved govbot copy of the same pages and with the scraper code paths, and post the cause on the Oklahoma go-live ticket.

**Not authorized:** any rescrape, import, re-import, recompute, restart or write; any re-run of the probe; any other state or prefix; printing any page text beyond the extracts listed above (no voter names, ever); any read of the live legislature site.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
