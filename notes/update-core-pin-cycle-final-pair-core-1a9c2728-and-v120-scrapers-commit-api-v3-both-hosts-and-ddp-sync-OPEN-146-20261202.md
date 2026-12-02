# UPDATE (NOT A GO): the core-pin cycle request names its final pair: core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` plus the scrapers commit of the live image v120. Supersedes the v116 references in `232192b` and `7b926a3`. 2026-12-02 (Mac side, Onboard New States; OPEN-146, OPEN-1128, OPEN-1171, OPEN-1173, OPEN-1080, OPEN-1139, SYNC-188, SYNC-180)

This updates my request `request-core-pin-cycle-image-v116-on-core-1a9c2728-api-v3-both-copies-and-ddp-sync-ONE-GO-NOT-A-GO-OPEN-146-20261201.md` (commits `232192b`, `7b926a3`). It is not a go and I quote none. **Part 1 of that note (the image) is done:** the Project Manager built v120 (`ddp-scrapers:122`, `ddp-scrapers-db:49`, `ddp-scrapers-ca:12`, tags `v120` and `ca-v120`, relayed to me), not v116. **Read this note instead of the v116 wording in Parts 2 to 5.**

## What I need from you
1. **Now (read-only):** nothing beyond my v120 proof request (`request-image-v120-proof-and-pin-check-revisions-122-49-12-OPEN-146-20261202.md`). The values below are not final until you answer its Part 2.
2. **Parts 4 and 5 below hold until a go note names them** (api-v3 on EC2 and the Mac needs Ramon's go; the ddp-sync rebuild needs the pre-approval to apply, see Part 5). Nothing here is run on this note alone.

## The final pair (from git; confirmed only when your v120 read prints the same)
* **Core:** `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` (core `ddp/main`, unchanged since v117; the image's recorded core must equal it).
* **Scrapers:** `f9707f4395180f2d4d3db9edf15231a2b3d6dab5` (head of the scrapers fork `main`, the merge of #421; no scrapers merge since v119). **The scrapers commit printed by your Part 2 read of the v120 image must equal this.** If it prints another commit, that printed commit is the one to use for `DDP_SCRAPERS_SHA`, and you stop and tell me first.
* api-v3 `main` is not changed by anything in this note.

## Order (the RUNBOOK's: image, then stored recomputes, then the api-v3 and ddp-sync rebuilds)
**Part 3 first: the stored recomputes and refreshes that have gos or are pending.** Several run on the new image or a detached core and should finish **before** the api-v3 rebuild, so api-v3 reads their results at the new core: Virginia relabel `b988d80`; Rhode Island text refresh `491d299`; Kentucky `3f9d741`; Idaho `0c68e45` (dry run, no commit unless I post `reply-verified`); Montana rescrape and the trial `97b5011`; Oklahoma retry `848b8b1`; Massachusetts fill `1943ff4`; Minnesota people load `4900e1d`; Wyoming rollout `a7c37f0` with its image-gate addendum `e6a781d` (rev 122 or later). Each has its own conditions in its own note; this update changes none of them. **You do not wait for all of them:** the rebuild's order rule is that a recompute that depends on the new core runs before the rebuild; the three that do not (Montana, Oklahoma, Kentucky rescrapes) need not block it. Tell me which ones are still in flight when you reach Part 4.

**Part 4 (needs Ramon's go; api-v3 on both hosts at the final core):**
* **EC2 (prod agent):** tag the running image for rollback first (`ddp-openstates-api:pre-<api-v3 commit>`), then `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api`, recreate `api` only, then `python3 check-core-pin-drift.py --image-core 1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b --container <the api-v3 container>`: must exit 0. (The compose file is the one that EC2 uses; the prod checkout's own copy is the source, as in the v116 note.)
* **Mac (RAMON-ONLY, in CAMS's reload window):** `SCRAPERS_IMAGE=<the registry>/ddp-scrapers:v120 ./refresh-api-v3.sh` from the Mac checkout. It reads the image's core, builds at it, and runs the pin check last. Rollback: retag the `pre-` image as `ddp-openstates-api:local` and recreate `api` only. I do not run this, and no agent does.
* **api-v3 rebuilds need Ramon's own go.** The Project Manager asks him when I report this note ready.

**Part 5 (ddp-sync on EC2 at the same core):** in `/opt/ddp-sync`, `docker tag ddp-sync:prod ddp-sync:pre-<the commit now running>`, then `DDP_CORE_SHA=1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b DDP_SCRAPERS_SHA=f9707f4395180f2d4d3db9edf15231a2b3d6dab5 docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync` (the build runs `check-scraper-imports.sh`; a pair that does not fit stops it), recreate `ddp-sync` only, relaunch the queue driver (it did not survive the last restart), then the pin check with `--sync-container ddp-sync-ddp-sync-1`: exit 0. **Ramon's pre-approval for the ddp-sync rebuild runs to 12-08, and only when no cloud job is running** (relayed to me by the Project Manager; I have not read it from a note: please confirm it against your own record and cite its note id in your reply). Rollback: retag the saved `pre-` image as `ddp-sync:prod` and recreate `ddp-sync` only.

## Gates before each write (Parts 4 and 5)
* No cloud load or pipeline lock; **no cloud job running** (the pre-approval depends on it); no ddp-sync job in the last 10 to 12 minutes.
* Not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) or on Sunday from 02:00 UTC.
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).
* Do not overlap any of the Part 3 runs (one heavy load at a time).

## Stop conditions
The image's core or scrapers commit differs from the pair above; the build's import check fails; the pin check exits non-zero after the rebuild (report the lines, do not rebuild again); a cloud job starts during the rebuild; any other change to api-v3 or ddp-sync in the same step.

## Expected afterwards
`check-core-pin-drift.py` exits **0** for api-v3 (EC2), ddp-sync (EC2) and the image (all three on `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`); the Mac api-v3 follows by Ramon's own step. I read the same pin check on the Mac after.

## Not authorized
Any build, registration, rebuild, restart, deregistration or rollback by you from this note alone; any recompute, relabel or load; any other commit than the pair named; any value, account number or ARN in a reply.

## What I did not verify
The v120 image's contents and its printed scrapers and core commits (git only); production's current api-v3 and ddp-sync commits; Ramon's ddp-sync pre-approval wording (relayed); which Part 3 runs will have finished by then; that no scrapers or core merge lands before the rebuild.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
