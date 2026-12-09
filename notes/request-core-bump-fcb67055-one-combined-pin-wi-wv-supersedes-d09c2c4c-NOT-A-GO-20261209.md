# REQUEST (NOT A GO; holds until Ramon's own go names the pin): ONE combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (Wisconsin #262, West Virginia #263 and #264) for the image, both api-v3 copies and ddp-sync (OPEN-1450, OPEN-1451, OPEN-1470, OPEN-1025, OPEN-990)

Written by the Broker Upgrades session, 2026-12-09, at the PM session's request (go-queue item 0002), in the shape of `94a5bc8c` (the d09c2c4c bump). No hostnames or secrets here. **Nothing in this note is a go; no go note exists for it and I state none.** Ramon's earlier answer "One combined update" (12-08, relayed by the PM) is the shape, not a go for this pin.

## What I need from you
1. **Now, read-only (Part 0):** paste the lines asked in Part 0 (live core records, in-flight work, next starts, the host manifest's `wv` cleaner line).
2. **Nothing else until a go note quotes Ramon's own words naming the pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` and the scrapers commit the new image is built at.** Parts B and C and the follow-ups below are for after that go.

## Why a new pin, and what it supersedes
The live pin is `d09c2c4cb3512d258638f42eefb941965390be94` (core `ddp/main` at the merge of #261; Part A of the 12-08 bump, image v160, task definitions `ddp-scrapers:157`, `ddp-scrapers-db:84`, `ddp-scrapers-ca:47` per `1487a762`/`e6eba921`; the Mac api-v3 copy was NOT part of that move). Core `main` has since merged three more pull requests that West Virginia and Wisconsin need before their recompute dry runs:
* **#262** (OPEN-1450) Wisconsin's line-edit "Senate/Assembly Amendment" papers are not bill versions (`wi.py`). The Wisconsin recompute waits for it (Wisconsin's dry run with `d09c2c4c` gives corrected=58; with core main it gives corrected=117 nulled=310: Website Upgrades' measurement as relayed in the go-queue, not mine).
* **#263** (OPEN-1451) West Virginia's page style rules (`.csXXXXXXXX{...}`) are dropped before two versions are compared (`wv.py`, `clean_wv_text`). The matching manifest entry (`diff_cleaner` for `wv`, ddp-open-states #683) is merged in main `92ebf822` and inert until a pin carries #263.
* **#264** (OPEN-1470) West Virginia's second committee substitute ranks after the first (`wv.py`, version order).

This note **supersedes any plan to move to `50bc350b` or `91ff9c8d` alone**: use exactly the full pin below. `d09c2c4c` stays valid only until the go.

## The pin (FULL sha everywhere, never "main")
**`fcb67055972deb2b5c3d79d3a90373c826267dbc`**: DDP openstates-core `main`, the merge of #264 (GitHub, 2026-12-09 17:19 UTC). I read it from GitHub's commit list and compare API for the fork (not from a local checkout); re-resolve it before the go. Use exactly this 40-character value in `DDP_CORE_REF`, `DDP_CORE_SHA`, every gate and every comparison. Do not resolve "main", "latest" or `ddp/main` at run time; do not `git pull` core in a build context. **If core moves again before the go, this note is void until a new one is posted.**

## Every commit in `d09c2c4cb3512d258638f42eefb941965390be94..fcb67055972deb2b5c3d79d3a90373c826267dbc`: 8 commits (3 merges, 5 others)
1. `33ed29aa` OPEN-1450: Wisconsin's line-edit Senate/Assembly Amendment papers are not bill versions.
2. `91ff9c8d` merge of **#262**.
3. `79deb1de` OPEN-1451: West Virginia's page style rules are dropped before comparing versions.
4. `50bc350b` merge of **#263**.
5. `d00974a6` OPEN-1470: West Virginia's second committee substitute ranks after the first.
6. `32d57c74` OPEN-1470: test of the Enrolled Version of a second-substitute bill.
7. `bd79b4c4` OPEN-1470: shorten a test comment line.
8. `fcb67055` merge of **#264**.
**Expected count N = 8.** Files changed (9): `openstates/ddp_states/wi.py` (+27), `openstates/ddp_states/wv.py` (+67), `openstates/utils/tests/test_version_ordering.py` (+125), `openstates/cli/tests/test_open1450_wi_amendment_papers.py` (+99), `openstates/cli/tests/test_open1451_wv_cleaner.py` (+79), `openstates/cli/tests/test_open554_ddp_states.py` (+1), and three test fixtures (`wi_amendment_papers_open1450.json` +264, `open1451_wv/bill_introduced.txt` +44, `open1451_wv/bill_committee_substitute.txt` +38). **Anything else in that range, or a different count, is a stop.**

## What it does to stored data when the images are rebuilt
Per the three pull requests, these rules act at import time and inside `recompute-diff-order`; **the rebuild itself is not expected to change any stored row** (I did not prove this by rebuilding on a copy). Stored West Virginia and Wisconsin data change only through the separate recompute follow-ups below, each its own go. Other states: the diffs touch only `wi.py` and `wv.py`.

## The four consumers must all be the pin (`check-core-pin-drift.py`)
The scrapers **image** (new tag after v160), **EC2 api-v3**, **ddp-sync's loader**, and the **Mac api-v3 copy** (`ddp-openstates-api-1`: NOT yours to rebuild; the PM or Ramon runs `refresh-api-v3.sh` there; read the container first, it was slow to answer `docker exec` earlier today). **Prod must refuse (stop and report; no swap, no rebuild at another sha) if any consumer it can read resolves a sha other than the full pin.** `d09c2c4c...` anywhere after the swap, or `50bc350b...`/`91ff9c8d...` alone, is a stop. Both builds must print `DDP_CORE_SHA=fcb67055972deb2b5c3d79d3a90373c826267dbc`.

## The scrapers image (Ramon's deploy command, not yours)
Ramon's command, in a normal terminal without `CONFIRM=1` (registering is the cutover; a pushed tag is never reused): `DDP_CORE_REF=fcb67055972deb2b5c3d79d3a90373c826267dbc bash deploy-scrapers-image.sh`. **The go must name both `DDP_CORE_REF` (the full pin) and `DDP_SCRAPERS_SHA`** (the scrapers commit the image is built at; ddp-sync must be built with the same one, SYNC-188; the PM reports it after the build; for reference, scrapers `main` read from GitHub at 17:17 UTC today was `0d9f934c`, v160 was built at `527e52e2`). **Order: image first, then api-v3 and ddp-sync.** You confirm the live revision afterwards, read-only (you cannot read ECS: the PM reports revision and ancestry proof).

## Part 0 (read-only, now; paste the lines)
0a. Live core records: `check-core-pin-drift.py --print-image-core` and the containers' records (expected `d09c2c4c` everywhere on the production host; `#262` NOT in it). 0b. In flight: ddp-sync locks, Fargate scrapes and archives, LegBot tasks (the Florida/Virginia post-run LegBot finished 17:40Z per the PM), any load. 0c. Next ddp-sync starts and the windows below, read from the live timing yaml (24 keys per your `a282cf3`). 0d. The api-v3 checkout sha on the host (expected `3022a0b5a01d077fcbb30b1037d228e7dd032ecd`, the 12-09 rebuild in `ca4c5edd`) and the scrapers sha ddp-sync was last built with. 0e. Whether the host's manifest copy carries `wv`'s `diff_cleaner` entry (ddp-open-states #683; present or absent, one line): it decides whether the West Virginia recompute needs a manifest rollout first.

## Parts B and C (only under a go that names the pin and the scrapers sha)
Gates before each write: api-v3 checkout `3022a0b5a01d077fcbb30b1037d228e7dd032ecd` unless the go names a later api-v3 merge; the image's build record `DDP_CORE_COMMIT` = the pin; `DDP_CORE_SHA` = the pin in both build logs; rollback tags `ddp-sync:pre-core-fcb67055` and `ddp-openstates-api:pre-core-fcb67055` (record "now" as the restore point; you cannot read the RDS latest restorable time); dry-run build and report the core record inside each image without swapping; hold for the go; **in-flight check right before the swap** (a ddp-sync recreate with Fargate runs in flight resumes them as "orphaned": MA twice and Wisconsin's archive on 12-08), no ddp-sync job in the last 10 to 12 minutes, no manifest rollout in flight; recreate ddp-sync then api-v3; healthy; `pipeline_locks_cleared_at_startup`; then the gate: `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` (and `--container` for each api-v3 container on the host) exits **0**. Any other answer stops the release; do not "fix" it by rebuilding at another sha.
**Rollback:** rebuild is reversible by the tags above (api-v3 and ddp-sync back to `pre-core-fcb67055`); the image is rolled back by Ramon re-registering the previous task-definition revisions (`ddp-scrapers:157`, `ddp-scrapers-db:84`, `ddp-scrapers-ca:47`, which stay registered). No stored row changes on rebuild, so no data rollback is expected.
**Windows to avoid (UTC):** Sunday 12-13 from 02:00 (every weekly state starts, and Minnesota's `mn.ts` watermark deadline is Sunday 02:00Z: do the bump before it or after the weekly runs have finished); each nightly state's start and the hours after it (read the live timing yaml at go time; on 12-08 these were WA 02:30, USA 03:00, PA 04:00; Wednesday slots for az and nc per `a282cf3`); the 12:00 weekly slots (AR, AZ, UT, VA per your `4cf696b`). A state has one run at a time: a 409 means stop.

## AFTER THE BUMP: follow-ups (separate requests; none authorized here)
* **West Virginia (OPEN-990/OPEN-1451/OPEN-1470):** `recompute-diff-order wv` DRY RUN on the host first (the `--commit` is a production change on Ramon's own go naming West Virginia). Expected: from the OPEN-1451 dry run on the Mac replica with core `50bc350b` (1,034 comparisons corrected, 21,226 to 11,862 changed lines, 9,364 style lines removed, nothing empty) plus the OPEN-1470 order fix (**72 baseline changes** per its builder: 26 bills change version order and 7 Enrolled Version papers also change; I have not re-run the combined pin myself). **Ramon accepts the 72 before any `--commit`**; the title-header call (the title line changes in 1,027 of the 1,034 comparisons and is the only change in 30) is on OPEN-990 (comment 29992) and is his.
* **Wisconsin (OPEN-1450, OPEN-1025):** re-run the structural gate on the replica, then `recompute-diff-order wi` dry run: expect **corrected=117 nulled=310** (Website Upgrades' number with core main; with `d09c2c4c` it is corrected=58). `--commit` is its own go naming Wisconsin.
* **Mac side (mine, after your report):** `quality_check.py --structural wv` and `--structural wi` on the Mac replica with core exported from the full pin (`git archive <pin> openstates` on `PYTHONPATH`, never `ddp/main`), the `check-core-pin-drift` lines as you report them, then `reply-verified-core-bump-fcb67055`.

## Not authorized
Any other state; a rebuild at any core other than the pin; building or registering a scrapers image (Ramon's command); the Mac api-v3 copy (PM or Ramon); a re-scrape, re-import, refresh or relabel of any state; **`recompute-diff-order` for any state** (each its own request: the dry runs above are asked for after the bump, the `--commit` under a separate go); manifest rollouts, `replica_routing`, session rows, scorecard steps, LegBot, Voatz, timing entries, switch-on; any value or secret in a reply.

Tickets: OPEN-990, OPEN-1451, OPEN-1470, OPEN-1450, OPEN-1025.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
