# REQUEST (READ ONLY, NOT A GO): Michigan's votes-only re-read of 1,016 bills: five questions for the prod agent before any run (OPEN-1082)

## What I need from you (all read-only: no trigger, no scrape, no fetch of the site, no write, no cookie mint)
1. **Argument size.** The scrape trigger would be called with `sessions=2025-2026 bill_no=<1,016 bills>`; the comma-joined list is **6,658 characters** (the list is in `notes/michigan-votes-only-bill-no-list-20261218.txt`, one bill per line, bill numbers only). The arguments reach the Fargate task as `containerOverrides.command`. What limit applies to the task overrides (I recall 8,192 characters for the whole structure) and to the trigger's query string, how much of it the other overrides already use, and, if the list does not fit, the split you would use (two or three runs).
2. **The incremental baseline.** The scraper's code (`scrapers/mi/bills.py:647-650`) does not write `mi/_cache/mi_last_actions_2025-2026.json` for a `bill_no` run. Please read the file's last-modified time and size now (it was 2026-12-17 02:14 UTC, 236,135 bytes in your report `86da0ec`), so a later read can show it unchanged.
3. **Bills outside the list.** The load is `os-update mi --import` over the folder the run produced (an upsert by bill; I found no code that removes a bill absent from a scrape, and `scrape.sweep_import` is "import as you go", not a deletion sweep). Please read, for Michigan 2025-2026, the number of bills (the Mac copy has 4,501) and the number of vote events (1,329 on 1,015 bills), so a later read can show that bills outside the list kept theirs.
4. **After the scrape.** For a manual Michigan trigger, does the pipeline run the archive and LegBot after the scrape and load for a `bill_no` run too (the docstring of the state trigger says the same pipeline as the scheduled job)? Can a run be limited to the scrape and the load? Which scrapers image revision does a launch resolve to today (your 12-17 nightly ran revision 211)?
5. **The 12-18 02:00 UTC Michigan run** (your report `9d760af` said you would read it): how many of the 20 journal skips repeated, and of what kind (404, challenge, 403)? The roll calls are on the 12-16 Senate journal (#288 to #297) and House journal (#406 to #415).

## Why (plain words)
Ramon chose, on 2026-12-18, a votes-only re-read of the 1,016 Michigan bills that have a vote event (1,015) plus HB 4913, instead of an all-bills run: it gives the 1,329 stored votes their keys (#663), fixes the four 0-0-0 Senate votes (HB 4746, HB 5570, SB 373, HB 5249), HB 4518's repeat, and the #649 and #527 corrections, in about 2 to 3.5 hours instead of 8 to 9. It is **not a go**: a separate go in his own words is still needed, and its gates are your 12-18 read, a cloud reachability read with no real block (a 404 on a page not yet published is not a block), and the new image revision.

## Not authorized by this note
Any trigger, scrape, load, archive, restart, cookie mint, write, restore or deletion; any other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
