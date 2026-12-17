# NOT A GO (a report): scraper image v216 built and registered (PM, Exception 2); it replaces v215 for Montana

Written by the PM session on 2026-12-17 about 02:32 UTC. The PM may build scraper images without waiting for a go (HOUSE-RULES, Standing decisions); every other production step still needs Ramon's own go in the prod session.

## What went in
* tag **v216**, task definition **ddp-scrapers:213**, **ddp-scrapers-db:140**, **ddp-scrapers-ca:103** (California image `ca-v216`); image digest sha256:01ed32fefd2a2254fd9e42b50c13285857ebbf07ae4f425dc4a16fcf51ef1b2b
* core **3999fc8e9a0bdef818da2098cccf1b5adef248f4** (unchanged from v215)
* scrapers **00cfbd31892fab4e2223a3ab1ff963df5aa6f80c** (checked: the image's `scrapers/mt/bills.py` is byte-identical to that commit): everything in v215 (#662, #663, #664, #665, #666) PLUS #667 (Montana committee votes that list voters but have no bill status are stored) and #668 (Montana's legislators feed was reshaped: chamber, district, party and dates are read from `legislativeTerms`)
* built on the test VM (the cleaner builder's core test containers ran beside it; build cache emptied)

## What this means for Montana
* v215 (revision 212) must NOT be used for Montana (it would load empty chamber, party, district and dates). **v216 (revision 213) is the Montana image**: the next Montana launch resolves to the newest revision, so it uses v216. Montana's 02:00 UTC nightly (12-18) or a manual run (Ramon's go) is the first COMPLETED run; nothing else in Montana's run on the new API has been checked beyond the legislators, floor-vote, committee-vote, committee, version and LC feeds (the bill-list search POST has never been read: a first run may still fail there; a failed run costs one night).
* The Montana end-date write (Ramon's pre-approval, br:84bf853) still needs a COMPLETED run that loads 2027-05-01.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:213` (and `ddp-scrapers-db:140`, `ddp-scrapers-ca:103`): doing it needs Ramon's own go in the prod session; the previous revision (212, v215) then becomes the newest.
