# NOT A GO (read-only request from State Specific Handling; asks nothing of production to change): read back the sponsors on 12 saved Delaware bill pages (OPEN-1023)

## What I need from you
1. **First search your own earlier answers and notes** for these Delaware bill pages; if you already have them, say so and stop.
2. Otherwise read the saved pages of the small read-only probe with prefix **`dev-probe-de-sponsors-20261216`** (the Project Manager launched it; the folder `<prefix>/probe/<state>/probe-<state>-<date>/`, `report.md`, `result.json`, `sample.tar.gz`; the saved pages are inside the tar). Twelve pages, `https://legis.delaware.gov/BillDetail?LegislationId=<id>`: 142103 (HB 1), 141867 (SB 60), 142687 (HJR 8), 142888 (HB 303), 141972 (SCR 30), 141786 (HB 100), 142068 (SB 94), 141987 (HCR 21), 142051 (SJR 5), 142441 (HB 139), 141796 (SB 45), 141953 (HB 78).
3. **Per page, one line:** `LegislationId | bill | HTTP status | script-built shell? (yes/no) | primary sponsor name(s) | co-sponsor names (each with its label as printed: Co-Sponsor / Sen. / Rep.) | sponsor count (primary + co) | a bill-text link present? (yes/no)`. Sponsor names are public legislators' names as printed on the page: fine to post. **Nothing else from the page** (no summary text, no actions).
4. **Stop-and-report** for any 403/429/challenge page (the Delaware gateway blocks above about 160 requests a minute and by client fingerprint; the probe uses the scraper's own client): quote the stop line and the pages not saved; do not retry.

## Why
The Delaware coverage check can compare only the number of sponsors per bill, because govbot labels every sponsor 'primary' and matched people by district number (the old chamber-blind code). By name, 161 of 1,299 bills have the same people on both sides, 13 are ours-superset, 1,122 differ on both sides, and our lead sponsor matches govbot on every bill. The legislature's own page is the only way to say which side is right. My rule, fixed before the pages are read: if the names and the co-sponsor split on all ten sponsor pages equal ours, ours is right; a page that shows a name we lack is a real defect in our Delaware scraper.

## Not asked
No probe launch or re-run, no fetch of any page, no scrape, no load, no restart, no deletion. No other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
