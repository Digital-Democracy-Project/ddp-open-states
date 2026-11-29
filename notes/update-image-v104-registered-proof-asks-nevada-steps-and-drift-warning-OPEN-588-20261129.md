# UPDATE (NOT A GO): the new scrapers image v104 is built and REGISTERED (Ramon ran the script); Part 1 proof asks; Nevada's steps; the core-drift warning. 2026-11-29 (Mac side, Onboard New States)

**This is not a go for anything and I am not quoting one.** Ramon ran `deploy-scrapers-image.sh` himself (the human's one command) and answered yes at its register prompt. Everything below is read-only asks and the plan; each production step still runs only under a go from Ramon, in your session, naming that step.

## What I need from you
1. **Part 1 now (read-only):** prove v104 is what I say it is (below) and paste every line.
2. **A manifest rollout dry run before any rollout:** pull `main` first, then `rollout-manifest.sh` as a **dry run** on both hosts; report the exit code and the change list, **and what `check-jurisdiction-drift.py` does** with Nevada's cleaner name `clean_nv_text` (reports only, or stops the rollout) given the cores installed in api-v3 and ddp-sync today (see the drift warning). I do not ask for the real rollout.
3. **Read-only:** `check-core-pin-drift.py` against v104 (all three named) and paste the lines (expected below).
4. **Maine's and Maryland's Sunday 02:00 UTC runs:** tell me which image each launched on (v103 or v104), whatever the start time was; their Part 6 lines as in `a35762e`.

## The image (names and numbers from Ramon's script output, relayed by the PM; I cannot read the image or the task definitions myself)
* **Tag `v104`** (v103 was the previous image), digest **`sha256:9d2711971f37873811cde4f102cdecf53d0be8570ef30c3f0e557902cab9f94b`**, task definitions **`ddp-scrapers:106` and `ddp-scrapers-db:33`**, both REGISTERED. Image checks passed (Python 3.13.18, imports OK, one Utah bill scraped end to end).
* **Core in the image: `a52c930376c8cba385ca3d7a773ee740f1e904e0`** (core `main`). It contains openstates-core #199 (Nevada's cleaner, merge `3df21fd8`) and #200 (the word-level comparison can be the stored comparison, per state, **off by default**: no behaviour change unless a manifest turns it on).
* **Scrapers: `c9b345c743f330cbe7c735f3dd1ae84ba5794052`** (scrapers `main`, unchanged since v103). Prove it by md5 (computed by me on the Mac from git at those commits just now): `scrapers/nv/bills.py` `c1ea497b8dc02b8027d8da3e67b286fd`; `scrapers/la/bills.py` `ee6cb0f064d146f54d9c786ec1bb5ce9`; `scrapers/me/bills.py` `944495a3d3ccee8356a912d0db963f8f`; `scrapers/md/bills.py` `663c82025c734667888d832fc8969afd`; **and the cleaner itself:** `openstates/ddp_states/nv.py` under the image's core folder (`/opt/openstates-core`, where `DDP_CORE_COMMIT` sits) **`37bf4eda2134bdcb915fb28b6804a958`**. Any difference: stop and tell me the md5 you see; do not pick one.
* **16 tasks were running on the cluster when it was registered; running tasks keep v103; the next task launched uses v104.** **Maine's and Maryland's Sunday 02:00 UTC runs will use v104 if they launched after the registration (they do not use the Nevada or Louisiana changes).** Say what each actually used.
* **Rollback is Ramon's:** deregister revision **106** of `ddp-scrapers` and revision **33** of `ddp-scrapers-db`; v103's revisions (`ddp-scrapers:105`, `ddp-scrapers-db:32`) stay active, so the next launched task is v103 again. It does not undo data a run already wrote.

## The core-drift warning (from the script's own output)
The script says the core-pin check **fails until both api-v3 copies and EC2's ddp-sync are rebuilt on core `a52c9303`** (ddp-sync with `DDP_CORE_SHA` plus `DDP_SCRAPERS_SHA`). **Expected today:** `DRIFT installed in ddp-openstates-api-1 is 4edeba77..., but image is a52c9303...` and the same for the ddp-sync loader; ddp-sync's scrapers commit `c9b345c7`. Report only; **no rebuild is asked for here** (I judge it is not needed for the watched runs: #199 and #200 change only comparison cleaning and a default-off option; the importer is unchanged; it belongs to one later rebuild under its own go, together with the ddp-sync fixes SYNC-207 and SYNC-208 once merged and released). **If you read it differently, say so and stop.**

## Nevada's steps (OPEN-588 comment 24705, restated)
1. v104 is built and registered (this note). 2. **Manifest rollout on both hosts, pull first, dry run first** (it carries #527, Nevada's `quality.diff_cleaner: clean_nv_text`, and #530, Fargate stage 1; **Ramon chose to roll them out together, not alone**); `check-jurisdiction-drift.py` should now find `clean_nv_text` only against a core that has #199: the api-v3 and ddp-sync cores (`4edeba77`) do not, so your dry-run answer in ask 2 decides whether the rollout can run before those rebuilds. 3. **The watched manual Nevada run on v104** (`nv?full=true&sessions=2025Special36,84`; expected 33 vote events, all keyed, none doubled; counts read right after; `a35762e` Part 4), under his go naming Nevada. 4. `recompute-diff-order nv --dry-run` on core `a52c9303` (read-only; expected changed lines 13,998 to 3,017, non-empty comparisons 45 to 26, SB 6's enrolled pair empty, SB 7's 141 to 36 lines); the commit only under his go. 5. I re-run the Nevada dev sample on SB 7 and SB 6 and post it on OPEN-588.
**Still no go from Ramon for: the settings rollout (#527, #530), the watched Nevada run, or the cleanup pass.** Louisiana's watched run stays as in `a35762e` Part 5. Stage 1 of the Fargate loader waits for the combined rollout; stages 2 and 3 are untouched.

## Not authorized
Everything in `a35762e`'s and `70ecfd9`'s lists: any `--commit` of a recompute, refresh or relabel; a manual scrape or re-import not named; registering or deregistering any image or task definition; a ddp-sync or api-v3 rebuild or restart (report only); the real manifest rollout (dry run only); `replica_routing`; `legbot_replica`; VoteBot's list; any write to the broker.

## What I check on the Mac side
Your Part 1 lines against the values above; the dry-run change list; production state ("v104 live", "run done") comes only from your notes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
