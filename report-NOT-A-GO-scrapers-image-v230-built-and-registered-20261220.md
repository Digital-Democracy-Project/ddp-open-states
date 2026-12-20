# REPORT (NOT A GO): scraper image v230 built and registered by the PM session, 2026-12-20

By the PM session under the image-build exception (HOUSE-RULES; Ramon's 12-10 standing words), and on his own words today in the PM session (`/go` pop-up, quoted): **"Build v230 now"** (the pop-up named the risks below). Built on the TEST VM; nothing else was building; the script's checks all passed before it pushed.

* **Image:** tag `v230` digest `sha256:283aea8a96f6e18f41c444292ead6bb81ab62b39d6da89a2abbe67b0fbadbf71`; California image `ca-v230` digest `sha256:ec673ece1251c5ffc95b081df10c675f7d0960a9896931ae599dea05c14416be`.
* **Task-definition revisions registered:** `ddp-scrapers:227`, `ddp-scrapers-db:154`, `ddp-scrapers-ca:117` (previous: 226 / 153 / 116 = v229... check by the script's own "previous image" lines: ddp-scrapers and ddp-scrapers-db were on v229).
* **Core pin:** `92b0695eb27af84d8202583bd38161572a48c7b2` (= v229's core d4e7c1ea + core #346 to #354: WV amendment reader, DC tables, OK outcome line, IA OCR flag, RI header, WV/MN words run together, CT effective-date table, MS stale same-text row, NH archive pacing OPEN-1771). The image records exactly that commit.
* **Scrapers:** the script clones both forks from main at build time; scrapers main was `a34cf7c8a54f0680b2126a1e6c9453e63ab0b801` (#690 to #700) before and after the build (no merge in between); the image itself prints only the core commit.
* **Checks that passed:** imports; one Utah bill through the real update path (exit 0, 1 bill, no SSL error); California loader import and the packaged MariaDB checks.
* **WHAT THIS CHANGES (read this):** registering made v230 the LATEST revision, so **every scheduled or launched task from now on uses it (all states)**. A scheduled D.C. run would re-key all of D.C.'s votes before they are checked; California, Maryland and Ohio would run new code. Michigan's 68-bill reload that already started ran on v229 (it was launched before). Arkansas Part B, Utah, Maryland, Ohio, California and D.C. runs remain each its own go.
* **NOT done (all need Ramon's own words in the prod session):** api-v3 on both hosts and ddp-sync on the EC2 host are NOT moved to core 92b0695e (`check-core-pin-drift.py` will fail until they are); a ddp-sync restart removes the hand-run Tesseract (Iowa OCR and the Massachusetts scans first).
* **Rollback (Ramon's go in the prod session):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:227`, then `ddp-scrapers-db:154` and `ddp-scrapers-ca:117`; the nightlies return to v229.

Voatz off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
