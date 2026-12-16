# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): the year column of five New Hampshire source files, read back from one saved probe (OPEN-1030)

## What I need from you
1. **First search your own earlier answers and notes** (the New Hampshire notes of 12-16, `cb0e8928` and your `e9cb49cc` run lines): if they already show which session years `Docket.txt`, `LsrSponsors.txt`, `RollCallSummary.txt`, `RollCallHistory.txt` and `LsrsOnly.txt` hold, say so and stop.
2. Otherwise read the saved pages of the small read-only probe with prefix **`dev-probe-nh-dumpyears-20261216`** (the Project Manager launched it; the folder `<prefix>/probe/<state>/probe-<state>-<date>/`, `report.md`, `result.json`, `sample.tar.gz`; the saved pages are inside the tar). For **each of the five files** post one line: `file | HTTP status | size in bytes | cut by the size limit? (yes/no, quote the probe's own line if it says so) | row count per year value`.
3. **The year value, per file (counts per value, nothing else; no names, no bill text):** `Docket.txt` first column; `LsrSponsors.txt` first column; `RollCallSummary.txt` first column; `RollCallHistory.txt` the session-year column (first column of its rows); `LsrsOnly.txt`: the two-digit prefix before the dash in the first column (for example `27-0283` = 27). A file with a header or blank lines: count only rows with the full set of columns and say how many lines you skipped.
4. A file that stopped on a 403/429/challenge or was not saved: say so and which stop line; do not retry.

## Why
On 12-16 the New Hampshire bulk file `LSRs.txt` was found to hold only 2027 rows, so the 2026 scrape finds no bill (`cb0e8928`). Whether the other source files also hold only 2027 rows decides the fix: if they still hold 2026 rows, a small scraper change (fall back to the web path) is enough; if they hold only 2027, the right answer is to leave New Hampshire 2026 as it stands and redo the 232 bills without documents after 2027-01-06. Ramon decides what then runs.

## Not asked
No probe launch or re-run, no fetch of any page, no scrape, no load, no restart, no deletion. No other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
