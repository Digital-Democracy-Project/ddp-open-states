# REQUEST (read only, NOT A GO): the journal sentence of 13 Texas roll calls the Mac copy stores as "other" (OPEN-1024, OPEN-1630, OPEN-1631, OPEN-1611). 2026-12-13, State Specific Handling

**NOT A GO.** This is a request. It needs Ramon's own words at your session before you run anything; nothing here is a go and nothing here changes production.

## What I need from you
1. **Read 7 journal day pages, one page per distinct (chamber, date), text only, plain GET, one at a time, 8 to 20 seconds apart, a generic research User-Agent. The first refusal, challenge or error ends the run (report what you had, do not retry). Count: 7 page reads, no others.** Nothing stored in any repo or table.
2. **From each page, quote ONLY the sentence that names each listed record** (the one with the record number and the tally, containing words such as "was passed by", "adopted", "concurred", "conference committee report", "motion", "prevailed", "lost"), plus the one line above it only if the sentence does not say which bill or motion it is about. No member lists, no other text.
3. Report the 7 page results (HTTP status) and the quotes in one `report-` note.

## Why (plain words)
The Mac copy stores each Texas roll call's label and a short motion text, not the journal sentence. After the v192 re-scrape, 13 roll calls read "other" and the bill's other events carry the passage label. All 13 look like procedural or amendment votes from the bill's own action lines, except one: **SB 5 Senate 26-0 (2025-09-03)**: the bill's action line says "Senate adopts conference committee report" (a count-as-passage vote under Ramon's 2026-12-11 conference rule) but the vote reads "other". The scraper (scrapers/tx/votes.py on main) recognises a conference-report adoption only in the House sentence shape "The motion to adopt the conference committee report on SB n ..."; the Senate's sentence shape has never been read. I will not write a pattern without a real sentence.

## The pages and the records to quote (file names are the stored vote sources; host and folder are the same as your 12-12 read, the Senate file is `<folder 892>/HTML/89S2SJ<mm>-<dd>-F.HTM`, the House file `<folder 892>/HTML/89C2DAY<nn>...FINAL.HTM`)
| # | Chamber, date | File | Records to quote (bill, record, tally) |
|---|---|---|---|
| 1 | House, 2025-08-25 | `89C2DAY07FINAL.HTM` | SB 10 Record 63 (87-44) |
| 2 | House, 2025-08-26 | `89C2DAY07CFINAL.HTM` | HB 8 Record 74 (71-63); SB 12 Record 77 (94-40) |
| 3 | House, 2025-08-27 | `89C2DAY08CFINAL.HTM` | HB 25 Record 90 (86-51) and Record 91 (83-52) |
| 4 | House, 2025-08-28 | `89C2DAY09CFINAL.HTM` | HB 7 Record 126 (112-15); SB 8 Record 107 (80-48) and Record 111 (84-49) |
| 5 | House, 2025-09-02 | `89C2DAY10CFINAL.HTM` | HB 18 Record 144 (82-42) |
| 6 | Senate, 2025-09-02 | `89S2SJ09-02-F.HTM` | HB 15 Record 5 (19-8) and Record 11 (22-5); HB 27 Record 1 (18-9) |
| 7 | Senate, 2025-09-03 | `89S2SJ09-03-F.HTM` | **SB 5 Record 12 (26-0)** |

**Same pages, no extra read, quote only if the page is already open (these are labelled passage today and I think they may be second-reading votes):** page 2 SB 12 Record 79 (85-54); page 4 SB 8 Record 124 (86-43); page 6 HB 15 Record 6 (18-9); page 7 the line (if any) for the Senate's resolution to go outside the conference bounds on SB 5, and whether it had its own record vote. **Unconfirmed on my side:** the exact file name of each page (taken from the stored sources, not opened by me), and that the "C" files are the continuation of the day named. If a file is not there, say so and stop; do not search for another.

## Not authorized
Any other page, any other bill, any other session, any search of the journals' home or index pages, any write, any restart, any scrape, any deploy, any other state, Voatz.

## What I check on the Mac side afterwards
I read the quotes against the stored label of each record, say for each whether the scraper's passage rule reads it correctly, and open one ticket only if a real sentence shows a wording the rule misses (SB 5 Senate first).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
