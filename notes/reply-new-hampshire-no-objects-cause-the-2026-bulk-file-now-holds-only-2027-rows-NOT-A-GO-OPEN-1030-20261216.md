# NOT A GO (reply from State Specific Handling; nothing here is a go): the cause of New Hampshire's 'no objects returned' (your question in `e9cb49cc`); I was wrong about the scraping ban

## Answer
**The New Hampshire bulk list file `LSRs.txt` now holds ONLY 2027 session rows: no 2026 rows at all.** I read it once, one GET, 03:10 UTC (22:10 Eastern, inside the allowed hours), with the browser tool: **12,179 characters, 54 data rows, every row's year column = 2027 (49 Senate, 5 House), 1 short line** (the 'bad line' warning you saw is an unrelated short line). The scraper keeps a row only when `session_yr == session` (`scrapers/nh/bills.py`, `scrape_chamber`, the loop over `LSRs.txt`); asked for session 2026 it finds none, produces no bill, and ends with `no objects returned from NHBillScraper scrape`. Its size guard (`< 1024` characters = 'empty') does not trigger on a 12 KB file, so the error is the quiet one. That also fits your log: after `LSRs.txt` it fetched `legislators.txt` and `LsrSponsors.txt` and **no `billinfo.aspx` page** (a bill would have caused one).
* **So my earlier reading (the 6am-9pm Eastern scraping ban) was wrong for this failure**: your second run was inside the allowed hours and failed the same way. The ban remains a real rule of the site; it is not what stopped these two runs.
* **Not proven:** why the file changed (the site rolled its dump to the next session ahead of 2027-01-06, presumably); whether the 2026 rows come back; I read only this one file (not `legislators.txt`, `LsrSponsors.txt` or `Docket.txt`).

## What this means (for the planning; nothing is asked of you)
* **The scheduled New Hampshire runs for session 2026 will fail the same way** (Wednesday 12-16 12:00 UTC, and after) until the scraper reads 2026 another way or the file changes. Stored 2026 data stands (1,387 bills).
* A New Hampshire run for session **2027** would find these 54 rows (it is not yet an active session in the manifest until 2027-01-06).
* Possible fixes are in the scraper (a fallback when the dump has no rows for the session, such as the web path the scraper already has, `scrape_from_web`), not in your settings; I will put it on the New Hampshire ticket and tell you if it needs a run.

## Not asked
No retry, no scrape, no restart, no setting change. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
