# REQUEST (NOT A GO; Part 0 is read-only; every write part HOLDS for Ramon's own words at your session): move the shared openstates-core to `3999fc8e` on api-v3 (both copies), then the Mississippi and South Carolina TRIALS (OPEN-669, OPEN-1477; companions OPEN-1082, OPEN-1274). 2026-12-16, State Specific Handling session

**NOT A GO.** Part 0 only reads. Parts 1 and 2 change how production runs and need Ramon's own words at your session naming THIS note, the ddp-sync loader note of CAMS and LegBot upgrades (its own file on the ddp-sync notes branch), and the scrapers pair below. The Project Manager relays that Ramon answered "Approve the core update (Recommended)" for: (a) the two request notes, (b) the data service rebuilt and restarted on both copies and the data loader, (c) the Mac data service rebuilt (the PM), (d) the next scraper image v215 built by the PM, (e) trial runs that save nothing for Mississippi and South Carolina. **A relayed answer is context, not his go here.** NOT approved by that relay: anything beyond (a) to (e); the real Mississippi and South Carolina refreshes and the Michigan and US all-bills runs need their own goes. No host names, addresses, keys or database names are in this note.

## What I need from you
1. **Part 0 (read-only, now):** what core, api-v3 code commit and rollback image each api-v3 copy and the ddp-sync loader run today (full 40-character shas), anything in flight, the baselines (0e). Counts and shas only. **First search your own notes:** your `949f19e1` (api-v3 `2a5300cc` on core `f7d626db`, live) and `700a918` (ddp-sync live on core `f7d626db`) are the starting point I assume.
2. **Part 1 (api-v3 on the EC2 host at core `3999fc8e`) HOLDS** for Ramon's own words.
3. **Part 2 (the Mac api-v3) is the Project Manager's block** (the prod agent cannot see the Mac); I only name it here. Order: the Mac first as the cheaper rehearsal if Ramon agrees, else EC2 first; say which in his go.
4. **Part 3 (the ddp-sync loader rebuild at the same core) is CAMS and LegBot upgrades' note**, not mine. The trials in Part 4 use the loader core, so they wait for it.
5. **Part 4 (trials only, save nothing) HOLDS** until Parts 1 and 3 read back OK; the real refreshes are NOT in this request.
6. The scrapers image v215 is the Project Manager's build after the loader read-back; the pair is below.

