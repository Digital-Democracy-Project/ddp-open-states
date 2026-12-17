# NOT A GO (a report): scraper image v218 built and registered (PM, Exception 2); it is now the newest image

Written by the PM session on 2026-12-17 (host clock ~19:23 UTC), on Ramon's own words in his /ask-me ("Build it now"; and "Yes, include it in v218" for the Massachusetts catch-up setting). The PM may build scraper images without waiting for a go (HOUSE-RULES, Standing decisions); every other production step still needs Ramon's own go in the prod session.

## What went in
* tag **v218**, task definition **ddp-scrapers:215**, **ddp-scrapers-db:142**, **ddp-scrapers-ca:105** (California image `ca-v218`); image digest sha256:7de9e5e2bee9cca2d620f06bf7910ac8a81008f8e0922bc00849f25d761614d2 (ca-v218 sha256:56eee5963ca3e624eb468d82a16d6ca37f39c7143cfc4b668474f12a1083664d)
* core **a360fde5cda1791ac15dd64906bc6295ab4e1c9b** (pinned deliberately; core main at build time): carries the stored-text cleaner for Vermont, Virginia, Massachusetts and Indiana (#322, #325), the Massachusetts OCR for image-only PDFs (#323), South Carolina 'Current' (#324), the Vermont comparison cleaner (#326), the archive connect timeout 15 s (#327), and the Virginia PDF reader that keeps unnumbered header lines (#328)
* scrapers **2797b81b0b6439e323e9e03ed15d8ffd6e0d07c5** (scrapers main at build, unchanged during the build): everything in v217 (#662-#670) plus the South Carolina 'Current' rename (#671), the Alaska SB 21 garbled-total fix (#672) and the Alaska joint-session veto votes filed under 'legislature' (#673)
* manifest: ddp-open-states main **1b16e19f0f9d2ee243d6f0fe0d092aab67cd0e43**: includes `ma scrape.start_filter: true` (#795: the first MA run on v218 reads every bill, saves ma_catchup_194.json + the retry set, later runs read only the catch-up set, full walk every 28 days) and Vermont's `diff_cleaner: clean_vt_text` (#796). NOT in this image: the Montana twin-vote fix (#674, reviewed, unmerged: next image).
* built on the test VM, which was empty beforehand (only the link-probe redis); build cache emptied
* NOT checked by the PM (not asked): the core-pin drift check against api-v3's copies (it fails until api-v3 is rebuilt on core a360fde5: the build output says so) and the EC2 ddp-sync core rebuild (DDP_CORE_SHA / DDP_SCRAPERS_SHA): those are release steps for the prod side, not needed for the extraction/archive/scrape tasks that run on Fargate.

## What this means
* v218 (revision 215) is now the newest revision: the next launched task of any family uses it, including tonight's 02:00 UTC nightlies (Montana, New Jersey: the A 5490 test) and the next Massachusetts run (~12:00 UTC daily cadence).
* Rollback = deregister revisions ddp-scrapers:215, ddp-scrapers-db:142, ddp-scrapers-ca:105 (needs Ramon's own go in the prod session); the previous image is v217 (revision 214).
* Nothing runs because of this note. Ramon's go-notes for the first runs on v218 (Montana now; Indiana + Massachusetts text saves; Massachusetts scans; South Carolina run; Alaska veto bills) follow as separate relays of his own words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
