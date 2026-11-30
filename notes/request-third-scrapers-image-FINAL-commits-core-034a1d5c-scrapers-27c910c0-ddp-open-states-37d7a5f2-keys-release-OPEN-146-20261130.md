# REQUEST (NOT A GO): the FINAL commits for the THIRD scrapers image (after v106), what is inside, what is not, the keys release in the same run, the ddp-sync and api-v3 rebuilds, the manifest rollout order and the rollback. Follow-up to `93c8d4b` and `fee6438`. 2026-11-30 (Mac side, Onboard New States)

This is a request, not a go, and I am not quoting one. Where this note names a commit, **this note wins** over the older image notes. Building and registering the image is Ramon's own one command on the Mac (`deploy-scrapers-image.sh`, RUNBOOK "Deploying a Fargate image change"); you never build it. Each production step below runs only under a go from Ramon in your session that names it and names these commits. **The Mac must be idle for the build** (the overnight policy-matching run uses the same machine: Ramon decides the time).

## What I need from you
**Nothing now.** Keep this with `a9f2eed` (Part 0 before, Part 2 after, canary, "Not authorized") and `93c8d4b` (Part 2 shape). When Ramon's go names this note, the asks are those of `93c8d4b`: Part 0 read-only baselines first (live revisions, in-flight tasks, the canary state and Washington baselines of `bfa29aa`), then after his tag/revisions Part 2 read-only, and say which image the first launched tasks used.

## The FINAL commits (all re-read by me from the remotes at 04:13 UTC, `git rev-parse origin/main`)
| Repo | Commit (40 chars) | Meaning |
|---|---|---|
| openstates-core (DDP `main`) | **`034a1d5c235d195d55bf20c5b859da991339daf2`** | the #216 merge; 3 merges since v106's core `2d58e83e…`: #215, #217, #216 |
| openstates-scrapers (DDP `main`) | **`27c910c070d5a44328bc77c7c33c135c891fb4bf`** | the #363 merge; 10 merges since v106's scrapers `867e2669…`: #356 #358 #359 #364 #365 #366 #357 #360 #361 #363 |
| ddp-open-states `main` | **`37d7a5f29b2dccbe1dc6ee1e2433e8f1ea2e008e`** | the #546 merge; 5 merges since v106's `0c47d04c…`: #540 #544 #545 #547 #546 |
| api-v3 `main` | `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` | unchanged |
| ddp-sync `main` | `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` | unchanged (SYNC-213/215/214; none verified live) |
The build clones **core and scrapers `main` at the moment it runs**: anything that merges before Ramon runs the script ships. The script prints the core commit it recorded (must equal `034a1d5c…`); it does not print the scrapers commit: I prove it on the Mac by comparing `/opt/openstates-scrapers` with `git diff --stat --diff-filter=d 27c910c070d5a44328bc77c7c33c135c891fb4bf` (the direct comparison, not a `--before=<time>` shortcut). If any commit above moves before the build, I name the new final commits here first.

## What is inside since v106 (merge titles and tickets; read by me, not re-diffed)
| Area | PR and what changes | Touches a LIVE state? |
|---|---|---|
| **Session types** (scrapers, metadata only) | #356 Delaware (OPEN-1058), #357 Arkansas Fiscal Sessions primary (OPEN-1057), #358 Texas (OPEN-1061), #359 Wisconsin (OPEN-1062), #360 Illinois 100th GA label (OPEN-1064), #361 Tennessee (OPEN-1067), #363 Colorado 2020B special (OPEN-1065), #364 New York (OPEN-1088) | No (none is in the manifest) |
| **Arizona** | scrapers #365 (OPEN-1092): a standing committee's DPA / DPA/SE is committee-passage; core #216 (OPEN-1094) the Arizona change-marker cleaner; ddp-open-states #546 the Arizona manifest value (`quality.diff_cleaner`) | **Yes: Arizona (live)**; stored data changes only after a rescrape / relabel / recompute (separate steps) |
| **Utah** | scrapers #366 (OPEN-1090) failed-vote fix; core #215 (OPEN-1091) the Dynamic Fiscal Note | **Yes: Utah (live)** |
| **New Mexico** | core #217 (OPEN-1106) the NM diff cleaner; ddp-open-states #547 the NM manifest value | **Yes: New Mexico (live)** |
| **Tools** | ddp-open-states #544 (OPEN-1093) the govbot vote reader; **#545 (OPEN-1096) `--save-bill-pages FILE`** (cap 60, 2 s, same-host rule); #540 docs (Colorado in the strike-reader list) | n/a |
**Not in the image (open, not merged):** core **#211** (Oregon bold markers), **#212** (Colorado struck-text reader), **#213** (Oregon Enrolled cleaner), all gated by AGENTS-292; ddp-open-states **#541** (Oregon diff cleaner, HOLD until core #211) and **#543** (draft New York manifest entry); scrapers **#362** (West Virginia motion rules). **No migration or setting is in the image.** Core `main` already carries v106's Vermont html fix (#214).
**Effect on live states:** only Arizona, Utah and New Mexico (above) are touched; none is measured by me; the cleaners change stored comparisons only after their recompute (a production step on its own go, dry run first, **never for a state it does not cover**).

