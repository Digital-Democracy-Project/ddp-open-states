# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): Iowa SSB 3149: the 2026-session run log lines, the saved BillBook dropdown, and the latest 2026-session run's closing line (OPEN-673, OPEN-963)

## What I need from you
Lines and counts only (no page bodies). **First search your own earlier answers** (your `a9148c2f` of 12-16 read the 2027 (ga=92) run `ia-76ed5156e910`, not the 2026 session).
1. **The 2026 session (ga=91) Iowa run logs:** in the log of the newest Iowa run(s) that walked the **2026 session (`ga=91`)**, quote **every line that names `SSB 3149` or `SSB3149`** (a GET of its `billHistory?billName=...&ga=91`, a `save bill`, a `Skipping`, a warning, an HTTP error, a 500, a timeout, a 'No sponsors/title info found', a 'No history is recorded'), with its time. If there is none: say 'no line'. If you cannot read a ga=91 run log, say which run ids you tried and from when your logs go back.
2. **The saved BillBook page(s) you already hold** (the saved probe pages for `BillBook` SSB3149, ga=91, from `dev-probe-all-...`): **does the Senate bill dropdown (`senateSelect`) list `SSB3149`?** yes/no. And whether the neighbours **`SSB3148` and `SSB3150`** are listed (yes/no each). Also the dropdown's total option count.
3. **The latest 2026-session (ga=91) Iowa run:** run id, its closing line (`{"source": "ia", ... "found": N ...}`), and the number of bills it saved (`save bill` lines) if you can count them.

## Why
Iowa's coverage check finds exactly one bill we never stored: SSB 3149 (2026; the legislature's own bill history shows it renumbered as SF 2385 on 2026-02-18; its neighbours SSB 3148 and 3150 are stored). The scraper's rule does not exclude it by date, so the cause must be that it was never listed, or its history request failed. These lines say which.

## Not asked
No scrape, retry, re-scrape, load or deletion; no probe launch; no other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
