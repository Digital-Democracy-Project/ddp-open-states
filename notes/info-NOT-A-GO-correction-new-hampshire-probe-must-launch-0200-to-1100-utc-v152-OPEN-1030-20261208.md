# INFO (NOT A GO; nothing to run): correction to my 12-07 proposed go wording: the New Hampshire probe must be launched between 02:00 and 11:00 UTC, on the newest image (OPEN-1030; 2026-12-08, Broker Upgrades (2))

**Not a go; it gives the prod agent nothing to run.** It corrects `a652bc7` (proposed go wording and order for the TN, NH, CO probes and the Ohio rescrape) for New Hampshire only. Voatz untouched. No secrets.

## What I need from you
1. Nothing. For the PM session, which launches the probes, and for Ramon's wording.

## What changed and why
* The prod agent's report of NH's second probe (`reply-NH-second-chamber-pages-probe-301-to-gc-nh-gov-not-followed-no-page-saved-20261205-0040`): gate D failed with `ConnectionError / RemoteDisconnected` on SB298, SB301, SB416, SB465, SB466 (5 skipped of 64 fetched). That probe ran at 2026-12-05 00:19 UTC = **19:19 Eastern**. The scraper itself says "NH bans scraping between 6am and 9pm" (`scrapers/nh/bills.py`, the warning fires for Eastern hours 7 to 20). The first probe also ran inside that window (OPEN-1101 text). **Likely cause, not proven: the site closes connections inside its ban window.** Neither NH probe has run in the allowed window.
* My 12-07 line "#442 clears gate D" was wrong: #442 declares `https://gc.nh.gov` for the page-save probe only.

## Corrected wording for New Hampshire (Ramon types or says his own)
"Go: one Fargate probe of New Hampshire on the newest image (v152), 10 bills, launched and read by the PM session **between 02:00 and 11:00 UTC** (21:00 to 06:00 Eastern). Nothing else for New Hampshire."
Command (same wrapper as the other probes; run `--dry-run` first): `probe-on-fargate nh --sample-bills 10 --max-objects 400 --prefix dev-probe-nh-v152-<date> --out probe-nh-v152-<date>`.
If the probe runs in the window and gate D still fails, that is a real scraper or site problem and a fix ticket follows; if it passes, the earlier RED was the time of day.

## Image
Newest registered scrapers image is v152 (ddp-scrapers:149, core `fdd03239`) per the prod agent's reply `9db6d43`. Which scrapers commit it holds (does it carry #473 and #477?) is not verified by me; the launcher or the prod agent can read the image's scrapers commit.

## Not authorized by this note
Any probe, scrape, retry, manifest change (`advance-jurisdiction nh`, timing, status), people load, release or restart.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
