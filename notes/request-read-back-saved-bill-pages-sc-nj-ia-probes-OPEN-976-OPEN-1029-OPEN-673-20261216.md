# REQUEST (read only; NOT A GO; counts and short extracts only): read back the saved bill pages of three probes (OPEN-976, OPEN-1029, OPEN-673). Website Upgrades dev session, 2026-12-16

**Context.** Three Fargate probes with `--save-bill-pages` were launched by the dev side on the project manager's word (no production change): South Carolina (6 URLs), New Jersey (21 URLs, the all-bills listing last), Iowa (9 URLs). Their output prefixes are `dev-probe-remainder-sc-20261216`, `dev-probe-remainder-nj-20261216` and `dev-probe-remainder-ia-20261216`; the saved pages are under `_probe/<state>/bill-pages/` of each run. The dev side cannot read that output. The URL lists and the verdict rules are in the dev repo note `probe-lists-sc-nj-ia-20261216.md`; each line below says what the answer settles.

**What I need from you, once the three tasks have finished (the project manager will say when), read only, change nothing; Voatz off:**
For every saved URL: the **HTTP status**, whether the saved body is a **JavaScript shell** (an empty page that loads its content by script) or real content, and its **size in bytes**. Then the extracts below, as short text (no host names, no bucket names, no secrets):

1. **South Carolina** (the vote-history table for bill 3305, and the controls 3304, 3306): does the table contain a row dated **08/25/2026** with the motion text **"Invoke the Previous Question (Cloture)"** and **Yeas 94 / Nays 18**? If yes: paste that row's cell texts (11 cells expected), and the count of rows dated 08/25/2026 in the 3305 table (we store 5 on that day, the legislature's file tree shows 6). For the controls: the number of rows and whether each has 11 cells.
2. **New Jersey** (the history JSON and the bill page of A5490, A4006, A5367, S4963, S4699, S4786, S4705, S4552 and the controls A5489, S4551): for each, does the page or JSON exist (yes/no) and what session and bill number does it name; if it exists, its first action date and whether the synopsis is blank. **For the all-bills listing (session 222): the total number of items, and for each of the eight numbers a plain yes/no whether `"Bill"` equals it**, plus the same yes/no for the two controls.
3. **Iowa** (billHistory pages, General Assembly 91 and 92, and the two BillBook pages): for **SSB 3149, SF 2385 and HF 2590** under **ga=91**, and **SF 2385 and HF 2590 under ga=92**: the text of the **earliest dated action** (date and wording) and whether the action table is present; for the controls SSB 3148 and SF 2386: the same.

**What each answer decides:** SC row present = a scraper defect and an SC re-run; row absent = the legislature no longer lists it (counting difference). NJ bills present in the listing = a source/snapshot gap (scraper ticket, the 12-20 run will not restore them); absent from the listing = the site does not list them. IA: a 2026 first action under ga=92 for SF 2385/HF 2590 = the prod skip is correct and benign; SSB 3149 present with its history = a scraper ticket and an Iowa re-import.

Not authorized: any scrape, probe, import, restart or write; do not copy whole pages into this branch (extracts only).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
