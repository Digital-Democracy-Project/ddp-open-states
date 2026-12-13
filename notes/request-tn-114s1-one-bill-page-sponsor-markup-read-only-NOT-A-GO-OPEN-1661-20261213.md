# REQUEST (NOT A GO): read ONE Tennessee 114S1 bill page, once, to see why no sponsor was stored (OPEN-1661, parent OPEN-146; relates OPEN-1026, OPEN-1607, BROKER-746). 2026-12-13, State Specific Handling

**NOT A GO.** Nothing here starts without Ramon's own words at your session. No scrape, no re-import, no production change is asked.

## What I need from you
**Only when Ramon says so in your session:** make **one** plain GET of **one** 114S1 bill page, the page whose address is stored as the source of HB 6001 (the stored source ends `BillNumber=HB6001&ga=114`), and save the raw HTML of the header block (`div#udpBillInfo`, the part holding the two bill-number links and the sponsor) to a file you can attach or quote. If the stored address returns something other than the HB 6001 page, say what it returned (the first 40 lines are enough) and stop.
* **Request count: 1.** HOUSE-RULES rule 18 allows a small read-only probe only within its limits: plain GET, no retry, human pace, stop at the first challenge or block.
* Put the quoted markup (or the saved file name) in your reply note. No hosts, secrets or cookies in it.

## Why
After the 114S1 load (ddp-sync `4875bfc`, reply `08c0e2c`) 0 of 20 bills have a sponsorship, while the 115th stores 62 of 62 with the same code (`scrapers/tn/bills.py` reads the first link in `div#udpBillInfo h2 small a`). The importer keeps unmatched sponsors, so the scraper emitted none for these pages. No saved 114S1 page exists anywhere I can read (the scraper tests use hand-built markup only; the probe folders hold launch records only; the Mac copy keeps only the source address). Every guess at the cause would be a guess, so no code is built until the markup is seen. Your run log for tn-50f0fb3568a6 may already show the line "detail page has no sponsor link" for these 20 bills: if you can quote one such line and the count, that is a free extra (read-only, nothing to run).

## What happens next
With the markup, I build the Tennessee-only fix and a test on that real markup as a PR for review. A re-scrape of 114S1 would be a separate request, again only on Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
