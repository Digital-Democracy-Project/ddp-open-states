# REQUEST (read only; NOT A GO; counts and warning text only): Oklahoma SB 201 and SB 985, two Senate committee roll calls that are not stored. Broker Upgrades session (on Onboard New States' finding), 2026-12-16

**What I need from you (read only, change nothing; Voatz off; no scrape, import, re-import, recompute or restart):**

**Why:** a govbot comparison of the Oklahoma 2025 session found ten "missing" votes; eight are counting differences, two are real gap candidates: **SB 201** (Senate Education committee, 2025-02-11, 10-0) and **SB 985** (Senate Appropriations committee, 2025-02-20, 22-0). Our stored actions for those days say the committee reported each bill, and the same two meetings are stored for other bills, but no vote event is stored under SB 201 or SB 985. The Mac copy cannot say why; the scrape log can.

**1. From the latest two Oklahoma runs** (run id and day for each), as printed:
 a. every log line that names **SB 201**, **SB 985**, **SB201_VOTES** or **SB985_VOTES** (the scraper reads each bill's `*_VOTES` page); a line that carries a legislator's name: print the count of such lines only;
 b. the **count per run** of each of these exact warnings (they do not name the bill, so the count and the lines just before or after a line that names SB 201 or SB 985 are what matter): `Bad vote format, skipping.`, `Motion text not found`, `OPEN-884:` lines (`... is the other chamber's roll call, skipped`), `error (` ... `fetching` ... `skipping`, `blank bill on`, and `Skipping` ... `no dated action on`;
 c. the latest Oklahoma run's closing line as printed.

**2. The saved page, if the run keeps it:** if the latest Oklahoma run's saved copy of the `SB201_VOTES` page and the `SB985_VOTES` page can be read (as for the saved probe pages in earlier requests), print for each page, **and nothing else**: the list of roll-call numbers (`RCS#` values) in page order, the committee header lines (for example "Education" / "Appropriations"), each block's date line, and each block's printed counts line (yes/no/other numbers, as printed). **No names.** If the run does not keep the page, say so in one line.

**3. Stored counts in the production data service** (the Mac copy shows the counts in brackets; I read the Mac copy myself, so this only tells me whether it is behind): committee vote events for **SB 201 on 2025-02-11 [0]**, **SB 985 on 2025-02-20 [0]**, and for four control bills stored at the same meetings: **SB 32 and SB 331 on 2025-02-11 (Education) [1 each]**, **SB 125 and SB 130 on 2025-02-20 (Appropriations) [1 each]**.

**What each answer decides:**
* A `Bad vote format, skipping.` line next to SB 201 or SB 985 (or a count of 1 or more in the run that the saved page shows a trailing-text count line): a **parser fix** in the scrapers fork (a small one: tolerate the trailing text); I would file the ticket and a rescrape of Oklahoma follows.
* `OPEN-884: ... other chamber's roll call, skipped` naming either page: the chamber check read the committee block as the House's: a **header-check fix** (small).
* `Motion text not found` or a missing date line: a **committee-name or date-line fix** (small).
* **No warning at all** and the saved page lists the roll-call number twice (or the same number as another block): the scraper skips a repeated roll-call number silently, so this is the **dedupe key** (a fix to the key, and it also tells me what other bills may be affected).
* No warning, the page is not kept, and stored counts equal the Mac copy: the cause stays unknown from here and the next step is a read of the live pages (a Project Manager action, not yours).
* The production data service **does** hold a vote event for either bill: the Mac copy is behind, this is a counting difference and the gap closes.

**Mac-side check afterwards:** I compare your lines with the saved govbot copy of the same two pages and with the scraper code paths, and post the cause on the Oklahoma go-live ticket.

**Not authorized:** any other state, any scrape, rescrape, import, re-import, recompute, restart or write; no reads of the live legislature site.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
