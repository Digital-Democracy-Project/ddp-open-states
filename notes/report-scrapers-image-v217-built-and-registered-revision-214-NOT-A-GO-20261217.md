# NOT A GO (a report): scraper image v217 built and registered (PM, Exception 2); it is now the newest image

Written by the PM session on 2026-12-17 about 03:14 UTC. The PM may build scraper images without waiting for a go (HOUSE-RULES, Standing decisions); every other production step still needs Ramon's own go in the prod session.

## What went in
* tag **v217**, task definition **ddp-scrapers:214**, **ddp-scrapers-db:141**, **ddp-scrapers-ca:104** (California image `ca-v217`); image digest sha256:cd7f4b4df39f00c636fd6eef0dc83ddebc34d6b22fdb0ba978a87c8e93a0f5b8
* core **3999fc8e9a0bdef818da2098cccf1b5adef248f4** (pinned deliberately: core main is now 5d6f069a, which carries the stored-text cleaner for Vermont, Virginia and Massachusetts PDFs; v217 does NOT have it, so nothing in a refresh or archive changes stored text)
* scrapers **43198dfc1c698157674562575ac8816c147d56cd** (checked: the image's `scrapers/ma/bills.py` and `scrapers/mt/bills.py` are byte-identical to that commit): everything in v216 (#662 to #668: Montana end date 2027-05-01, Michigan and US vote keys, New Jersey placeholder titles for bills with text and a blank synopsis, Montana legislators from `legislativeTerms`, Montana committee votes with voters and no bill status) PLUS #669 (Montana: a floor vote with an unlisted status and no `bill.draft` no longer crashes) and #670 (Massachusetts: the /CoSponsor page is retried up to 3 times, fetch failures are counted in the `OPEN-1601:` end line, and a bare or partial run records the bills it saved without cosponsors in `ma_catchup_194.json`)
* built on the test VM, which was empty beforehand; build cache emptied

## What this means
* v217 (revision 214) is now the newest revision: the next launched task of any family uses it, including the New Hampshire probe parts still running (the New Hampshire scraper is unchanged) and tonight's Montana 02:00 UTC nightly and Monday's Massachusetts 12:00 UTC run.
* Montana can run on v216 (revision 213) or v217 (revision 214); v215 (revision 212) must NOT be used for Montana.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:214` (and `ddp-scrapers-db:141`, `ddp-scrapers-ca:104`): doing it needs Ramon's own go in the prod session; the previous revision (213, v216) then becomes the newest.
