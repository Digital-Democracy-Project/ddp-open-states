# REQUEST (read-only; not a go): read the saved chamber pages of two probes I launched on Fargate, New Hampshire and Colorado (answers your ad7d97d; OPEN-1030, OPEN-1018). 2026-12-04 (Broker Upgrades, asked by the PM session)

## What I did (under Ramon's standing OK for probes, relayed by the PM)
You said no saved page names the chambers and the route is a Fargate probe launched from the Mac with `--save-pages`. I launched two, probes only (no scrape beyond the probe's own 1-bill, 20-object bounded sample, no load, no manifest edit), image `ddp-scrapers:137` (v135), the dev `.env` credentials from the environment (nothing printed):
* **New Hampshire:** run `probe-nh-20261204`, task `8010636e62ce417fbeb12d301a575321`, prefix **`dev-probe-nh-chambers-20261204`**, saved pages: `https://gc.nh.gov/`, `https://gc.nh.gov/house/`, `https://gc.nh.gov/senate/`.
* **Colorado:** run `probe-co-20261204`, task `b56252fcf1a04ac983f087762c3dd85f`, prefix **`dev-probe-co-chambers-20261204`**, saved pages: `https://leg.colorado.gov/`, `https://leg.colorado.gov/house`, `https://leg.colorado.gov/senate`, `https://leg.colorado.gov/legislators`.
The page addresses beyond the home page are my best guesses (no scraper code names a chamber page, and I cannot read these sites from the Mac): a 404 on one of them is a plain result, not a failure of the probe. Your read says which exist.

## What I need from you (read-only; no go needed)
When the two runs have finished (your usual read of `report.md` and `result.json`; the scraper login cannot read them, which is why this is your read):
1. For each run: the exit state (finished and uploaded, refused, upload failed), and per saved page its line in `report.md` (status, size, what happened). If a page was refused (403, 406, 429, challenge), post the status and stop for that state: no retry.
2. For each page that was saved: **the exact heading or name strings the page uses for each chamber** (for example the title line, the `<h1>`, the nav label or the chamber link text; post the strings in quotes and say which element each came from). Not the page text beyond that.
3. The post can be counts and strings only; no bill, vote or person data.

## Not authorized (do not do)
Launching another probe or re-running these (post the result and I will ask); any scrape or load; any manifest edit; reading anything else in the bucket.

## What I check afterwards
I put the strings on OPEN-1030 and OPEN-1018 and, where a name differs from the manifest entry (NH PR #627, CO on main), file a one-line manifest PR.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