## The keys release, in the same run (a task-definition change)
New York and DC (Indiana later, key pending) as `secrets` entries on the `ddp-scrapers` family, from the shared `ddp-sync/credentials` secret (Ramon's decision, OPEN-880 comment 25455): `COLLECTION_PLAIN_TO_SECRET=NEW_YORK_API_KEY,DC_API_KEY` with `TASK_NEW_YORK_API_KEY_SECRET_ARN='<secret ARN>:<NY json key>::'` and `TASK_DC_API_KEY_SECRET_ARN='<secret ARN>:<DC json key>::'` (exact stored json key names from Ramon; no ARN or key name is written in any ticket or note). **Order, all Ramon's:** (1) names check, read-only; (2) the grant: the scraper execution role gets READ on the whole secret **before** the release (without it every collection task fails to start); (3) the grant check must print `allowed`; (4) the release. **Your read-only ask after:** the new `ddp-scrapers` revision lists `NEW_YORK_API_KEY` and `DC_API_KEY` among its `secrets` NAMES (never values), and the first tasks launched start. Detail: OPEN-1070 comment 25452. If the keys are not ready, the image is released without them and the keys go in a later run.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:<new>` and `... --task-definition ddp-scrapers-db:<new>`; the previous latest, **`ddp-scrapers:108` and `ddp-scrapers-db:35`** (v106), become latest again. You report and wait; you never roll back on your own.

## ddp-sync and api-v3 rebuilds (each its own go, after the image)
* **ddp-sync on EC2:** `DDP_CORE_SHA=034a1d5c235d195d55bf20c5b859da991339daf2` and `DDP_SCRAPERS_SHA=27c910c070d5a44328bc77c7c33c135c891fb4bf` (the image's, SYNC-188) in ONE rebuild, carrying ddp-sync `main` `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` (SYNC-213/215/214); **SYNC-214 live before the Oregon core reader**. Needed before the first load of a state that imports in ddp-sync's own container (Kansas, South Dakota, Ohio, South Carolina) and before the New Mexico / Arizona cleaner values act on a load. **Not verified:** what ddp-sync runs today (say it).
* **api-v3, both copies, on core `034a1d5c`:** EC2 by you; the Mac by Ramon (`SCRAPERS_IMAGE_CORE=034a1d5c235d195d55bf20c5b859da991339daf2 ./refresh-api-v3.sh`; it pulls api-v3 `main` `66bde0cc…`). The core pin drift check fails until both are done (the script says so).

## Manifest rollout order (separate go)
**"Pull first, then the script"** (OPEN-532: the script validates the incoming manifest with the host's current validator; OPEN-1053 removed `legbot_send_abstract`). **The NM and AZ `quality.diff_cleaner` values (#547, #546) need the image carrying core `034a1d5c` on the hosts FIRST** (the image, the ddp-sync rebuild and both api-v3 copies), or the manifest names a cleaner the running code does not know. Then the recompute for each state on its own go (dry run first).

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive, relabel or recompute; a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker; any rollback.

## What I did not verify
That nothing else merges before the build; the merged `main` test results (each builder ran its own suite); the PRs' contents beyond titles and tickets; what ddp-sync and the EC2 api-v3 run today; that the Mac is idle when Ramon starts the build.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
