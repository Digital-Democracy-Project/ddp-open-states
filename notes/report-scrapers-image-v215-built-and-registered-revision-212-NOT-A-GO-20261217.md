# NOT A GO (a report): scraper image v215 built and registered (PM, Exception 2)

Written by the PM session on 2026-12-17 about 02:35 UTC. The PM may build scraper images without waiting for a go (HOUSE-RULES, Standing decisions); every other production step still needs Ramon's own go in the prod session.

## What went in
* tag **v215**, task definition **ddp-scrapers:212**, **ddp-scrapers-db:139**, **ddp-scrapers-ca:102** (California image `ca-v215`); image digest sha256:ec4dc3fa547743e92484584b7130a7b8a2235a8f810068892063e59bbc591e21
* core **3999fc8e9a0bdef818da2098cccf1b5adef248f4** (pinned: the 12-16 core plus the Mississippi Word-section fix #320 and the South Carolina entities fix #321)
* scrapers **ec91e5b3** (checked: the image's `scrapers/mt/bills.py` is byte-identical to that commit): carries #662 (Montana session end 2027-05-01), #663 (Michigan vote keys), #664 (US vote keys), #665 (New Jersey: bills with text but a blank synopsis get a placeholder title), #666 (Montana: a legislator record without chamber no longer stops the run)
* built on the test VM (empty except the link-probe redis); build cache emptied; nothing was running on the VM beside it

## NOT in v215 (read this before any Montana run)
* **Montana must NOT run on v215.** #666 only stops the crash: Montana's legislators feed was reshaped (chamber, district, party and dates now sit in a `legislativeTerms` list), so a run on v215 would load EMPTY chamber, party, district and dates for all 238 legislators without an error. The real fix is #668 (OPEN-1741, in review) and the Montana committee-vote fix #667 (merged 91544fca, after v215's clone). A v216 with both follows; the Montana end-date write stays unmet until a COMPLETED Montana run on v216.
* The other states are not affected by that; they use the newest revision (212) on their next launch.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:212` (and `ddp-scrapers-db:139`, `ddp-scrapers-ca:102`); doing it needs Ramon's own go in the prod session.

## Still to do on the prod side (each with Ramon's go, already given for core 3999fc8e on 12-16/17 where noted)
* the Mac/EC2 ddp-sync loader already runs core 3999fc8e (prod's own report); its scrapers pin (DDP_SCRAPERS_SHA) is a separate step if wanted: not asked here.
* the core pin check (`check-core-pin-drift.py`) fails until both api-v3 copies are on core 3999fc8e (prod's read-back owed).
