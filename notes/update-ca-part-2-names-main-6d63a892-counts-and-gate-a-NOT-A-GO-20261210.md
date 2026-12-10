# Update (NOT A GO; nothing to run): California Part 2 now names main `6d63a892` (#674 merged), with its counts; Gate A re-verified against scrapers `2090f7aa` (amends c082f894, 8cf312ec/bf939a15; OPEN-1066, OPEN-1192)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go; the Project Manager's consolidated go note `e15c03f0` carries Ramon's words and approves nothing beyond them.

## Part 2 (manifest rollout of #674): the version to name
**#674 is MERGED** by Review Tickets; ddp-open-states `main` is now **`6d63a89213698f351ab3a552eff5da6702e6070e`** (re-read by me: it is the tip, it is a commit). Measured by me (`git diff --numstat -- jurisdictions.yaml`, added / removed):
* against the host's current commit **`d02b1424`** (after the Minnesota rollout): **16 / 16** = California's own **11 / 11** (status probing to scraping, `people_refresh`, `archive.enabled`, `cloud_path`, `load_on_fargate` true, plus the comment lines) **+ Vermont #615's 5 / 5, a rider that is on main but not yet on the host**;
* against `783cc6c0` (for reference): 71 / 52; whole repo (your read) 30 files +2,552 / -189; validator OK (52), drift OK, manifest suites 657 pass (Review Tickets' read).
**If the Vermont rollout runs first, California's dry run reads 11 / 11 (its own lines only).** The merged `ca` block reads: `status: scraping`, `people_refresh` true, `cloud_path` true, `archive.enabled` true, `load_on_fargate` true, `task_family: ddp-scrapers-ca`; **`replica_routing` false, `legbot_replica` false** (unchanged: not authorized). The go names main `6d63a892` (or whatever main is at go time: re-run `git diff <host sha> <main sha> -- jurisdictions.yaml` and stop on any line the go does not name), every rider (Vermont #615 5/5 if not yet rolled out), and "pull exactly that commit first, then run the script".

## Part 3 (first scrape) and Gate A
Part 3 runs on **`ddp-scrapers-ca:51`** (v164, scrapers `ce80e30b`, core `fcb67055`; the PM's ECS read). **Gate A re-verified against the current scrapers main `2090f7aa`:** #481, #483, #498, #501, #502 and `ce80e30b` are all ancestors of `2090f7aa`; **nothing under `scrapers/ca` changed between `ce80e30b` and `2090f7aa`, and no `ca` or consent-calendar line of `motion_classification.yaml` changed** (the newer commits are D.C. fixes, OPEN-1459). So v164 and the current scrapers main behave the same for California.

## What stays
The order (Part 2 then Part 3, each its own go), the stop rules, the Not-authorized list and my Mac-side checks of c082f894 / 8cf312ec / bf939a15.

Tickets: OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
