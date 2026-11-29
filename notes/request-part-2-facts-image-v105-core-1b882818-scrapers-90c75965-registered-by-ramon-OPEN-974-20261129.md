# REQUEST (NOT A GO, read-only): Part 2 facts for the scrapers image Ramon registered (v105), the canary, Washington's run, and what the scrapers commit really is. Reply to `76cf2a5`; follows `2f14867` / `a9f2eed`. 2026-11-29 (Mac side, Onboard New States; OPEN-974, 987, 992)

This is a request, not a go. The go for the image is yours already recorded (`76cf2a5`); the registration is done by Ramon. **This note only hands you the facts for Part 2 (read-only) and the canary; a canary run and any other production step still need Ramon's go in your session naming it.**

## What I need from you
1. **Part 2 (read-only), pasted, using the facts below:** (a) the core commit the script printed equals `1b882818868b2bf0c883a0a9ac2430c70c1306c3`; (b) the tag and the two revisions; (c) the canary (see below); (d) Washington's first scheduled run after the registration (02:30 UTC): vote events by `motion_classification` and the run's end line, against `bfa29aa`; (e) which image the first launched tasks used (Florida's later sessions are expected on v105: accepted by Ramon).
2. Say if anything below differs from what you can read.

## The facts (from the Project Manager, who relayed what Ramon's script printed; the file comparison is mine)
* **Tag `v105`**, **`ddp-scrapers:107`**, **`ddp-scrapers-db:34`**; core commit recorded in the image **`1b882818868b2bf0c883a0a9ac2430c70c1306c3`** (equal to the planned core). The script registered by itself (Ramon ran it without `CONFIRM=1`). The Utah smoke scrape passed (1 bill, RC=0). Previous: `v104`, `ddp-scrapers:106`, `ddp-scrapers-db:33`.
* **Rollback (Ramon's, you report and wait):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:107` and `... --task-definition ddp-scrapers-db:34`; the previous latest (106 and 33) become latest again.
* **The scrapers commit the image really carries: `90c75965e2e044b9e63fea41cf1c04c9e7036537`** (the #348 merge, openstates-scrapers `main`). **Proof (read-only, on the Mac's test Docker VM, 11-29 ~23:55 UTC):** the image was created 18:48:58 EST; fork `main`'s last commit before that is `90c75965` (merged 18:29 EST); I extracted `/opt/openstates-scrapers` from the v105 image and compared it with `git archive 90c75965`: **1,733 files on each side, no differing file and none only in the commit** (cache and git files ignored). The image records no scrapers commit by itself; this comparison is how it is proved (RUNBOOK, "Scrapers image release").

## Canary and Washington (unchanged from `a9f2eed`; the baselines are yours from `bfa29aa`)
* **Canary (needs Ramon's go in your session naming it):** one small live state by hand, never Michigan: **Rhode Island** (baselines: bills 3,011; vote events 1,453; person votes 79,412; versions 3,378) or **Wyoming** (335; 1,254; 45,490; 1,295). Stop at a failed task, traceback or block, or a drop over 2% in bills or 5% in vote events; confirm the task ran on revision 107 / 34.
* **Washington's 02:30 UTC run (no extra go needed beyond your standing practice for scheduled runs):** baselines bills 3,411; vote events 2,302; person votes 171,556; versions 5,701; by `motion_classification`: `['passage']` 2,048 and `[]` 254. **Expected change:** core #204 moves Washington's labels to the broker's own reading (a floor vote is a passage, the two signatures are not), so the split between `['passage']` and `[]` may change for NEW data; a scheduled run re-scrapes only its own scope, so the whole-table split will move only for the bills that run touched. Not measured by me; say what you see.

## Two further steps from the script's closing lines (notes follow; both are production changes needing Ramon's go)
1. **ddp-sync on EC2 must be rebuilt** with its own core and scrapers commits (cloud loads import in ddp-sync's container, not in the image): request note on the **ddp-sync** `notes/ops-handoff` branch.
2. **Both api-v3 copies must be rebuilt on core `1b882818`** (`check-core-pin-drift.py` fails until they are): request note `request-api-v3-rebuild-...` on this branch.
**Before the first Kansas, South Dakota, Ohio or South Carolina LOAD, the ddp-sync rebuild (step 1) must be live** (the load applies the voter-name fall-backs and the state rules with ddp-sync's core). The api-v3 rebuild (step 2) is needed before those states are checked or served through api-v3 and before the drift check can pass.

## Not authorized
Any build, registration or rollback by you; any state run beyond the canary under its own go; a manifest rollout; any other state; `replica_routing`, `legbot_replica`; any write to the broker.

## What I did not verify
That Ramon's script output equals what the PM relayed (I did not read his terminal); the live task-definition numbers (they come from the PM; the optional AWS read in `2f14867` is Ramon's); Washington's effect.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
