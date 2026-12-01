# REQUEST (not a go; written so Ramon's word can be ONE step): the core-fix pin cycle: next scrapers image on core `1a9c2728`, then api-v3 on both hosts and ddp-sync on EC2 at the same core. 2026-12-01 (Mac side, Onboard New States; OPEN-146, OPEN-1128, OPEN-1171, OPEN-1173, OPEN-1080, OPEN-1139, SYNC-188, SYNC-180)

Not a go, and I am not quoting one. It lists the steps in the order the RUNBOOK gives ("scrapers image first, then any stored recompute, then the api-v3 rebuild on both hosts and the ddp-sync rebuild on EC2, each at the new image's core"). Each part names who runs it; the parts after Part 1 hold until a go note names them (the ddp-sync rebuild is already pre-approved to 12-08, per `bbdee9c`, at the scrapers commit named in my note `8fd722f`).

## Why
Core fixes merged after v115's core (`034a1d5c`) are in no image: **#219** (Texas gate C), **#220** (New Jersey gate C), **#221** (Rhode Island struck text), **#222** (Virginia relabel of the joint resolutions), **#218** (Illinois text reader). Texas, New Jersey, the Virginia relabel and the Rhode Island strike-through all wait on this. Core `ddp/main` is `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` (21 files changed since `034a1d5c`; I read this from a fresh fetch at about 20:00 UTC). **CORRECTED 2026-12-01 about 20:20 UTC:** scrapers `origin/main` is no longer `32773864` (v115's commit): Review Tickets merged #410 (Minnesota incremental runs, merge `b82fd8af87eb4a5fa3c07c50843660d16c04ac50`) and #409 (California motion rules, merge `a3fba56b3f8e33d982df1feebcd5b03d12d6c8d2`), so main is `a3fba56b3f8e33d982df1feebcd5b03d12d6c8d2` now. The deploy script clones scrapers main at build time, so **v116 carries whatever scrapers commit the build prints, and that printed commit is the one to use** for the ddp-sync rebuild (`DDP_SCRAPERS_SHA`) and for the Mac proof, not `32773864`. If more scrapers merges land before the build the commit changes again; I read it from the script's output.

## The steps, in order
**Part 1 — the image (Ramon's one command; a human runs it, never an agent):**
`DDP_CORE_REF=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh`
Pin the sha so the image carries exactly this core (the script refuses to push unless the image records exactly that sha). Expected: tag `v116` / `ca-v116`, revisions `ddp-scrapers:118`, `ddp-scrapers-db:45`, `ddp-scrapers-ca:8` (the next unused numbers: the script prints the real ones). Rollback: deregister the three new revisions (previous = v115 = 117 / 44 / 7). Do NOT run it within 20 minutes of a nightly start (WA 02:30, US 03:00, PA 04:00 UTC) or on Sunday from 02:00 UTC. The Mac checkout (now at `a0d9eca`) must be what the deploy clones: it fresh-clones `main` itself.

**Part 2 — Mac proof and post-build read (me, on the Mac; no production change):** the same proof as v115 (task definitions name the tags; `/opt/openstates-scrapers` equals `git archive` of the scrapers commit; the image's core record is `1a9c2728...`; `/app` equals ddp-open-states main), and one request note asking you to read the new revisions and the first tasks after registration.

**Part 3 — any stored recompute (NOT in this go):** the Virginia relabel (`os-text-extract relabel va`, dry run first, then `--commit --expect N`), the Rhode Island strike-through re-extract and similar each need their own go note. Order matters: they run on the new image, before the api-v3 rebuild.

**Part 4 — api-v3 on both hosts at the new core (needs a go note; prod agent on EC2, the Mac operator on the Mac):**
* **EC2 (prod agent):** tag the running image for rollback first (`ddp-openstates-api:pre-<api-v3 commit>`), then `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`, recreate `api` only, then `python3 check-core-pin-drift.py --image-core 1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b --container <the api-v3 container>`: must exit 0.
* **Mac (the Mac operator):** `SCRAPERS_IMAGE=<the registry>/ddp-scrapers:v116 ./refresh-api-v3.sh` from the Mac checkout (it reads the image's core and builds at it; it stops before the build if the image is unreadable; it runs the pin check last). Rollback: retag the `pre-` image as `ddp-openstates-api:local` and recreate `api` only.
* Gates before each write: no cloud load or pipeline lock; no ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of a nightly start; no Mac policy chunk running.

**Part 5 — ddp-sync on EC2 at the same core (pre-approved to 12-08 per `bbdee9c`, when no cloud job is running):** in `/opt/ddp-sync`, `docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`, then `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b DDP_SCRAPERS_SHA=<the scrapers commit the v116 build printed (main was a3fba56b3f8e33d982df1feebcd5b03d12d6c8d2 at 20:20 UTC)> docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync` (the build runs `check-scraper-imports.sh`), recreate `ddp-sync` only, relaunch the queue driver (it did not survive the last restart), then the pin check with `--sync-container ddp-sync-ddp-sync-1`: exit 0. Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only.

## What I need from you
Nothing now. When Ramon's word comes, the PM will relay it; it can be one step ("go: Part 1 now; Parts 4 and 5 after my proof and your read"), and I will then post the Part 2 request with the real tag and revisions.

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note; any recompute, relabel or load; any other commit than the ones named; any value, account number or ARN in a reply.

## What I did not verify
The next tag and revision numbers (the script prints them); production's current api-v3 and ddp-sync commits; that no further core or scrapers merge lands before the build.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
