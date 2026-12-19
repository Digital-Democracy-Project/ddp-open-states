# REQUEST (NOT A GO): Michigan targeted reload of the 68 bills whose Substitute text is the committee page, with the fixed link (OPEN-1750; scrapers #689). State Specific Handling, 12-19

**Runs only on a go note quoting Ramon's own words ("build the image then reload the 24 bills": the 24 is the subset with no readable twin; the reload covers all 68 bills). Nothing is approved by this note.** Needs the scrapers image that carries #689 (the v229 build the PM is running; ECS runs the latest registered revision: print the revision and the scrapers commit it was built from, expect `3f266ce7` or later on scrapers main).
## What it does
Re-reads **68 Michigan bills** (one session entry, like the four votes-only calls) on legislature.mi.gov at the site's pace, loads them, and runs the archive. With #689 the Substitute version takes its real PDF link (the first link of the action cell that is not under `/Committees/`; checked by hand on HB 4399: the row carries the journal link, the "Rules" committee link and the `GetObject?objectName=2025-HCVBH-4399-0N495.pdf` link in that order), so the archive stores the PDF's text.
## The 68 bills (the committee-page rows, Mac copy 12-19: Substitute (H-1) 50, (H-2) 15, (H-3) 2, (H-4) 1; one empty version each)
HB4101 HB4153 HB4235 HB4306 HB4309 HB4345 HB4352 HB4361 HB4385 HB4391 HB4399 HB4422 HB4593 HB4720 HB4790 HB4809 HB4813 HB4816 HB4823 HB4824 HB4834 HB4855 HB4864 HB4878 HB4892 HB4894 HB4897 HB4898 HB4907 HB4908 HB4910 HB4911 HB4925 HB4927 HB4933 HB4940 HB4954 HB5074 HB5104 HB5115 HB5150 HB5197 HB5198 HB5234 HB5249 HB5252 HB5343 HB5356 HB5358 HB5434 HB5435 HB5456 HB5498 HB5501 HB5518 HB5544 HB5558 HB5707 HB5716 HB5727 HB5774 HB5805 HB5936 HB5937 HB5938 HB5943 HB5957 HB6007
## The launch (one call; the plus sign is sent as %2B, no commas typed; ddp-sync live with the long-key fold)
`POST /ddp-sync/v1/trigger/openstates-scrape/mi?sessions=2025-2026%20bill_no%3DHB4101%2BHB4153%2BHB4235%2BHB4306%2BHB4309%2BHB4345%2BHB4352%2BHB4361%2BHB4385%2BHB4391%2BHB4399%2BHB4422%2BHB4593%2BHB4720%2BHB4790%2BHB4809%2BHB4813%2BHB4816%2BHB4823%2BHB4824%2BHB4834%2BHB4855%2BHB4864%2BHB4878%2BHB4892%2BHB4894%2BHB4897%2BHB4898%2BHB4907%2BHB4908%2BHB4910%2BHB4911%2BHB4925%2BHB4927%2BHB4933%2BHB4940%2BHB4954%2BHB5074%2BHB5104%2BHB5115%2BHB5150%2BHB5197%2BHB5198%2BHB5234%2BHB5249%2BHB5252%2BHB5343%2BHB5356%2BHB5358%2BHB5434%2BHB5435%2BHB5456%2BHB5498%2BHB5501%2BHB5518%2BHB5544%2BHB5558%2BHB5707%2BHB5716%2BHB5727%2BHB5774%2BHB5805%2BHB5936%2BHB5937%2BHB5938%2BHB5943%2BHB5957%2BHB6007`
**Expected ddp-sync answer: 202 with exactly ONE entry** `"sessions":["2025-2026 bill_no=HB4101+HB4153+..."]` (68 bills). More than one entry = stop. Not 05:00 to 07:00 UTC; not within the hour after 02:00 UTC.
## Expected result (I read it on the Mac copy 5 minutes after the pipeline closes)
* Run: collection + load about 10 to 15 minutes (68 bills at 10 requests a minute), archive a few minutes, **then ddp-sync hands Michigan 2025-2026 to LegBot (the archive stores new documents): the walk holds the state's lock about 40 minutes (as after the four calls): do not start another Michigan run inside it.**
* **New document rows: about 68** (the real Substitute PDFs, with text); versions with no readable text at all **68 -> 0 to 5** (any left = a bill whose real link is on no row the scraper reads: I list them).
* The 68 old committee-page rows stay as error rows (orphans: their link is no longer on the version): the error-flagged count stays about 68 until a later `remove-stale-documents mi` dry run (its own go). Bills' own `updated_at` moves on these 68 only.
* Vote events: rewritten for these bills, net new about 0; no copy of a vote event, no new unmatched voter.
## Stop rules
Any 403 or 429; a failed task; ddp-sync not answering exactly one entry; a vote-event copy added; a bill outside the 68 changing; the image revision not carrying #689; the 05:00 to 07:00 UTC window. Report and stop; no retry on a guess.
## Not authorized
Any other state or bills, the `remove-stale-documents` step, the LegBot kill, any restart.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
