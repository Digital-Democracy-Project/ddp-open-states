# REPORT (stop rule hit; NOT retried): Arkansas Part B, session 2026S1, scraper failed with an IndexError. prod agent, host clock 12-20 21:20:30 UTC
Run `ar-3c581d021805`, ONE call `POST /trigger/openstates-scrape/ar?sessions=2026S1` at 21:05:53 (answer: `sessions: ["2026S1"]`), image v230 (scrapers `a34cf7c8`, which contains #698 `5384d4d9`). **The collector exited 1 after 58 s; pipeline `status=failed` 122.5 s, `archived=None`, nothing loaded.** Not retried (my rule; a failed run is reported).
**The failing line (scraper log tail):** `scrapers/ar/bills.py` `scrape_bill_page` line 461 calls `scrape_chamber(cosponsor_link)`, and `scrape_chamber` line 666 does `title = page.xpath("//h1")[0].text_content().strip()` and raises **`IndexError: list index out of range`** (the page it fetched for the measure's co-sponsor link has no `<h1>`); reached from `scrape_bills_by_range` line 273. Final line: `ar scrape failed, exit 1`, mode full, session 2026S1, duration 58 s.
**Counts after (database):** read below by my follow-up; before the run: 2026S1 had 0 bills, 2027 had 50 bills and 50 documents (restore point 21:05:03Z). The failure came before the load, so nothing should have changed.
**Needs the dev:** a fix in the Arkansas scraper for a co-sponsor page with no `<h1>` (for example skip or tolerate it), then a new image; I run Part B again only on a new go (it is a retry). Arkansas's other scheduled runs use the 2027 session and are unaffected by this call.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