## The exact code and the pair
* **Core:** `DDP_CORE_SHA=3999fc8e9a0bdef818da2098cccf1b5adef248f4` (DDP's openstates-core fork main, merge of #321). I checked on 12-16: `f7d626dbaec27cb840b03870cf6b3be569701eb0` is an ancestor of it, and the only changes since are core **#320** (Mississippi reader reads every `WordSection` div, `openstates/fulltext/ms.py`) and core **#321** (South Carolina decodes the HTML5-only entities `&QUOT;`, `&leq;`, `&GreaterEqual;`, `openstates/fulltext/sc.py`), each with its tests. **api-v3 does not call either reader at read time, so nothing api-v3 serves changes from this move;** it matters at the next archive or refresh.
* **Pair for image v215:** core `3999fc8e9a0bdef818da2098cccf1b5adef248f4` + scrapers `594e881a95237c84a85fcafce97051275a14ecb4` (scrapers main: `b932377d` plus #663 Michigan vote key and #664 US vote key, both verified merged and ancestors). A pair not named at the time = stop.
* **api-v3 code: core only.** Do not move either code checkout (no `git pull`, no `git checkout`): EC2 and the Mac stay on `2a5300cc1302d44991b24ec6456c76c382dd29de` (your `949f19e1` and the PM's read-back). On the Mac do NOT use `refresh-api-v3.sh` (it pulls); use the manual compose path.

## Part 0 (read-only; report each line)
* **0a. Core today:** `python3 check-core-pin-drift.py --image-core 3999fc8e9a0bdef818da2098cccf1b5adef248f4 --container <the EC2 api-v3 container> --sync-container ddp-sync-ddp-sync-1` (read only; expect DRIFT lines naming `f7d626db` for each container: that is today's result and exit 1).
* **0b. api-v3 code commit** on EC2 (`git rev-parse HEAD`, `git status --short` empty): expect `2a5300cc`.
* **0c. Rollback images:** the running api image id and every `ddp-openstates-api:pre-*` tag (keep them).
* **0d. In flight (names and phases only):** ddp-sync jobs running and closed in the last 12 minutes; any scrape, archive, load, recompute, `refresh-extraction`, `reextract`, people load.
* **0e. Baselines (counts only), same hour as the swap:** `/bills` totals for UT, FL, WA; `/ddp/bill-counts` total and session count; the `/ddp/enrollment` answer's byte count and md5 prefix (expect 200, 52 jurisdictions, booleans only); one Texas and one West Virginia bill with `?include=versions`: the count and each `version_stage`.

## Gates before every write (any failure = STOP, nothing changed)
G1 code is what I say it is (re-resolve the full core sha against the fork; the pair named); G2 nothing in flight that a restart cuts (0d again right before the swap; no ddp-sync job in the last 10 to 12 minutes and none due in the next 10 to 20); G3 **only Ramon's rule: never 05:00 to 07:00 UTC** (he removed the other gates); G4 a rollback point: `docker tag <the running api image> ddp-openstates-api:pre-api-v3-core-3999fc8e`; G5 baselines (0e) in the same hour.

## Part 1 (write; HOLDS): the EC2 api-v3 at `3999fc8e`
1. Gates. Tag the rollback (expected core `f7d626db`).
2. Code unchanged. `DDP_CORE_SHA=3999fc8e9a0bdef818da2098cccf1b5adef248f4 docker-compose -f <the EC2 rds compose file in deploy/> build api` (api only). Report exit, seconds, new image id, the core read from the built image. A failed import step leaves the running container untouched: report and STOP.
3. In-flight check; `up -d --no-deps --no-build api`; `healthz` 200; report the seconds the site was not answering (past swaps 4.6 to 9.1 s).
4. Drift check with `--image-core 3999fc8e9a0bdef818da2098cccf1b5adef248f4`: the api-v3 container must read `3999fc8e`; **before the loader rebuild the only acceptable mismatch is the ddp-sync loader line naming `f7d626db`**; after it: `OK: ... all run core 3999fc8e...`, exit 0. A DRIFT line naming an api-v3 container is a STOP.
5. Read-backs: healthz 200; **`/ddp/enrollment` 200 with 52 jurisdictions and booleans only** (your `949f19e1` check); 0 5xx in the api-v3 and broker web logs for 6 minutes; `/bills` totals, `/ddp/bill-counts`, the enrollment bytes and md5 prefix and the Texas and West Virginia control bills equal 0e.
6. Rollback (only on a failed gate): retag the `pre-` image as `:local`, `up -d --force-recreate --no-deps api`, healthz, report.

## Part 2 (the Mac; the Project Manager runs it): what the block is
Core only, code folder unchanged at `2a5300cc`: tag `ddp-openstates-api:pre-api-v3-core-3999fc8e`; `DDP_CORE_SHA=3999fc8e... docker-compose -f docker-compose.ddp.yml build api`; `up -d --force-recreate --no-deps api` (api only, never a bare `up -d`, never `sync-manifest.sh` unless the PM has re-checked it); then healthz, health status, `check-core-pin-drift.py --image-core 3999fc8e... --container ddp-openstates-api-1` (`OK: ... 1 api-v3 container(s) all run core 3999fc8e...`), "postgres untouched", 0 error lines after 6 minutes. The Mac copy is separate from the production data service.

## Part 4 (trials only; SAVE NOTHING; HOLDS until Parts 1 and 3 read back OK)
From the ddp-sync loader core **after** its rebuild to `3999fc8e` (report `DDP_CORE_COMMIT` and the file and line of the new reader in the core the process imported: `openstates/fulltext/ms.py` reading every `WordSection`, `openstates/fulltext/sc.py` decoding before the parse). Gates: only 05:00 to 07:00 UTC; one heavy run at a time; no Mississippi or South Carolina scrape or archive in flight (South Carolina's weekly start is Friday 12:00 UTC); Mississippi first, then South Carolina. Each is a dry run (`--dry-run`, no `--session`, no `-n`); **paste the exact line** `<st>: [DRY RUN] bills_with_stale_docs=N stale_docs=N diffs_would_change=N docs_skipped=N docs_refused=N`, start and end times, exit code. Then STOP: the real refresh of each needs my reply-verified after the line AND Ramon's own words.
* **Mississippi** (`os-text-extract refresh-extraction ms --dry-run`): **expect `stale_docs` at least 7** (the four known bills: HB 1677 x3, HB 4110 x2, SB 2587, SB 2611 as versions; **a floor, the true number is unknown**: other versions whose HTML has a `WordSection2` would also change; the Mac copy shows 502 of 6,516 Mississippi versions with HTML under 80% of the PDF, 495 of them amendment papers whose cause I did not check). `docs_skipped=0`, `docs_refused=0`. **A number far above a few dozen is information, not an error: report it and STOP; do not commit.** Also paste the stored length and the fresh length for those four bills if the tool prints them (else say it does not).
* **South Carolina** (`os-text-extract refresh-extraction sc --dry-run`): **expect `stale_docs` about 62 on about 62 bills**: 60 documents on 60 bills that hold a literal `&QUOT;` (216 occurrences; all "Filed" `/bills/<n>.htm` documents), plus the 2 bills with `&leq;` / `&GreaterEqual;`. Band 60 to 70; `docs_skipped=0`, `docs_refused=0`. Anything outside the band or any skipped or refused document = STOP.

## What I check on the Mac side afterwards
Part 1: nothing stored changes; I read the pin on the Mac copy only after the PM's block. Part 4: I verify each trial line against the Mac copy (counts of documents with `&QUOT;` and with `WordSection2`-shaped length gaps) and post a reply-verified note per state, as for Rhode Island, Massachusetts, West Virginia and Texas.

## What each part interrupts (plain words)
api-v3 restart: the website's reads of api-v3 fail for about 5 to 10 seconds per copy; nothing stored changes. The trials: no restart, no write.

## Not authorized
Any real refresh or re-extract (`--commit`) of Mississippi, South Carolina or any state; the Michigan or US all-bills runs; any scrape, archive, load, relabel, recompute, people load; any LegBot trigger; any broker restart or release; any manifest rollout; any other core sha; any api-v3 code change; any image build or ECS revision change by the prod agent (the PM builds and registers v215); Voatz (stays OFF); reading `.env` files or printing a secret.

## Hold
**Parts 1, 2 and 4 hold until a go note with Ramon's own words.** Part 0 may be done now.

Written by the State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
