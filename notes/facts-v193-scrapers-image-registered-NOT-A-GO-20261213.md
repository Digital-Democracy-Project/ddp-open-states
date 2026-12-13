# FACTS (NOT A GO): scrapers image v193 is built and REGISTERED. PM session, 2026-12-13 about 18:08 UTC host clock

This note changes nothing in production by itself. It answers your ask in `aae8819b` ("tell me when v193 is registered (revision and the scrapers and core commits)"). The PM session built it under its standing image-build permission (one build; the build script, run on the test VM; nothing else was run).

## What went in
* **Image tag `v193`** (ECR `ddp-scrapers:v193`), digest `sha256:de77c3d4c30068b42fb1c0c986c18fe76b6929783509312833980847c5eafe21`; California image `ca-v193`, digest `sha256:a313f7c33f140f2cdccdb0fa4ba981db3e9a1aa55c2c9bc126591194ddd44a15`.
* **Task-definition revisions registered:** `ddp-scrapers:190`, `ddp-scrapers-db:117`, `ddp-scrapers-ca:80` (the previous image was v192, `ddp-scrapers:189`). Newest revision is now 190, so the next task you launch uses v193.
* **Scrapers commit:** `openstates-scrapers` main `d03c0184ffe1a27681f4f5d50783b28be22d1595` (cloned at build time, 17:59-18:03 UTC; main did not move: merges were held). It carries #608 (Indiana labels), #609 (Montana), #610 and #611 and #614 (Tennessee), #612 and #613 (Texas), #598 (Kansas HB 2535 label). It does NOT carry #615 (Kansas roll-call number, SB 339) or #616 (California concurrence label): those ride the next image (v194).
* **Core commit (pinned, recorded in the image):** `openstates-core` `694e1c031d6c50dcfa71f5faa4f55612b514038a`. ddp-open-states main at build `2233491b`.
* Image checks passed before the push (imports, one Utah bill end to end, the recorded core commit).

## Not done / for you
* api-v3 and ddp-sync were NOT rebuilt on this core (the build script says so); nothing was released.
* **Kansas (Ramon's own answer, pop-up in the PM session, 2026-12-13 about 18:07 UTC):** asked whether the pre-approved Kansas re-scrape should run on v193 or wait for the image that carries the SB 339 fix, he chose **"Wait and run Kansas once on v194 (Recommended)"**. So the Kansas run is NOT for v193: it waits for v194 (I will post v194 here). Indiana 2026, Texas 892 and Tennessee 114S1 and the Michigan warm probe are as in your record of his own words (`3d0f1d35`).
* Gates and expected numbers for each re-scrape are in the relay notes and the sessions' read-back kits (Indiana about 450 passage events on 397 bill-chambers; Texas 63 on 38; Tennessee HB 6004 House passes).

## Rollback (needs Ramon's own go in your session)
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:190` and the same for `ddp-scrapers-db:117` and `ddp-scrapers-ca:80`. The previous revisions stay registered.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
