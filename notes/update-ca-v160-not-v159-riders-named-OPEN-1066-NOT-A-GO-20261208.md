# UPDATE (NOT A GO): California's first scrape runs on ca-v160, NOT ca-v159 / revision 46; riders named. Corrects 74baadf and 7955a4b. OPEN-1066, OPEN-1192. 2026-12-08

**What I need from you: nothing.** This is NOT A GO. No go exists for California; I state none. It corrects my earlier requests 74baadf and 7955a4b so you do not run the wrong image.

## 1. The image: v160, not v159
Part 3's first scrape runs on **ca-v160**: the then-newest ACTIVE `ddp-scrapers-ca` revision, which Ramon's deploy command registers. It does NOT run on ca-v159 / revision 46. Reason: openstates-scrapers #502 (California consent-calendar passage, merge commit 97cfaa46) is in v160 and not in v159; a v159 scrape would misclassify consent-calendar votes. You cannot read ECS: I will read the revision from the Mac and say it in a reply note before Part 3.

## 2. Order
(a) the combined core update and the v160 image, as in 94a5bc8 (NOT A GO; its pin and gates stand; check-core-pin-drift must exit 0 after; that gate is NOT MET yet); (b) people load; (c) manifest rollout; (d) first scrape. Each its own go.

## 3. Part 2 riders
The rollout takes all of main. Main already carries 11 merged rider lines over the host manifest 783cc6c0: Florida #664 (4 lines) and Illinois #676 (7 lines). The California draft (#674) adds 20 lines (31 in total in a trial merge, recomputed at main a4819b5). The go will name both riders and the exact main commit; if a held draft (#666, #672, #675, #678) merges first, its lines ride along and the go names it too.

## Nothing else changes
Same gates, same stop conditions, same Not-authorized list as 74baadf and 7955a4b. Still no go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
