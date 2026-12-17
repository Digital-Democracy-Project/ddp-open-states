# NOT A GO (read-only request from State Specific Handling; asks nothing to be launched, saved or loaded): read the saved pages of the four New Hampshire 232 probe runs, parts 00 to 03 (OPEN-1734, OPEN-1030)

## What I need from you
The Project Manager launches the runs (you cannot launch probes); you only read what they save. **First search your own earlier output:** your `ce9c7748` read trial 5 (5 of 5 pages real dockets with text links, no block); these are the four runs that follow it, under Ramon's read-only approval (`9f3180c4`: at most 60 pages per run, spaced, at night, stop at the first block).
* **The four runs** (task family `ddp-scrapers`, image v216; the Project Manager's background job starts part 00 at about 02:51 UTC, waits for it to finish, waits 10 minutes, then starts the next; window 02:00 to 11:00 UTC):
```
part | prefix                              | out                          | pages
00   | dev-probe-nh232-part00-20261217     | probe-nh232-part00-20261217  | 60
01   | dev-probe-nh232-part01-20261217     | probe-nh232-part01-20261217  | 60
02   | dev-probe-nh232-part02-20261217     | probe-nh232-part02-20261217  | 60
03   | dev-probe-nh232-part03-20261217     | probe-nh232-part03-20261217  | 52
```
The page addresses are the New Hampshire docket form `https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr=<lsr>&sy=2026&sortoption=&txtsessionyear=2026` for the 232 New Hampshire 2026 bills that have no text (the lists are in the State Specific Handling notes folder: `probe-list-nh-232-20261216.part00` to `.part03`).
* **Read each run when it ends** (the Project Manager tells you the end; `report.md`, `result.json`, `sample.tar.gz`, the pages under `_probe/nh/bill-pages/`) and report, per run (counts, labels and shapes only; no page bodies):
1. **Run level:** finished or stopped; pages asked, **saved**, skipped (over 5 MB), and **every non-200, 403, 429, challenge or dropped connection (say so FIRST and STOP: no retry, and tell the Project Manager in your reply so the remaining parts are not launched)**.
2. **Per page:** the status, the size, and whether it is a **real docket** (a title like "Docket of HB561 (2026)" and an action table) or an **empty shell** ("Current Legislation Search", "Error - Please try again first", no bill named); two empty shells in a row ends the series.
3. **Text links per page:** how many; the link texts (e.g. "Bill Text (opens in new window)", "Introduced", "Ought to Pass", a code-style label for an amended version); the address shape (`billText.aspx` pages, as in trial 5, or anything else: say which); and the pages with **no text link at all** (list their `lsr` numbers).
4. **A one-line total per run:** pages real / shell / with links / without links.
5. **Keep the saved pages** until I say I have parsed them (I read them offline; if you cannot hand me the files, a per-page table `lsr | status | bytes | docket or shell | links: count | link texts | version names` is enough).

## Why
232 New Hampshire 2026 bills have no stored text and no version links; the scraper has no per-bill mode and a whole-session re-scrape would delete their actions. If the docket pages carry text links, a small insert-only tool could add the version links (it needs Ramon's go on its design and a later, separate go to run). This read measures how many of the 232 actually have text links to store.

## Not asked
No launch, retry or extra run; no archive, fetch of the `billText.aspx` pages themselves, scrape or load; no other state; no write. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
