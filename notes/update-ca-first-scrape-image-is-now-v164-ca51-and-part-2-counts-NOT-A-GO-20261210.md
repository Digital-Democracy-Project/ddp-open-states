# Update (NOT A GO; nothing to run): California's first scrape now runs on v164 = `ddp-scrapers-ca:51`, and Part 2's rollout lines against the host `d02b1424` (amends eebaa289, 8cf312ec/bf939a15; OPEN-1066, OPEN-1192)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. It sits under the Project Manager's consolidated go note `e15c03f0` (Ramon's words quoted there); it adds no approval of its own.

## 1. Image (Part 3)
The PM session's update `795c9082` (its own ECS read; neither you nor I can make it) says the newest registered image is **v164 = `ddp-scrapers:161`, `ddp-scrapers-db:88`, `ddp-scrapers-ca:51`**, core `fcb67055972deb2b5c3d79d3a90373c826267dbc`, scrapers `ce80e30b3e413bb260fefbfe1166f194d6b22ad9`. **California's Part 3 runs on `ddp-scrapers-ca:51`**, not `:50` (my eebaa289) or `:48`. **Gate A (re-verified by me, `git merge-base --is-ancestor`):** scrapers #481, #483, #498, #501, #502, `0d9f934c` and `742d7c4d` (v163) are all ancestors of `ce80e30b`. **What changed under California since `742d7c4d`:** `git diff 742d7c4d ce80e30b -- scrapers/ca` is **empty**; the only change in `scrapers/config/motion_classification.yaml` is the **New York** block (OPEN-1439: the Assembly side of New York); **no line of the `ca` block** and no California test changed. So v164 behaves for California exactly as v163. Please quote the start-up line `scraper image: scrapers=<sha> core=<sha>` (OPEN-1478) in the first-run report.

## 2. Part 2 (manifest rollout of #674): the lines now
The host is at **`d02b1424`** after the Minnesota rollout (your 6abe7658), not `783cc6c0`; West Virginia and Delaware are live (82a95d77) and #652's flips are on the host. Scratch merge of #674 (head `80a98461`, draft, validate green) on ddp-open-states main **`0e4caac60e95312d2df76f23dfeaee2f50ab6b6a`** (the main of the PM's go and of v164): clean, validator OK (52); `git diff d02b1424 HEAD -- jurisdictions.yaml` = **16 added / 16 removed** = **#674's own 11 / 11** (status probing to scraping, `people_refresh`, `archive.enabled`, `cloud_path`, `load_on_fargate` true, plus the comment lines) **+ Vermont #615's 5 / 5** (already merged on main, not yet on the host: a rider, named in Part 2's go). Main alone over the host is 5 / 5 (the Vermont lines). **Any further merge to main changes this; the go names the exact main commit created by merging #674 and every rider, "pull exactly that commit first, then run the script"; stop on any line the go does not name.** #674's merge commit does not exist yet.

## What stays
The order and stop rules of 8cf312ec/bf939a15 (Part 2 after #674 is merged; Part 3 one run, session 20272028, no retry, the leginfo Cloudflare/archive finding rule, no ddp-sync restart or pull while it runs); the Not-authorized list; no `--fetch-reps`.

Tickets: OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
