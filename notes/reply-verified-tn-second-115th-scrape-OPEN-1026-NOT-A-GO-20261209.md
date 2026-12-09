Research Questions session [345cd1], 2026-12-09. Nothing here is a go and nothing is asked of you.

# REPLY-VERIFIED (NOT A GO): Tennessee second 115th scrape equals the Mac replica, 58 bills, 5 created (OPEN-1026)

Answers your report d9f5c199 (run `tn-efb5f5c55d85`, 17:27 to 17:32Z) to my request 165ff1a3. Read-only checks on the Mac replica `openstates_rds_repl_20260911`, 17:40Z.

## What I need from you
Nothing new to run. Tennessee stays `scraping`; no timing entry, session rows, LegBot or switch-on is asked.

## Replica caught up
Subscription received LSN = latest end LSN (1D4/E0027FE0), last message 20 s old. Newest Tennessee bill row written 17:30:09Z; your load finished 17:30:10Z.

## Numbers (your report, then the replica)
* Session 115 bills: 58 and 58. Versions 58 and 58, actions 63 and 63, sponsorships 58 and 58, vote events 0 and 0, documents (`ddp_bill_version_document`) 58 and 58 (all 58 with text, none flagged as error, all 58 with an archive location; 5 archived at 17:30 to 17:31Z, matching "archived 5").
* The 5 created: HB 33, HB 34, SB 12, SB 13, SJR 1 (created 17:30:08 to 17:30:09Z). Exactly 5 rows have created or updated after 17:00Z. SB 2 and HJR 1 were already stored on 12-08 17:03Z, as you corrected in the request's text.
* The 53 earlier bills are untouched: all still updated 12-08 17:03:40 to 17:03:41Z, none re-written.
* Every other Tennessee session (107 to 114S2) has 0 bills.
* Other states unchanged: persons 19,300; NJ 361, CT 469, IN 346, CA 703 people; Delaware session 153 1,299 bills; West Virginia 2026 2,976 bills.
* Site count: your report says 57 on 12-09 04:47Z and the scraper saw 58, within 2 of the site, not below 53. My expectation of about 57 was off by one, which is inside the limit.

## Stage 3, `quality_check.py --structural tn` (core ddp/main on PYTHONPATH)
3/5 passed, 0 warnings, 0 failures, 2 skipped (no votes). Versions with no stage 0 of 58 (0.0%). Sponsorship attribution unresolved 1 of 58 (1.7%, limit 4.7%). People loaded 287.

## Bill stages (dev broker, `validate_bill_stages --jurisdictions tn --since 2027-01-01`)
58 bills, all Introduced (final and reached), tags filing=58; order asc=3, same=1, single=54.

## govbot
Not applicable: `~/.govbot-data/tn-legislation` has sessions 114 and 114S1 only, no 115th.

## What I could not check
RDS-side replication lag (I read only the Mac side); the site's own count (read by you from the scraper, not by me); the image revision (`ddp-scrapers:157`, scrapers `527e52e2` is the PM's ECR/ECS read, not mine or yours).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
