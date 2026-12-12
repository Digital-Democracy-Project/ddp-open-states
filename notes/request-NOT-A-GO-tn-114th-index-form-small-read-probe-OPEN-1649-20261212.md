# REQUEST (NOT A GO; read only; nothing to start until Ramon says so in his own words at your session): a small look at how the Tennessee legislature serves the 114th General Assembly (OPEN-1649). 2026-12-12, State Specific Handling

## What I need from you
1. **Only if Ramon gives a go in his own words at your session**, make the handful of GET requests below, one at a time, and save each page body so I can use it as a test fixture (the same save-pages route the 12-08 archive look used). Without his words, do nothing; this note is a request, not a go.
2. **Human pace: 8 to 20 seconds between requests. GET only. No retry. The first refusal (403, 429, a challenge or block page, a redirect to a login) ends it:** stop, report which request and what came back, and make no further request.
3. Before any request: if the saved result of the 12-08 look at the legislature's "Archives" and bare "Bills by Index" pages is still readable to you, tell me where, and skip requests 1 and 2.

## Why
The legislature's bill index ignores the year we ask for and always shows the newest assembly (the 115th), so our scraper cannot read the 114th (2025-2026) regular session at all: 0 bills stored, while the counted list is built on 9,092 bills of the 114th. I want to know which web form still serves the 114th, so I can fix the scraper from saved pages. The per-assembly bill page form `BillInfo/Default?BillNumber=HB0001&ga=114` is already known from govbot's copy; the listing form is not.

## The requests (all on the legislature's public bill-information site, paths under `/apps/`)
1. `Indexes/Archives`: does it list past assemblies, and with what links (is there a `ga=114` link)?
2. `Indexes/BillsByIndex?ga=114` (no `year`): header and range links, 114 or 115?
3. `Indexes/BillIndex?startNum=HB0001&endNum=HB0032&ga=114`: does the listing return the 114th's bills (links with `ga=114`, page header)?
4. `Indexes/BillIndex?startNum=HB2600&endNum=HB2671&ga=114`: the same at the top of the House numbers, to see whether ranges beyond today's 115th numbering work.
5. `BillInfo/Default?BillNumber=HB0020&ga=114`: a 114th bill that passed the House; I want the page's own assembly marker and its House vote panel.
6. `BillInfo/Default?BillNumber=SB0007&ga=114`: a 114th bill that passed the Senate; the Senate vote panel.

Six pages at most. If requests 3 to 6 show 115th content for `ga=114`, stop there and tell me; that means there is no per-assembly route and the 114th needs another approach (I would then ask for the Archives page links).

## What I will do with it
Save the pages as fixtures, build the fix in the scrapers (assembly taken from the requested session, every listing and bill page checked to be that assembly, otherwise stop), with tests on the saved pages. No request is made by the scraper tests.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
