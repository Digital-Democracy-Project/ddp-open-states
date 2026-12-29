# DDP Local OpenStates Runbook

Operational notes for running the local OpenStates scraper pipeline on the Mac Studio.
Architecture and planning decisions live in `PLAN-open-states.md` (this repo).

---

## What this is

A shadow pipeline that runs OpenStates scrapers locally and stores the results in a
local PostgreSQL database, served by the real OpenStates `api-v3` on port 8002.
Production services (ddp-broker-py, ddp-sync, votebot) still point at `v3.openstates.org`.
The local data is for validation and eventual cutover independence.

---

## Quick reference

```bash
# Set up environment
source activate.sh

# Run a scrape + import for one state
./run-scrape.sh fl "session=2026"
./run-scrape.sh mi                       # session auto-detected
./run-scrape.sh ut "session=2026"
./run-scrape.sh wa "session=2025-2026"
./run-scrape.sh usa "session=119 chamber=lower"   # US House
./run-scrape.sh usa "session=119 chamber=upper"   # US Senate
# Note: AL's bill-scraping is paused (archive/people-refresh still run) — see
# `jurisdictions.yaml`'s per-jurisdiction `status`/`scrape` fields, or
# `check-jurisdiction-drift.py --matrix`, for which jurisdictions are paused

# Run data quality check against live v3.openstates.org
OPENSTATES_API_KEY=<key> python3 quality_check.py
OPENSTATES_API_KEY=<key> python3 quality_check.py --jurisdiction ut --bills 10
OPENSTATES_API_KEY=<key> python3 quality_check.py --no-people

# Check api-v3 is up
curl -s "http://localhost:8002/jurisdictions/ocd-jurisdiction/country:us/state:fl/government?apikey=00000000-0000-0000-0000-000000000001" | python3 -m json.tool | head -5

# Check what's in the local DB (dedicated container; CAMS DB is ddp-agents-postgres-1 on :5432)
docker exec ddp-openstates-postgres-1 psql -U openstates -d openstates -c "
SELECT j.name, COUNT(DISTINCT b.id) AS bills, COUNT(DISTINCT ve.id) AS vote_events
FROM opencivicdata_jurisdiction j
JOIN opencivicdata_legislativesession ls ON ls.jurisdiction_id = j.id
JOIN opencivicdata_bill b ON b.legislative_session_id = ls.id
LEFT JOIN opencivicdata_voteevent ve ON ve.bill_id = b.id
GROUP BY j.name ORDER BY j.name;"
```

---

## Services

| Service | Port | Managed by | Startup |
|---|---|---|---|
| api-v3 | 8002 | container `restart:unless-stopped` + **system LaunchDaemon** one-shot `com.ddp.openstates-api` | `start-os-api.sh` → `docker-compose -f deploy/docker-compose.ddp.yml up -d` |
| openstates-postgres | 5433 | container `restart:unless-stopped` (same compose) | dedicated DB (volume `os_pg_data`) |
| db backup | — | **system LaunchDaemon** `com.ddp.openstates-db-backup` (07:00 local) | `backup-openstates-db.sh` (nightly pg_dump, keep-7) |
| Scraper | 8001 | ddp-sync APScheduler — **system LaunchDaemon** `com.ddp.ddp-sync` (not a GUI agent) | `run-scrape.sh` (per jurisdiction) |
| Replica health (RDS→Mac) | — | `check-replica-health.sh` via a one-line hook in `health-check-slack.sh` (same `com.ddp.health-monitor` daemon). **Live since 2026-10-01** (OPEN-312/313); confirm with the `ddp_legbot_replica` heartbeat in `cams status`. Steady state shows `INCOMPLETE` **only if** its detail says the RDS side was skipped for lack of a credential (any other `INCOMPLETE` detail needs investigating): by decision no RDS credential is supplied, so lag, the WAL RDS retains for the replica, and the table-and-column comparison are not automatic. The alert path was proven once by a labelled test on 2026-10-01; the heartbeat alone shows only that the check runs. See `ops/postgres-replica/local/README.md` → "OPEN-312" | `check-replica-health.sh` (every 5 min; a silent run is healthy) |

**api-v3 deployment (containerized 2026-06-24, per `PLAN-production-hardening.md`):** api-v3
runs as the `ddp-openstates` Docker compose project — container `ddp-openstates-api-1` on
:8002 against its own dedicated Postgres `ddp-openstates-postgres-1` on :5433 (Redis still
shared via `ddp-agents-redis-1`). **Deploy files live in `deploy/`** (DDP-owned), not in the
public `api-v3/` checkout: `deploy/docker-compose.ddp.yml` (build context → `../api-v3`),
`deploy/Dockerfile.ddp` (upstream Dockerfile + `psycopg2-binary==2.9.9` for Postgres-16 SCRAM
on arm64), `deploy/docker-compose.stopgap.yml` (rollback). Pinned pydantic 1.10.2. Use the
`docker-compose` (hyphen) binary — this host has no `docker compose` plugin.

> **Rebuild note:** build context (`../api-v3`) is now ~0.5 MB after removing the stray
> `_cache`/`_data` from that checkout, so rebuilds are fast. Caveat: this host's classic
> builder reads `.dockerignore` only from the context root, so `deploy/Dockerfile.ddp.dockerignore`
> isn't honored — if `_cache`/`_data` ever reaccumulate in `api-v3/` (they shouldn't:
> `activate.sh` points the scrapers at `openstates-scrapers/`), the context will bloat again.
> Fix then = `brew install docker-buildx` (honors the `deploy/` ignore) or just delete the stray dirs.

**api-v3 and the scrapers image must run one openstates-core commit (OPEN-579).** api-v3 imports its bill-version rules
from DDP's core fork (OPEN-538) and is built at the live scrapers image's core commit (OPEN-586: `DDP_CORE_SHA`, no pin file); the
archiver in the scrapers image stores values made by the same rules. **`check-core-pin-drift.py`** compares the core
the live scrapers image was built from (`/opt/openstates-core/DDP_CORE_COMMIT`, written by the Dockerfile; images v60 and older have none),
and the core installed in the api-v3 container (pip's `direct_url.json`; the version string, 6.26.5, cannot tell the fork
from PyPI). Exit 0 agree, 1 drift (both commits named), 2 a source could not be read. It makes no AWS call: you say
which image is live.
* **api-v3 release (either host):** the build installs core at the live scrapers image's commit, so name the image.
  On the Mac: `SCRAPERS_IMAGE_CORE=<full sha> ./refresh-api-v3.sh` (or `SCRAPERS_IMAGE=<ref>`, read on the test VM; run
  it with `--dry-run` first to see the plan). Since OPEN-1834 it builds the api image on the TEST Docker VM only (it refuses
  to build under any other context), carries the same image to the real VM with `docker save | docker load`, checks the
  image id matches on both, and recreates only `api` there with `--no-build --no-deps --force-recreate`. It reads the
  image's core first and builds at it; without either, or with an unreadable image, it stops **before** the build (exit 2, the running
  container untouched). It runs the check last.
  On EC2 (no scrapers image there) the prod agent builds with
  `DDP_CORE_SHA=<full sha> docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api` (EC2's compose file; every compose file that builds `Dockerfile.ddp` passes `DDP_CORE_SHA`) (a build without it fails), recreates
  `api` only, then runs `python3 check-core-pin-drift.py --image-core <full sha> [--container <api-v3 container>]`
  from the checkout, with the sha from the deploy output or the ops-handoff note.
* **The build imports the app before it finishes (OPEN-616).** `deploy/Dockerfile.ddp`'s last step runs
  `python -c "import api.main"` (with a placeholder database address; nothing connects). A build that fails there
  (`ModuleNotFoundError`, `ImportError`) is an image that would not have started: the running container is untouched.
  Usually the core named by `DDP_CORE_SHA` no longer has something api-v3 imports from it, or api-v3 needs a module
  the image lacks. Fix the code or the core commit; do not remove the step to get a build through.
* **Release order:** the scrapers image first, then any stored recompute, then the api-v3 rebuild on both hosts and the
  ddp-sync rebuild on EC2, each at the new image's core. A core merge alone changes nothing for api-v3: until a new image ships, a rebuild still
  takes the live image's core.
* **Rollback:** retag a `ddp-openstates-api:pre-*` image as `ddp-openstates-api:local` and recreate `api` only
  (`docker-compose -f docker-compose.ddp.yml up -d --force-recreate --no-deps api`). Tag `:local` as `pre-<api-v3
  commit>` before every rebuild. Rebuilding an older api-v3 commit also reproduces it, at the image's core.
* **Scrapers image release:** `deploy-scrapers-image.sh` prints the core commit it baked in (`core <sha>`); hand it to
  the prod agent with the tag and revision. If api-v3 runs a different core, rebuild both api-v3 copies at that
  commit (the check fails and names both commits until they are). **Rebuild ddp-sync on EC2 at the same commit too
  (SYNC-180):** cloud loads import into RDS inside ddp-sync's container, with ddp-sync's own copy of core, not the
  image's (on 2026-11-18 it was v62's `44c3b8dc` while v65 was live, so newer state rules did not apply on load). On
  EC2, with no cloud load running: tag the running image for rollback (`docker tag ddp-sync:prod ddp-sync:pre-<sha>`), then `DDP_CORE_SHA=<full sha> DDP_SCRAPERS_SHA=<full sha> docker-compose -f infrastructure/docker-compose.prod.yml
  build ddp-sync` in `/opt/ddp-sync` (a build without either fails), recreate `ddp-sync` only, then add
  `--sync-container ddp-sync-ddp-sync-1` (its name in the prod notes; `docker ps` to confirm) to the check above; it
  also prints the scrapers commit ddp-sync was built with. **`DDP_SCRAPERS_SHA` is the same openstates-scrapers commit
  as the live image's (SYNC-188):** ddp-sync's build used to take scrapers main at build time, and on 2026-11-23 that
  paired scrapers needing core `58205e01`+ (`openstates.utils.tls`) with the pinned `9157b6b5`, so every cloud load
  failed. The scrapers image records no scrapers commit (it clones fork main at build time), so on the Mac, where every
  tag is built: take fork main's last commit before the image was built, then **prove it** by comparing the image's
  files with that commit (nothing printed after the commit line = the same code; the image leaves some files out, which
  `--diff-filter=d` ignores; a commit with an identical tree, such as a merge's, matches too and is equally right):
  ```
  IMG=350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:<tag>; cd openstates-scrapers && git fetch -q origin
  SHA=$(git log -1 --format=%H --before="$(docker inspect -f '{{.Created}}' "$IMG")" origin/main)
  D=$(mktemp -d); C=$(docker create "$IMG"); docker cp -q "$C":/opt/openstates-scrapers "$D/s"; docker rm "$C"
  echo "$SHA"; git --work-tree="$D/s" diff --stat --diff-filter=d "$SHA"
  ```
  Any output means that commit is not the image's: do not guess another, ask. ddp-sync's build then runs
  `check-scraper-imports.sh` on the pair and stops if that commit needs a newer core than `DDP_CORE_SHA`, so a wrong
  pair fails the build, not the loads. **Order:** rebuild ddp-sync with both commits before running the check with
  `--sync-container` after this change; a ddp-sync built before SYNC-188 has no scrapers record, and the check stops
  with exit 2 naming it (the same as SYNC-180's core record). Which tag is live:
  `aws ecs describe-task-definition --task-definition ddp-scrapers --query 'taskDefinition.containerDefinitions[0].image'`
  on the Mac (read-only).
* **Not scheduled yet:** run by hand at each release; a scheduled run is a follow-up (OPEN-579).

**The jurisdiction manifest inside api-v3 (OPEN-329, OPEN-483).** `GET /ddp/enrollment` serves the shared state list
(api-v3 PR #33) so the broker and other services can read the enrolled list at run time, and re-reads it when the
file's modification time changes. The compose files mount the **directory `deploy/manifest/`** read-only at
`/app/manifest` (api-v3 reads `/app/manifest/jurisdictions.yaml`, `DDP_JURISDICTIONS_MANIFEST`), and that directory holds only a
copy of `jurisdictions.yaml`. **After any `git pull` that changes the list: `bash deploy/sync-manifest.sh`. No container
recreate, no restart.** (Why not the old single-file mount: git replaces a file on pull, the container's single-file
mount keeps the old inode for good, and `/ddp/enrollment` kept the old list until a recreate. Proven on native Linux
Docker 2026-11-03: after a rename-style replace the single-file mount still showed the old content and old
time, the directory mount showed the new file at once. The Mac's Colima happened to show a replaced file, which is why
the old note said it worked; EC2 is native Linux.) Verify with `bash deploy/sync-manifest.sh --check` (exit 1 if the copy differs
from the checkout) and `GET /ddp/enrollment`'s `manifest_mtime` (the copy keeps the source's modification time). **`start-os-api.sh` (the boot LaunchDaemon) and `refresh-api-v3.sh` run `deploy/sync-manifest.sh` themselves before any `docker-compose` call, and stop with the reason if it fails**, so a pull followed by a reboot or a refresh cannot start the container without its copy (Docker would create an empty `deploy/manifest` and `/ddp/enrollment` would answer 503). The sync also validates the list and refuses one the validator rejects (the old copy keeps serving; OPEN-488), so a pull of a bad list followed by a reboot or refresh stops here with the validator's reasons instead of serving it. If it stops with "deploy/sync-manifest.sh failed" (logged in `logs/os-api.log`, one Slack alert per failure streak), nothing is wrong
with the container: the usual causes are `jurisdictions.yaml` missing or empty in the checkout (`git checkout -- jurisdictions.yaml`) or an
empty `deploy/manifest` directory owned by root (remove it). Fix it, run `bash deploy/sync-manifest.sh` by hand (it should print
`synced ...`), and launchd relaunches the script within about 30 s; confirm with `docker ps` (healthy) and `GET /ddp/enrollment`'s
`manifest_mtime` equal to the checkout file's. **Switching
an already-running container from the old mount needs ONE recreate:** run `bash deploy/sync-manifest.sh` first (the
directory must exist and hold the file), then `docker compose -p ddp-openstates -f deploy/docker-compose.<ddp|rds>.yml up -d
--no-deps --force-recreate api`. Do not mount the whole checkout instead: it holds `.env` files. Until the mount exists
the endpoint answers 503 by design. The Mac's recreate is gated by the compose file's own HARD PRECONDITION (do not
recreate until ddp-broker has been switched to the EC2 api-v3); read that comment first.

**Rolling out a merged change of the state list on a host (OPEN-483): one command.** `bash deploy/rollout-manifest.sh --host
mac|ec2 --ddp-sync-root <ddp-sync checkout> [--dry-run] [--state XX]` (the gates, the pull, the checks on the pulled file, then the
copy for api-v3, then the container checks and the values read back; see PRIMITIVES.md). Run it with `--dry-run` first and
paste both outputs into the evidence comment. The dry run checks the incoming list with the incoming validator and drift
check (OPEN-532), so a merge that changes the list's rules no longer needs "pull first, then the script". It restarts nothing. It does not wait for cloud (Fargate) scrape tasks: they run the image's own copy and never read the checkout (OPEN-1334; `--check-ecs` asks for the old check); it still refuses within 10 minutes of the 02:00, 02:30 and 03:00 UTC ddp-sync jobs, which read the checkout as they start. Its "is a scrape running?" gate also sees a job started by hand behind `nohup`, `caffeinate`, `time`, `sudo` and the like (OPEN-488). **If a check fails after the pull, the pulled checkout stays but
api-v3 keeps serving the previous list** (its copy is made only after the checks pass): fix the list on `main`, pull, rerun.

**Order and way back while the manifest and the broker move together (OPEN-1328, BROKER-715; the owner, 2026-12-21).** The
validator and the manifest are both in the host checkout, so they must always come from the same revision: a manifest without
`enrollment.replica_routing` needs the validator that rejects the key and a broker that switches a state on from its
`status` (live since 2026-12-06); a keyless manifest on the old validator, or a keyed one on the new validator, both fail.
So, with a broker that reads the manifest `status` (`efee31c0` or later) already running, **pull the host checkout first**
(`git pull --ff-only`; until then the host's validator still requires the key), and only then run the manifest rollout (dry run first). **A rollback restores both from one revision** (validator and manifest
from the same commit, then `deploy/rollout-manifest.sh`), never one of them alone. **Before any broker rollback to a version
that still reads the env list (`DDP_OPENSTATES_JURISDICTIONS`, `DDP_ENROLLMENT_SOURCE`), restore both of those env values on the host
(their previous values) first, then roll the broker back**: without it the older broker may not boot against a manifest that no longer has the
key. The broker's own way back is in its release note (ddp-broker-py ops-handoff, release `efee31c0`): that release changed
no image, so its rollback image tags carry the same image ids as the previous ones and retagging does nothing; the way back
is `git checkout --detach <the commit that was running before that release>` in the broker checkout plus recreating its containers.

**`com.ddp.openstates-api` and `com.ddp.openstates-db-backup` are system LaunchDaemons**
(`/Library/LaunchDaemons/`), migrated 2026-07-17 from GUI LaunchAgents as Phase 2 of
`PLAN-cams-hardening-isolation.md` (`ddp-agents` repo, PR #20 + hotfix #21 + follow-up #22) —
same rationale as the `ddp-sync` migration below (GUI agents don't reload over SSH). Installed
via `sudo cams install-daemons` (the `ddp-agents` `cams` CLI), not a bare `launchctl
bootstrap`. As part of the same change, `start-os-api.sh` was hardened for the boot-order race
this creates: as a system daemon, it can start **before** CAMS creates `ddp-agents_default` /
`ddp-agents-redis-1`, so it reaches Docker via the Colima socket directly (`DOCKER_HOST`) and
bounded-waits (5s × 60 = 300s) for the network and Redis instead of fail-fast-exiting;
`KeepAlive={SuccessfulExit:false}` + `ThrottleInterval=30` relaunches it until CAMS is up.

**Since SYNC-152/153 and OPEN-521 (plan "One pipeline per state", 2026-11-10) there are no primary and secondary
states.** ddp-sync scrapes every state whose `jurisdictions.yaml` `status` is not `probing` or `paused`, one job per
state (`openstates_scrape_<state>`), and that job runs the pipeline: the scrape, then (when `archive.enabled`) one
archive with a bounded retry, then LegBot, search refresh and embedding. There are no weekly archive days. **When** each
state runs (nightly or weekly, day, start time) is ddp-sync's `openstates_scrape.timing` (a state with no entry gets
its `defaults`), not the manifest. The history below describes the layout before that change.
**Rolling back** (plan §3): an older ddp-sync image reads `tier` and `archive.scheduled`, and an api-v3 without OPEN-520
reads `tier`, so restore the old `jurisdictions.yaml` on both hosts FIRST (revert the OPEN-521 PR, then
`deploy/rollout-manifest.sh` on each host), and only then redeploy an older ddp-sync or api-v3.

Scrape scheduling moved to ddp-sync on 2026-06-22. The old `com.ddp.openstates-scraper`
launchd job has been removed (plist deleted 2026-06-24). Jobs are now independent per jurisdiction — FL, WA, and USA run
in parallel; secondary states fan out concurrently on Sundays. See `ddp-sync/config/sync_schedule.yaml`
under the `openstates_scrape` block for the full schedule.

**Schedule times are UTC** (`sync_time_utc`): FL 02:00, WA 02:30, USA 03:00, patch refresh 01:00.
WA/USA/patch run daily; **FL is weekly (Sundays only) while out of session** — `primary.fl.sync_day: sunday`,
added 2026-07-16 (`aae1ff4`) since FL has no new draft bills until the 2027 session (remove `sync_day`
to restore daily). So FL fires Sunday 02:00 UTC = **Sat 22:00 EDT**. Secondary states + people refresh Sundays.
Fixed 2026-06-24 — APScheduler had been
interpreting the times as local EDT (firing ~4h late); the openstates triggers now pin UTC.
Verify the live schedule: `curl -s http://localhost:8001/ddp-sync/v1/schedule` (times show `+00:00`).

**The local ddp-sync is a system LaunchDaemon** (`/Library/LaunchDaemons/com.ddp.ddp-sync.plist`,
source in `ddp-sync/infrastructure/com.ddp.ddp-sync.plist`), migrated 2026-07-08 from the old GUI
LaunchAgent. This Mac is administered SSH-only with no reliable Aqua session, so `gui/$(id -u)`
agents can't be reloaded remotely — `bootstrap gui/502` fails `125` even as root once the domain
wedges (that's what took scrapes down 2026-07-04→08 after a `:8001` port-conflict boot-out).
Restart/inspect from an **admin account**: `sudo launchctl kickstart -k system/com.ddp.ddp-sync`;
full recovery + reinstall steps in `ddp-infra/README.md` → "Restart Procedures". See also the
GUI-agent migration note: `project_gui_agent_migration.md`.

```bash
# Restart api-v3 (container)
docker restart ddp-openstates-api-1
# Full stack up/down (api + dedicated postgres)
cd deploy && docker-compose -f docker-compose.ddp.yml up -d
cd deploy && docker-compose -f docker-compose.ddp.yml restart api

# Rollback to the pinned stopgap container (points at the old CAMS DB on :5432)
cd deploy && docker-compose -f docker-compose.ddp.yml down
cd deploy && docker-compose -f docker-compose.stopgap.yml up -d

# Manually trigger a scrape for any jurisdiction via ddp-sync HTTP API
curl -X POST http://localhost:8001/ddp-sync/v1/trigger/openstates-scrape/wa \
  -H "X-API-Key: <ddp-sync-api-key>"

# Trigger targets: patches | people | any state the manifest scrapes (status not probing/paused), e.g. pa
# (before SYNC-152: fl | wa | usa | secondary | va | mi | ma | ut | az, and PA answered 404)

# Run a scrape directly (bypasses ddp-sync scheduling, patches applied normally)
./run-scrape.sh wa
./run-scrape.sh fl "session=2026"

# Refresh people data manually
./run-people-refresh.sh
# exit 0 = every state imported; exit 1 = at least one failed (the others still ran). On a state failure it
# also prints one stdout line, `PEOPLE_REFRESH_FAILED_STATES: <code>,<code>` (manifest order), which ddp-sync reads (OPEN-1833).

# Tail scraper log
tail -f logs/scraper.log

# Tail api-v3 log
tail -f logs/os-api.log
```

---

## Scraper staleness watchdog — RETIRED (OPEN-324, 2026-10-05)

`check-scrape-staleness.sh` (OPEN-40/130/135) and its test are gone. It had two independent faults:

1. **Broken since 2026-08-23.** *Observed:* from the first run after OPEN-135 introduced the
   YAML-derived watchlist, every invocation logged `cannot derive the watchlist from
   .../sync_schedule.yaml -- watching NOTHING this run: ... ModuleNotFoundError: No module named
   'yaml'` (12,330 lines by 2026-10-05), and it alerted on nothing. *Inferred, not verified:* that
   the python3 the root-run `com.ddp.health-monitor` daemon resolves simply has no PyYAML (it is
   importable in this repo's `.venv` and in an interactive shell; nobody ran it as root).
2. **Obsolete since 2026-09-01.** It read `logs/last-run/<key>.ts` on this Mac, but scrapes moved to
   the cloud path: the live watermarks are in the S3 memory store, and this Mac's ddp-sync registers
   no OpenStates scrape jobs. Every Mac marker had stopped updating by 2026-09-01, so simply
   installing PyYAML would have turned a silent failure into false stale alerts for every
   jurisdiction.

**What still alerts:** a scrape or archive that *fails* (the EC2-broker ddp-sync posts to
`#automation-errors` -- e.g. the 2026-10-04 UT/NC/MI scrape and MA archive failures), and
`_alert_quiet_jurisdiction` when a jurisdiction imports nothing for several runs in a row.

**Who these appear as:** CodeBot. ddp-sync's alerts get that from `ddp_sync/slack_alerts.py::post_alert`, and this
repo's scripts (`run-scrape.sh`, `run-archive.sh`, `backup-openstates-db.sh`, `start-os-api.sh`,
`check-replica-health.sh`) from `lib/slack-alert.sh`. An alert that shows up as **Agent Smith** is a sender that posts
without the identity; `test-slack-alert.sh` fails if a script grows its own `chat.postMessage`. See `PRIMITIVES.md`.
From OPEN-436 the helper tries CAMS's operator-alert route first when `OPERATOR_ALERT_URL` and `CAMS_API_TOKEN` are set in `ddp-agents/.env`, and falls back to the direct post; `OPERATOR_ALERT_VIA_CAMS=false` there turns it off, and `start-os-api.sh` and `check-replica-health.sh` always post directly. (OPEN-325 / SYNC-99, merged 2026-10-06; not yet verified against live Slack.)

**Known gap, accepted:** no alert that we know of fires when a cloud-owned scrape never *starts*
(e.g. the EC2 scheduler is down) -- checked against ddp-sync's OpenStates alerting
(`_alert_quiet_jurisdiction` and the failure alerts), not an audit of every AWS or infrastructure
alarm. If it is ever wanted, build it next to the scheduler in ddp-sync, which has the schedule and
AWS access; this Mac has no AWS credentials of its own (S3 reads go through the sudo-gated proxy
wrappers), so a Mac-side monitor cannot read the memory store.

**Leftovers, safe to delete:** `logs/staleness-check.log` and `logs/last-run/*.stale-alerted`. The
`ddp-agents` hook that called the script was removed in the companion `ddp-agents` PR (until that
deploys, the hook runs `... || true` against a missing file, which is harmless).


## Michigan WAF cookie publishing (OPEN-188 / OPEN-232 / OPEN-333)

Michigan's site sits behind Barracuda, which issues two cookies (`x-bni-fpc`, `x-bni-rncf`) to a client that
passes its challenge. The Fargate collector refuses a Michigan run unless a cookie set exists at
`s3://ddp-openstates-scraper-memory/prod/mi/_cache/mi_waf_cookies.json` with at least 600 s of `expires` left.

**Who publishes it (as of 2026-10-08).** The **Mac's** ddp-sync only: job `mi_cookie_publish`, **monthly, day 1 at
08:00 UTC** (ddp-sync PR #202; it was every 6 h before). Next run: 2026-11-01. The EC2 host has it off
(`MI_COOKIE_PUBLISH_ENABLED=false` since 2026-09-02), so there is exactly one publisher. The job asks ScrapeBot
(CAMS) to open a real browser on `legislature.mi.gov` (about $0.33 and 15-40 s per mint), then uploads the result.

**How the Mac job is configured.** `ddp-sync/.env` on the Mac holds `SCRAPER_MEMORY_PREFIX=prod` and the
`ddp-scraper` IAM user's three `AWS_*` values (added 2026-10-07; `scripts/start-ddp-sync.sh` sources that file, no
LaunchDaemon change needed). `ddp-scraper` can **write** objects but **cannot delete them or list versions**, and it
cannot read the `ddp-sync/credentials` secret, so the service's settings still fall back to `.env` as before
(startup logs `Secrets Manager unavailable ... AccessDeniedException`; that line is expected). Restart with
`sudo launchctl kickstart -k system/com.ddp.ddp-sync`. `.env.bak-20261007` next to it is a copy of the old file and
contains secrets: delete it.

**A failed mint is expected right now, and harmless.** The `x-bni` cookies are issued only after a challenge, and a
quiet client is not currently challenged, so ScrapeBot's page visit gets only `.AspNetCore.Session` and
`ARRAffinity`. The mint then fails with `mint_incomplete: missing required cookies [...]` and **nothing is uploaded**:
the object in S3 stays as it was (current version `z42h6F7n...`, 2026-09-03, both cookies `expires` 2027-09-10). The
real reason is only in CAMS's log (`ddp-agents/logs/cams-server.log`, grep the task id); `#scrapebot_updates` shows just
"Unknown error" (OPEN-333 acceptance item). To mint by hand: `cd ~/Developer/repos/ddp-sync && set -a && . ./.env &&
set +a && .venv/bin/python -c "import asyncio; from ddp_sync.pipelines.mi_cookie_publish import run_mi_cookie_publish_job
as r; print(asyncio.run(r()))"`. **Do not loop it**: it is real traffic against a live WAF (OPEN-53); OPEN-333's rule
is one deliberate mint at a time, and three were run on 2026-10-06/07.

**The printed expiry proves nothing about the site.** `_mi_waf_cookies_are_fresh()` checks only `expires`, a year out
for a real mint, so the stored file passes the gate until about 2027-09 whether or not Michigan still honours it.
Age is now visible instead: new mints record `_meta.minted_at` (ddp-sync #201) and a run logs the cookie's age
(ddp-open-states #267, needs scraper image v31 to take effect; a file without it logs "no minted_at recorded").

**Rollback / undo.** To restore the old cookie after a bad publish, copy version `z42h6F7n3L3FYoFkiwAVLxskif0BC7n7`
back over the current object (S3 versioning is on). To switch the Mac publisher off again, remove the four lines added
to `ddp-sync/.env` and restart the service.

**Gate and open items.** OPEN-232's rule was not to enable publishing until its refresh-cycle test closes; the Mac
publisher was enabled anyway on 2026-10-07 as a deliberate exception (it can only make one failing visit a month
while no challenge is served). Still open: OPEN-232 (a real mint that publishes and is picked up needs a challenge to
be served), OPEN-333 (a useful failure message in Slack). Next signal: the Michigan run on **Sunday 2026-10-11, 02:00
UTC**. Left behind by the 2026-10-07 write test (this IAM user cannot delete it):
`prod/_scratch-write-test/claude-write-test-20261007T211251Z.txt`; remove it from the S3 console.

---

## Adding a jurisdiction, or enrolling one in a feature (OPEN-318)

`jurisdictions.yaml` is the one place that says which jurisdictions are on which list, and
`check-jurisdiction-drift.py` keeps every list that still exists in step with it. The lists used to drift
(NC was on 8 of ~25 and missing from 6): forgetting one parameter half-enrolled a state silently.

0. **A brand-new state (Stage 0):** run `new-jurisdiction <st> --from-probe <probe result.json or folder>
   --dry-run` to generate the initial `status: probing` entry from the probe's own result (OPEN-461) instead
   of hand-typing it. Review the printed block and the fields it lists as needing a human
   (`quality.diff_cleaner`, `waf.profile`, and `chambers`: check the chamber names against the legislature's own
   site, e.g. an Assembly, a House of Delegates or a one-house legislature, OPEN-556), then run it again without `--dry-run`. It refuses to write
   anything `validate_jurisdictions.py` rejects and never touches another state's block; rerun it any time
   against a newer probe result to see exactly what changed. Finish with step 2 below (the validator and drift
   check) before committing. See PRIMITIVES.md for exactly what it writes and what it deliberately never
   guesses.
1. **Moving a state to `scraping` or `live` (2026-11-03): run `advance-jurisdiction <st> scraping|live [--dry-run]`.** It sets the status and
   the flags that status needs (`people_refresh`, `archive.enabled`, `cloud_path`; `live` adds `enrollment.search_refresh: true`, OPEN-1721:
   a live state is always in the search index, so switch-on is status `live` and search fill on in one manifest rollout); the validator
   refuses a state past `probing` without them, and a `live` state with `search_refresh` or `embedding` false (OPEN-1724: the paid knowledge-base embedding follows `live`; `live` sets `enrollment.embedding: true` too, unless a state is in `EMBEDDING_EXEMPT` in the validator, empty since NC's exemption was lifted). It never sets LegBot, `embedding_sessions` (the sessions to embed, SYNC-267: set it by hand in the same change, listing the current sessions, so a finished session is not embedded) or routing. Moving a state to `scraping`
   is what makes ddp-sync scrape it, and its archive follow each scrape: there is no ddp-sync list to edit.
1. For everything past the initial entry: edit `jurisdictions.yaml` directly — the flag (`archive.enabled`,
   `enrollment.*`), or filling in a field step 0 left as a human-review placeholder. **This repo's own
   scripts need nothing else** (OPEN-327): `activate.sh`'s archive gate, the people refresh, the API boot smoke
   test, `--allow_duplicates` and `quality_check.py`'s sweep read the manifest. A new state only needs the
   entries below in ddp-sync.
2. `python3 check-jurisdiction-drift.py --ddp-sync-root ~/Developer/repos/ddp-sync` names every list that now
   disagrees, with both sides. (`--matrix` shows who is enrolled in what.)
   **One archive flag (OPEN-521):** `archive.enabled` means the state's scrape is followed by its archive (and
   `ARCHIVE_ENABLED_STATES` for the manual `run-archive.sh <state>`); the validator requires it from `scraping` on.
   There is no `tier` and no `archive.scheduled` any more (the validator rejects both): who is scraped is `status`,
   and **when** is ddp-sync's `openstates_scrape.timing`. The drift check fails if that timing map names a state the
   manifest does not scrape (paused, probing, or not in the manifest), so **pausing a state that has a timing entry
   needs the ddp-sync change too**.
3. Bring each list into agreement. **ddp-sync's lists live in the ddp-sync repo: merge that change first**,
   because CI compares the manifest with ddp-sync's `main`; then the manifest change goes green. (Since OPEN-521 the
   ddp-sync lists left are embedding, search refresh, cloud path and the timing map; scraping and archiving follow
   the manifest by themselves.)
4. A state is switched on in the broker by its go-live `status` (OPEN-1328, BROKER-715): there is no routing flag
   and no `DDP_OPENSTATES_JURISDICTIONS` list to edit. (Rolling back to a broker version that still reads those env values is the one case that needs them: see "Order and way back" above.) One env list is still on a host, not in git:
   `LEGBOT_RDS_REPLICA_JURISDICTION_ALLOWLIST` (ddp-sync, `enrollment.legbot_replica`). Change it on the host's
   env and restart, then check the real value:
   `python3 check-jurisdiction-drift.py --live ddp-sync-prod:LEGBOT_RDS_REPLICA_JURISDICTION_ALLOWLIST=<the value>`. ddp-sync's
   daily check (OPEN-330) does this for its own env. Not checked yet: ddp-broker-py's own code, votebot and
   ddp-agents (OPEN-329).

Enrolling a state in the **embedding** list (OPEN-1724: automatic at `live`) is paid: ddp-sync's production ledger pass has no
cap, so the state's first archive after the flag embeds every stored session unless `enrollment.embedding_sessions` limits it
(SYNC-267). Set it in the same change, to the current sessions. The knowledge-base backfill (SYNC-95) stays a separate,
dry-run-first production step; the manifest records enrollment, it does not make that safe. Turning the flag back to false
stops future writes only: the vectors stay (deleting them is a separate production step).

---

## Database

**Host:** `localhost:5433` — **dedicated** container `ddp-openstates-postgres-1` (postgres:16-alpine, volume `os_pg_data`), as of 2026-06-24.
**Database:** `openstates`
**User/password:** `openstates` / `openstates_dev`
**API key for local api-v3:** `00000000-0000-0000-0000-000000000001` (UUID format, stored in `profiles_profile` table)
**Backups:** nightly `pg_dump` to `logs/db-backups/` (keep-7) via `backup-openstates-db.sh`. Off-host S3 copy is wired-but-disabled in that script, pending AWS creds (WS9). Restore: `docker exec -i ddp-openstates-postgres-1 pg_restore -U openstates -d openstates --clean --no-owner < <dump>`.

> **Migration note:** the openstates DB used to live inside CAMS's `ddp-agents-postgres-1`
> (:5432). It was dump/restored into the dedicated container above. **The old copy is
> intentionally retained on :5432 as a rollback target** until a soak period passes — do not
> drop it until a repo-wide `grep -rn "5432/openstates" ~/Developer/repos` is clean. This is
> also gated on the FL historical backfill (2023/2024 regular sessions still landing as of
> 2026-07-21) finishing first, since those scrapes still write through the same
> `activate.sh`/`quality_check.py` pointers the consumer check inspects.

The real OpenStates API key (for `v3.openstates.org`) is in `ddp-broker-py/.env`.

---

## Environment

Always `source activate.sh` before running scrapers or CLI commands manually. It sets:

- `DATABASE_URL` — local openstates DB (now `localhost:5433`, the dedicated container)
- `OS_PEOPLE_DIRECTORY` — path to people YAML repo
- `PYTHONPATH` — scrapers directory (required for `os-update` module resolution)
- `SCRAPED_DATA_DIR` — where scraped JSON lands before import
- `PATH` — prepends the toolchain venv `.venv/bin` (see below)
- `OS_UPDATE`, `OS_PEOPLE`, `OS_INITDB` — CLI paths (now `.venv/bin/`, the dedicated toolchain venv)

### OpenStates toolchain venv (isolated 2026-07-15)

The `os-*` CLIs run from a **dedicated virtualenv** at `.venv/` (Python 3.13 since OPEN-515; Python
3.9.6 before), not the shared
user site-packages. This isolates `openstates-core`'s hard `pydantic<2` pin from other services:
the toolchain previously shared `~/Library/Python/3.9`, and a FastAPI install for another service
(Jun 2026) pulled pydantic 2.x, which crashed `os-people`/`os-update` at import time
(`@root_validator ... must specify skip_on_failure=True`). Full writeup:
`notes/scraper-status-and-pydantic-break-20260713.md`.

`activate.sh` prepends `.venv/bin` to `PATH` and points `OS_UPDATE`/`OS_PEOPLE`/`OS_INITDB` at it;
`run-scrape.sh` and `run-people-refresh.sh` (both driven by ddp-sync's scheduler) inherit it. The
old `~/Library/Python/3.9/bin/os-*` copy still runs as a fallback, but nothing scheduled uses it.

> **Corrected 2026-07-19 — `openstates` had drifted to a pinned PyPI release, not the local
> checkout.** From venv creation (2026-07-15) until this was caught, `requirements-openstates.txt`
> pinned `openstates==6.25.2` directly, so the venv installed upstream's unpatched release —
> **every commit on `local-patches` since then (and further back — this had likely regressed
> earlier too) had zero effect on the running scrapers.** `open-states-scrapers` was unaffected —
> it's loaded via `PYTHONPATH` straight from its checkout, no install step involved, confirmed
> still working correctly. Fixed below: `openstates` now installs in **editable** mode from the
> local `openstates-core` checkout, matching how `apply-local-patches.sh` was already written to
> assume this worked (its "installed as a pip editable package" comment was accurate in intent,
> just not in fact, until now).

**Rebuild** (e.g. after a wipe) from the pinned dependency closure in `requirements-openstates.txt`,
then install `openstates` itself in editable mode from the local checkout:

```bash
"$(uv python find 3.13)" -m venv .venv              # Python 3.13 (uv-managed; `uv python install 3.13` if missing)
.venv/bin/pip install 'pip<24.1'                     # newer pip rejects textract 1.6.5's metadata
.venv/bin/pip install --no-deps -r requirements-openstates.txt
.venv/bin/pip install --no-deps -e openstates-core   # editable — local-patches takes effect immediately,
                                                      # no reinstall needed after future patch changes
# verify:
.venv/bin/python -c "import openstates; print(openstates.__file__)"   # must point at openstates-core/, not site-packages
.venv/bin/python -c "import openstates.models"        # must not raise
source activate.sh && $OS_PEOPLE to-database az       # end-to-end
```

- **`pip<24.1` is required** — pip ≥24.1 refuses `textract==1.6.5` ("invalid metadata").
- `--no-deps` (both installs) installs exactly the pinned closure plus `openstates` itself, nothing
  more — `requirements-openstates.txt` is the frozen working set **minus the pydantic-v2 forcers**
  (`fastapi`, `pydantic-core`, `prometheus-fastapi-instrumentator`) **and minus `openstates` itself**
  (installed separately, editable, so it stays live).
- Because it's editable, `apply-local-patches.sh` pulling a fresh `main` (git-only, no pip step)
  is sufficient going forward — no need to re-run `pip install` after every patch change.

**Switching an existing checkout from the 3.9 venv to 3.13 (OPEN-515).** Every script in a venv
names the venv's own absolute path on its first line, so a venv cannot be built under another name
and renamed into place. Move the old one aside, build the new one as `.venv`, and keep the old one as
the way back (moving it back restores it exactly, since its scripts name `.venv`). No scrapes run on
the Mac, but the tools here (and ddp-sync jobs that call them) cannot run during the few minutes of
the build. In the **production** checkout do this only with Ramon's go and with nothing running
(`pgrep -fl 'run-scrape|run-people-refresh|os-update|os-people'` prints nothing); do the dev checkout first.

```bash
mv .venv .venv-py39
"$(uv python find 3.13)" -m venv .venv
.venv/bin/pip install 'pip<24.1'
.venv/bin/pip install --no-deps -r requirements-openstates.txt
.venv/bin/pip install --no-deps -e openstates-core
.venv/bin/playwright install chromium
./check-scraper-imports.sh                     # every scraper imports (dc: credential only)
source activate.sh && python validate_jurisdictions.py && $OS_PEOPLE --help >/dev/null
# way back: rm -rf .venv && mv .venv-py39 .venv
```

**The EC2 production host's tool venv (OPEN-614; still Python 3.9.2 as of 2026-11-17).** The host
(Debian 11) keeps one venv outside containers, `/opt/ddp-open-states/.venv`. It is built on
`/usr/bin/python3.9`, with `openstates` installed editable from `/opt/ddp-open-states/openstates-core`.
The prod agent's inventory (ops-handoff `1a2ff64`):
- **No cron job, systemd timer or container uses it.**
- **The manifest tools do:** `deploy/rollout-manifest.sh`, `deploy/sync-manifest.sh` and `validate_jurisdictions.py`
  call `.venv/bin` (so do `activate.sh` and the legacy `run-scrape.sh`, which the Fargate path doesn't use).
- **So do the prod agent's one-off passes:** `recompute-diff-order`, `reverse-action-order`,
  `remove-stale-documents`, `refresh-extraction`. Each runs with a throwaway worktree of the target core on
  `PYTHONPATH`, in front of the checkout. **That stays the way to pick the core:** switching the venv
  doesn't change which core runs.

Debian 11 ships no Python 3.13, so the host gets uv's standalone build. It installs under the
`bitnami` user's home; nothing goes through apt, and the system Python isn't touched.
The switch follows the Mac recipe above, with three differences:
- no Playwright (the host doesn't scrape);
- the old venv is kept as `.venv-py39`;
- a before/after dry run must match.

**Only with Ramon's go**, with no pass or manifest rollout running, as the user that owns
`/opt/ddp-open-states`:

```bash
cd /opt/ddp-open-states
# 0. uv and Python 3.13, user-local (pin the uv version; the installer writes to ~/.local/bin)
curl -LsSf https://astral.sh/uv/0.11.7/install.sh | sh
~/.local/bin/uv python install 3.13
~/.local/bin/uv python find 3.13                     # a path under ~/.local/share/uv/python/

# 1. Baseline on the OLD venv: one read-only dry run, kept for the comparison in step 4
git -C openstates-core worktree add -f /tmp/core-614 <live image core sha>   # the usual throwaway worktree
PYTHONPATH=/tmp/core-614 .venv/bin/os-text-extract recompute-diff-order nv --dry-run --list /tmp/614-old.csv > /tmp/614-old.txt 2>&1
.venv/bin/python validate_jurisdictions.py > /tmp/614-old-validate.txt 2>&1

# 2. Switch (tools unavailable for the few minutes of the build)
mv .venv .venv-py39
"$(~/.local/bin/uv python find 3.13)" -m venv .venv
.venv/bin/pip install 'pip<24.1'
.venv/bin/pip install --no-deps -r requirements-openstates.txt
.venv/bin/pip install --no-deps -e openstates-core
.venv/bin/python --version                           # 3.13.x
.venv/bin/python -c "import openstates; print(openstates.__file__)"   # under /opt/ddp-open-states/openstates-core

# 3. The same checks on the NEW venv
PYTHONPATH=/tmp/core-614 .venv/bin/os-text-extract recompute-diff-order nv --dry-run --list /tmp/614-new.csv > /tmp/614-new.txt 2>&1
.venv/bin/python validate_jurisdictions.py > /tmp/614-new-validate.txt 2>&1
bash deploy/rollout-manifest.sh --host ec2 --ddp-sync-root <ddp-sync path> --dry-run   # must exit 0

# 4. Gate: identical results (timestamps aside)
diff /tmp/614-old.csv /tmp/614-new.csv && diff /tmp/614-old-validate.txt /tmp/614-new-validate.txt
# summary lines (corrected=, nulled=, errors=) in 614-old.txt and 614-new.txt must match

# way back: rm -rf .venv && mv .venv-py39 .venv
```

- **Keep `.venv-py39`** until one real pass (a committed recompute or a manifest rollout) has run on
  the new venv; then delete it with Ramon's go.
- If step 2's `pip install -e openstates-core` refuses the checkout's Python range, stop and roll back.
  The checkout (`5c79b47d`, 2026-09-08) declares `python = "^3.9"`, which 3.13 satisfies; core main
  declares `^3.13`.
- The step 1 and 3 dry run is `nv` because it is small (49 comparisons) and read-only; any small state
  works.

> **Do NOT `pip install` FastAPI or any pydantic-v2 package into this venv** — that reintroduces the
> exact conflict the venv exists to prevent. api-v3 (the only FastAPI service here) runs in Docker and
> does not use this venv.

**The after-load unmatched-voter check as a Fargate task (OPEN-881).** `cloud_unmatched_voters.py` is in the scrapers image next to
the other runners. ddp-sync launches it on `ddp-scrapers-db` (it needs the database login, as the load and archive do) with
`RUNNER_SCRIPT=cloud_unmatched_voters.py` and the command `<state> <run_id>`, waits, and reads
`working-tier/<state>/<run_id>/unmatched-voters.json` from the memory bucket. To run one by hand for a rehearsal, launch it like
the loader with a made-up run id and read that object; a failed task is exit 2 with the reason (never a connection string)
in its CloudWatch log. Release order: this image first (ddp-sync cannot launch a runner that is not in it), then ddp-sync with
`openstates_scrape.unmatched_voter_alert.on_fargate: true`; flipping it back to false is the rollback (the check runs
locally again).

**This same recipe is now containerized in two places, not just this local venv (2026-09-02).**
The root `Dockerfile` (OPEN-200) builds it into the Fargate scraper image's own builder stage;
`ddp-sync`'s `infrastructure/Dockerfile` (OPEN-248) does the same for `cloud_loader.py`'s
`os-update` dependency, reaching `requirements-openstates.txt` via a BuildKit additional build
context rather than a duplicated copy. If this recipe changes here, both of those need the same
change (or at least a deliberate decision that they don't) — there is no single place that
enforces the three stay in sync today.

**Playwright browser binaries (added 2026-08-01, OPEN-19)** — MI's WAF-cookie warm-up
(`openstates.utils.mi_cookies.MI_COOKIE_PROVIDER`, wired into `scrapers/mi/*.py` and
`os-text-extract archive mi`) launches a real Chromium via Playwright the first time it needs to
warm up a cookie jar (cache miss, expiry, or a detected block). `pip install`ing the `playwright`
package from `requirements-openstates.txt` only installs the Python bindings — the actual browser
binary is a separate one-time step, required once per venv:

```bash
.venv/bin/playwright install chromium
```

Skipping this doesn't break anything until the cache is actually empty/expired/invalidated — a
scrape can look fine for weeks (reusing the cached `x-bni-fpc`/`x-bni-rncf` cookies) and then fail
the moment a re-warm is actually needed, so run this as part of every venv rebuild above, not just
if/when MI scraping breaks.

---

## The weekly people refresh as a Fargate task (OPEN-882)

`cloud_people_refresh.py` is in the scrapers image next to the other runners (`RUNNER_SCRIPT=cloud_people_refresh.py`, command
`<run_id> <state>[,<state>...]`; it needs the database login, so ddp-sync launches it on `ddp-scrapers-db`). It reads the `people`
repo at the moment it starts, so **a people change needs no image rebuild**: that is why it downloads instead of baking a commit
in (the weekly refresh exists to pick people changes up; a baked commit would be a week stale until the next release).
`Digital-Democracy-Project/people` is public (`gh repo view ... --json visibility` said PUBLIC on 2026-11-24), the task downloads
it anonymously over HTTPS (about 5 s, 102 MB unpacked, measured from the Mac), and `os-people` is already in the image
(`/opt/venv/bin/os-people`, checked on `ddp-scrapers:v93`). **Production steps, none done by this change:** none are needed while
the repo stays public and the task has outbound internet (it does: the collection tasks reach legislature sites). If the repo is
made private: add a read-only GitHub token as a secret on `ddp-scrapers-db` and change the download to send it (a new ticket,
Ramon's step: secret, execution-role permission, task definition).
To rehearse by hand, launch it like the loader with a made-up run id and one state against a throwaway copy of the database, then
read `working-tier/people-refresh/<run_id>/people-refresh.json`. Release order: this image first, then ddp-sync, then (on Ramon's
go) `openstates_scrape.people_refresh.on_fargate: true`, off again to undo (the local script runs again).
How long: the host's last readable run (prod note `reply-nc-first-scheduled-jobs-20261026`) was 146.8 s for ten states, so about
15 s a state; thirty states are roughly 8 minutes, against the Sunday 10:00 UTC start and ddp-sync's own 3,600 s limit. A Fargate
task adds a start-up of tens of seconds and the download. Not measured on Fargate.

## Deploying a Fargate image change (OPEN-180/200/263/268)

**Build on the Mac. Never on the EC2 host, and never by asking the prod agent to build.**

Found live 2026-09-10/11 (twice — the Python 3.10/poppler fix, then again drafting OPEN-268's
own deploy instructions) that this is easy to get backwards: an agent working the *EC2* side of
this project can look like the natural place to run `docker build`, since that's the box that
actually runs Fargate tasks. It isn't. The standing division of labor (confirmed directly by
Ramon, 2026-09-09) is deliberate: **the Mac has far more RAM/CPU than the EC2 host, and that EC2
host runs `ddp-broker`/`api-v3`/`ddp-sync` in production, sharing its limited resources** — a
full `--no-cache` multi-stage build (fresh venv, Playwright Chromium download) is real,
sustained CPU/disk/network load, and running it there risks exactly the kind of contention that
held up a real RDS backfill commit once already this week. Build and verify on the Mac; only
*run* the already-tested image on Fargate.

### The deploy is one command, run by a human operator

```bash
bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh
```

**Pinning the core (OPEN-1148).** By default the image carries the CURRENT openstates-core `main`, which then needs both
api-v3 copies and ddp-sync rebuilt on it. To ship scrapers changes on the core api-v3 and ddp-sync already run (no pin
cycle), give the full commit sha: `DDP_CORE_REF=<40-character sha> bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh`.
A branch or tag name also works; a short sha is refused; a sha is fetched directly, and the script stops before anything is
pushed unless the image records exactly that sha. California's image is built on the shared one and inherits it.

**This is the process. Don't paste the steps below by hand, and don't have an agent assemble them.**
The deploy needs the dev checkout's `.env` (the AWS IAM credentials *and* the `GITHUB_PERSONAL_ACCESS_TOKEN`
the build clones the forks with). An agent session may be blocked from copying or sourcing that file,
and has no terminal for `aws login` (the first attempt at this, 2026-10-05, lost time to exactly both:
the credentials were in `.env` all along, and `aws login` is the wrong path -- the script loads them
itself). So the split is: **an agent confirms what is merged and tells the operator to run the one line;
the operator runs it; the operator (or the script's output) hands the new tag and revision back.**

The script does, in order, and stops at the first failure (nothing is live until its last step):

0. **picks the Docker (OPEN-860):** the Mac's **test** Docker VM (Colima profile `test`, on `/Volumes/DDP-HOT`), through
   ddp-agents' `deployment/scripts/colima-test.sh`, never the main VM that runs CAMS's Postgres and Redis (a `--no-cache`
   build of both forks filled its disk to 99% twice, 2026-11-24). If DDP-HOT is not mounted or the test VM is not running
   it stops with the reason and builds nothing (start it with `colima-test.sh colima start`). It empties the test VM's
   build cache when it exits. Run `check-core-pin-drift.py --image` with the `DOCKER_HOST` it prints;
1. loads the dev `.env`, sets the region (`us-east-1`), and checks the AWS credentials work;
2. takes the single-run lock `/tmp/deploy-scrapers-image.lock` (a second run stops at once and prints the holder's pid; if a run was
   killed and left the lock, the message says how to remove it), fresh-clones `main` into its own private directory
   `/tmp/ddp-open-states-deploy.XXXXXX` (printed with the pid at the start; the directory, with the `.env` copy in it, and the lock are
   deleted on exit, success or failure), and stops at once if the clone lacks a file a later step needs (OPEN-1418);
3. picks the **next unused tag** from ECR (highest `vN` + 1; ECR is immutable);
4. builds with `--no-cache` for `linux/arm64` (required: both forks are cloned from `main` at build
   time, so a cached build would silently ship old scraper code);
5. smoke-tests the image **before pushing**: Python and poppler versions, the scraper and extractor
   modules import, and one real Utah bill scrapes end to end through `os-update` (catches TLS,
   packaging and import breakage that unit tests can't);
6. pushes, lists the tasks currently running on the `ddp-scrapers` cluster, and registers a new
   task-definition revision identical to the live one except for the image tag, **on both families** (OPEN-639):
   `ddp-scrapers` (collection and probe tasks) and `ddp-scrapers-db` (load and archive tasks; created from
   `ddp-scrapers` the first time). Only `ddp-scrapers-db` may carry the database login: with `TASK_RDS_SECRET_ARN`
   and `TASK_RDS_HOST/PORT/DBNAME` set, the script adds it there (once; later revisions copy it forward), and it
   refuses to release while `ddp-scrapers` carries any `RDS_*` or `DATABASE_URL` entry. It creates
   `ddp-scrapers-db` only when AWS answers that it does not exist; any other read failure stops the release. It
   registers `ddp-scrapers-db` first, so a failure on the second leaves collection on the previous image. It prints
   which family carries the secret.
   **Scraper API keys (OPEN-880):** `DB_DROP_PLAIN_ENV=NAME,NAME` removes those plain entries from `ddp-scrapers-db`
   only (default none; it refuses if a name is still on that family afterwards). `COLLECTION_PLAIN_TO_SECRET=NAME,NAME`
   with one `TASK_<NAME>_SECRET_ARN` each (a Secrets Manager ARN, or `<arn>:<json-key>::` for one key of a
   multi-key secret) turns those entries on `ddp-scrapers` into `secrets` entries and drops the
   plain ones (later revisions copy them forward); it refuses a name without its ARN, and refuses any `ddp-scrapers`
   definition that would end with both a plain value and a secret for one name. The release prints names only, never a
   value. **A new key with no plain entry to convert (OPEN-1526, the LegiScan key):** `ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_ARN='<secret ARN>:LEGISCAN_API_KEY::'` adds the secrets entry to `ddp-scrapers` (and so to `ddp-scrapers-ca`, copied from it; never `-db`); run again with the same value it says "already present", with another value it stops. PREFERRED (no ARN lookup, OPEN-1528): `ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY=VA_API_KEY` derives it from the live `VA_API_KEY` entry (same secret, JSON key `LEGISCAN_API_KEY`); never both variables. Later releases need no variable. **Before the first release that uses it** (Ramon's steps): create the secrets, give
   `ddp-scraper-ecs-execution-role` read on just those, and rotate the keys afterwards: ECS fetches a secret before the
   task starts, so without the permission every collection task fails to start;
7. prints the new tag and both revisions, the openstates-core commit the image carries (OPEN-579; step 5 stops if the
   image has no record of it), the core pin drift check to run, and the rollback command.

`CONFIRM=1 bash ...` asks before step 6. Re-running after a failed run is safe: it rebuilds, and if the
push never happened it reuses the same tag.
`CONFIRM=1` needs a real terminal for its prompt: run in the background (no input), `read` fails at EOF and
the script exits 1 after the push, *before* registering. The image is then pushed and verified but not live
(found 2026-10-27, OPEN-437). Run it in the foreground; a re-run builds the next tag (ECR is immutable).

**Registering the revision IS the cutover for new launches.** The EC2 `ddp-sync` launches
`task_definition: "ddp-scrapers"` (`ddp-sync/config/sync_schedule.yaml`, `cloud_path.fargate`) with no
revision number, so ECS resolves it to the **latest ACTIVE revision**: the next task launched for any
jurisdiction uses the new image. Tasks already running keep the image they started with. **Rollback:**
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:<new-revision>`;
the family then resolves to the previous revision again.

When it finishes, tell the prod agent (via `notes/ops-handoff`) the **new tag, revision and core commit** and, if
you want a confirmation run, which jurisdiction to trigger. Never "please build this" -- building is
the Mac's job.

### Canary first, with a way back (OPEN-437, first used 2026-10-27)

One task-definition family serves every state, so registering a revision moves them all at once. Do it
inside a quiet window (no scheduled launch, nothing running), and then prove one state before the rest run:

1. **Before:** the prod agent saves a read-only baseline (live revision and tag, per-state bills / vote events /
   person votes, newest working-tier run id per state, duplicate and `H VOTE:`-style checks) via `notes/ops-handoff`.
2. **Register** (the script's step 6). The agent cannot read ECS on its own; read the revision and image
   from the Mac (`aws ecs describe-task-definition --task-definition ddp-scrapers`).
3. **Canary:** launch *one* state by hand, `POST /ddp-sync/v1/trigger/openstates-scrape/<target>` (never Michigan:
   its site is bot-protected), then compare it with the baseline. Confirm the task ran on the new revision
   (`aws ecs describe-tasks`). Stop at once on a failed task, a traceback or block, or a drop of more than 2% in
   bills or 5% in vote events.
4. **Watch for side effects:** a manual run can count toward the 00:30 UTC cadence review's escalation
   (`escalate_window: 2`), and the next scheduled launches (daily WA 02:30, USA 03:00 UTC) run on the new image.
5. **Rollback, fastest first:** deregister the new revision (the previous one is latest again; running tasks keep
   their image); then, if launches must stop, pause ddp-sync (config edit + `sudo systemctl restart ddp-sync`, about
   2 minutes; manual triggers ignore the flags). Data a bad run already wrote is repaired by a targeted `bill_no=`
   rescrape on the old image; the per-run S3 outputs (`ddp-openstates-scraper-memory`, `working-tier/<state>/<run_id>/`,
   reloadable with `cloud_loader.py <state> <run_id>`) and 7-day RDS point-in-time recovery are the wider fallbacks.
   The prod agent reports and waits; it never rolls back on its own.

   **A targeted `bill_no=` rescrape is not additive for vote events (found 2026-10-28, OPEN-437).** For every
   bill the run imports with at least one vote event, openstates-core's `VoteEventImporter` deletes all of that
   bill's other stored vote events (those the new scrape did not write again) in `postimport`. Bills with no
   imported vote event are untouched. This is the same on every image. So a rescrape repairs a bill's votes only
   if the scrape yields all of them, and it also removes stale events: the 24-bill Arizona rescrape deleted 32
   empty vote events, the leftovers of a scraper fix that stopped emitting them (OPEN-433). Before approving a
   rescrape, list what the bills store now and what the scrape would yield (a preview run writes nothing), and name
   the expected deletions in the request and the stop rule. Washington stores no vote `dedupe_key`, so its events
   are matched by date, chamber and motion text; compare on those.

   **Massachusetts amendment papers (OPEN-568):** a real bill's votes also come from its amendment papers' histories
   (S 3's budget-debate roll calls are stored on H 4001). The scraper therefore scrapes a paper and its real bill
   together: `bill_no=S3` or `bill_no=H4001` also scrapes the rest of that group, and the run log names the extra
   bills ("OPEN-568: also scraping ..."). Count those bills in the preview. If any bill of the group cannot be
   read whole (its page or a page of its history fails), the run sends none of that group's votes and logs
   "OPEN-568: ... not read whole", so nothing of the group is deleted; run it again. The bills that were read are
   saved; a member whose page failed is not. Two exceptions, where the votes moved from a paper are deleted from
   its real bill until the next run (PRIMITIVES, OPEN-568):
   * the paper's page fails both in the pre-pass and in the run, so it is not recognised as a paper. Its sign in
     the log is a "Server Error on ..." line naming an amendment paper's URL (an "Amendment H./S." title on the site);
   * the paper's history page 1 fails both in the pre-pass and in the run, so it names no real bill. Its sign is
     "OPEN-509: amendment paper <paper> names no single bill; not linked" plus "Skipping actions for <paper URL>
     -- fetch failed".

   To repair either, rescrape the paper once its page loads (`bill_no=<paper>`, which brings its real bill's
   group); the votes come back with new row ids. **This protection holds only on the bills-only cloud path**
   (`cloud_collector.py` runs MA with `--scrape bills` only). `run-scrape.sh` also runs MA's `votes` scraper, whose
   journal votes would let the import delete a held-back real bill's moved votes, so a Massachusetts run through
   `run-scrape.sh` does not have it.

### The same steps by hand (reference only: this is what the script runs)

```bash
# Fresh clone of main (not this dev checkout -- a clean build should not depend on whatever's
# sitting uncommitted in a local working tree)
git clone --branch main --depth 1 \
    https://github.com/Digital-Democracy-Project/ddp-open-states.git /tmp/ddp-open-states-deploy
cd /tmp/ddp-open-states-deploy
# Docker: the TEST VM, never the main one (OPEN-860). Stop here unless all three lines succeed: an unset DOCKER_HOST means the main VM.
CT=~/Developer/repos/ddp-agents/deployment/scripts/colima-test.sh
bash "$CT" check && export DOCKER_HOST="$(bash "$CT" docker-host)" && [ -n "$DOCKER_HOST" ] && docker info >/dev/null && echo "building on: $DOCKER_HOST"
cp ~/Developer/repos/ddp-open-states-dev/.env .env   # GITHUB_PERSONAL_ACCESS_TOKEN lives here
set -a && source .env && set +a

aws ecr get-login-password --region us-east-1 | docker login --username AWS \
    --password-stdin 350941939790.dkr.ecr.us-east-1.amazonaws.com

# vN = next unused tag; ECR's repo is IMMUTABLE, a reused tag is simply refused
DOCKER_BUILDKIT=1 docker build --no-cache --platform linux/arm64 \
    --secret id=github_token,env=GITHUB_PERSONAL_ACCESS_TOKEN \
    -t 350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:vN \
    -f Dockerfile .

# Verify inside the image BEFORE pushing -- at minimum:
docker run --rm --entrypoint /opt/venv/bin/python \
    350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:vN --version
docker run --rm --entrypoint pdftotext \
    350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:vN -v

docker push 350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:vN
```

Then register a new task-definition revision, identical to the current live one except the
image tag:

```bash
aws ecs describe-task-definition --task-definition ddp-scrapers --query taskDefinition \
    > /tmp/taskdef-current.json
python3 -c "
import json
td = json.load(open('/tmp/taskdef-current.json'))
td['containerDefinitions'][0]['image'] = td['containerDefinitions'][0]['image'].rsplit(':', 1)[0] + ':vN'
for key in ['taskDefinitionArn','revision','status','requiresAttributes','compatibilities','registeredAt','registeredBy','deregisteredAt']:
    td.pop(key, None)
json.dump(td, open('/tmp/taskdef-register.json', 'w'), indent=2)
"
aws ecs register-task-definition --cli-input-json file:///tmp/taskdef-register.json \
    --query "taskDefinition.{arn:taskDefinitionArn,revision:revision,image:containerDefinitions[0].image}"
```

Registering a new revision does not disturb anything *currently running*, but it is **not inert for
new launches**: `ddp-sync` launches the family name, which resolves to the latest ACTIVE revision (see
above). The previous revision stays registered, so rollback is deregistering the new one.

If ad-hoc instructions ever need to reach the prod agent for this (via `notes/ops-handoff` or
otherwise), they should say **"here's the new image tag/task-definition revision, please run
it"** — never "please build this." Building is this checkout's/this Mac's job.

---

## LegiScan named votes: the weekly dataset fetch (OPEN-1421; request for the prod agent)

**Status: built and merged-ready only; nothing below is applied. Merging this changes nothing in production: Illinois stays `probing`, has no
`cloud_path`, no timing and no schedule line (OPEN-1027, PLAN-illinois-legiscan-named-votes.md sections 6 to 10).** Each step needs Ramon's own go that names
Illinois and the step.

**What runs.** Inside the Illinois collection task, just before the scrape, `cloud_collector.py` runs `legiscan_dataset.fetch_dataset()` (PRIMITIVES.md,
"`legiscan_dataset.py`"): list, then a download only when the hash changed, at most 2 LegiScan calls, the zip kept in the collection bucket under
`<MEMORY_PREFIX>/il/_cache/`, and `IL_LEGISCAN_DATASET` pointed at it for the scrape. The run report (task log) has one line:
`LegiScan named votes (il): downloaded|unchanged, dataset dated YYYY-MM-DD; N calls made`, or `fetch failed (LegiScan answered HTTP 403 to getDatasetList); ...
scraping WITHOUT voter names (counts only)`.

**Requests for the prod agent (write-up only; the builder applied none of them):**
1. **Secret.** Create `LEGISCAN_API_KEY` in AWS Secrets Manager (name to follow the existing secrets' pattern). Ramon, or the prod agent under his go, puts the
   value in; no session copies it, and it never goes in a file, the repo, a ticket, a note or a chat.
2. **ONE task definition carries it (OPEN-639's rule: ECS gives every task from a definition all its secrets).** The fetch runs inside the collection task,
   so the definition is **Illinois's collection family** (the code does not enforce that; the family must be one no other state's task is set to run on) (a new family used by Illinois's collection only, not the shared family, not any load, archive or
   other state's task), set for the state with the existing `scrape.task_family` manifest value (OPEN-1136). Its `secrets` list gets
   `{"name": "LEGISCAN_API_KEY", "valueFrom": "<the secret's ARN>"}`; the execution role needs `secretsmanager:GetSecretValue` on that one secret. Nothing else about
   the definition changes. Note: the scrape process shares that container (the collector removes the key from the scraper's own environment, but it is in the
   task's); if Ramon wants the key out of the scrape's container entirely, a separate fetch-only task that writes the zip to the bucket first is the other
   shape (it needs ddp-sync to run two tasks, not built here).
3. **Image.** A new scrapers image with this change and OPEN-1420's reader (`deploy-scrapers-image.sh`, then its registration): the Dockerfile now copies
   `legiscan_dataset.py`.
4. **Manifest.** Roll `jurisdictions.yaml` out (`deploy/rollout-manifest.sh`, dry run first) so the image and both hosts carry
   `il.votes.named_votes_source: legiscan`. Harmless alone: Illinois is not scraped.
5. **First bounded fetch** (PLAN section 10 step 4): read the task log's report line and the two answers' shape (the code assumes `datasetlist` entries with
   `dataset_hash`, `access_key`, `session_id`, `year_end`, `special`, and `dataset.zip` as base64; if a field differs, the fetch fails with a plain error and the
   scrape runs counts-only, so nothing breaks, and the fix is one line here).
6. **Terms gate (PLAN risk 1 / D1).** No production fetch until Ramon (or a person he names) has said the LegiScan web terms are read.

**How the people checkout reaches the Fargate scrape task (decided in OPEN-1457).** OPEN-1420's reader reads our people checkout from `IL_PEOPLE_DIR`
(it needs `data/il/retired/` as well as `data/il/legislature/` for the seat-and-date lookup). Just before the fetch, `cloud_collector.py` downloads the
public people repo as a plain HTTPS tarball into the task's staging folder (the weekly refresh's own `cloud_people_refresh.download_people`; no credential,
no git, nothing baked into the image, no bucket copy; `PEOPLE_REPO` / `PEOPLE_REF` override as for the refresh) and checks both folders are there. The
scrape is handed `IL_LEGISCAN_DATASET` and `IL_PEOPLE_DIR` together or neither. If the download fails (or lacks a folder) the report has one line,
`LegiScan named votes (il): the people files could not be fetched (<ExceptionClass>); scraping WITHOUT voter names (counts only)`, no LegiScan call is
made, and the scrape runs counts-only. No production step: the task needs outbound HTTPS to codeload.github.com, as the weekly refresh task already does.

**What a re-run does.** The dataset is a full snapshot and the attach is stateless (PLAN section 7), so each week's run uses the newest zip on hand; an
unchanged hash reuses the kept zip with one call. About 9 calls a month for Illinois alone (PLAN section 6).

## Running the onboarding probe on Fargate (OPEN-458)

`verify-jurisdiction <state>` normally runs on the Mac. If the state's website refuses the Mac's IP address
(Colorado answered `406` to the Mac's dry scrape on 2026-10-30, and served 233 bills and 1,468 votes to a Fargate
run the same day), run the probe itself as a task instead. It uses the **same task definition the scrapes use**
(`ddp-scrapers`): `RUNNER_SCRIPT` picks the probe, `--fargate` makes it safe to run there, and the probe's own
`--sample-bills N` (stop after N bills, with their votes) and `--max-objects M` (a cap on everything returned) are
the limits (the collector has no cap, so do not run a state through it to "probe" it).

**Work out the request count from the scraper's own walk BEFORE a probe is approved** (OPEN-1648, 2026-12-12): not from the
number of bills named. Without `--only-bills`, `--sample-bills` and `--max-objects` stop the walk once N bills (or M objects) have
been kept. With `--only-bills`, bills that are not listed count toward neither cap, so the scraper keeps walking until every listed
bill has gone by: it is an output filter, and the scraper makes every request it normally makes up to the last listed bill.
The one narrowing (OPEN-1652): when exactly ONE id is listed and the bills scraper has its own `bill_no` argument (New York),
the probe passes `bill_no=<id>`, so no detail or Assembly request is made for any other bill; the scraper still pages the bill list
(1000 bills a page) until it reaches the bill, so a run costs (list pages up to the bill) + 1 detail + 1 Assembly page. For several
bills run one probe per bill. New York's 2026-12-12 probe, approved as about 30 requests, paged its whole 2025 list and made a
detail request plus an Assembly page request per bill: several thousand requests in 41 minutes before it was stopped.
Read the scraper's list paging and per-item requests, write the expected count in the request, and give a stop condition
(a request count read from the request log).

```bash
# AWS keys are loaded from the dev .env in a subshell; the subnets and security group are ddp-sync's cloud_path values.
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  aws ecs run-task --region us-east-1 --cluster ddp-scrapers \
  --task-definition ddp-scrapers --launch-type FARGATE \
  --network-configuration 'awsvpcConfiguration={subnets=[subnet-0fdc71c33a5cb60bc,subnet-0dbb01bb8fd1cd1e8,subnet-087136704d428e5f2],securityGroups=[sg-09346518873d48a08],assignPublicIp=ENABLED}' \
  --overrides '{"containerOverrides":[{"name":"scraper","command":["co","--fargate","--sample-bills","10","--max-objects","200"],"environment":[{"name":"RUNNER_SCRIPT","value":"verify-jurisdiction"},{"name":"RUN_ID","value":"probe-co-20261101"},{"name":"MEMORY_PREFIX","value":"dev-probe-co-20261101"}]}]}' )
```

* **It refuses to start** (exit 3, one line in the log) for Michigan, for `--import`, without `MEMORY_BUCKET`, and
  with `MEMORY_PREFIX` unset or `prod`. Use a throwaway prefix such as `dev-probe-<state>-<date>`.
* **No database, no import.** Gates G (people), H (database rows, session rows) and J (voter-attribution
  resolution, OPEN-261) are reported as skipped.
  **RED is final; a YELLOW is provisional** until the Mac half has run. The task exits 0 once its output is
  uploaded, whatever the colour (a yellow probe is not a failed task); exit 4 means the upload failed.
* **Output:** `s3://ddp-openstates-scraper-memory/<MEMORY_PREFIX>/probe/<state>/<RUN_ID>/` holds `report.md`,
  `result.json` (every gate, the session, the run id, and a hash of each sample file) and `sample.tar.gz` (the
  bounded `_probe/` sample). Not the collector's `working-tier/`, so nothing else can pick it up. `result.json` is
  uploaded **last**: a folder without it is an upload that did not finish, so do not use it.
* **Logs:** CloudWatch group `/aws/ecs/ddp-scrapers` (not `/ecs/ddp-scrapers`), stream
  `scraper/scraper/<task id>`. The `ddp-scraper` IAM user cannot read it (OPEN-215), so unless that has been granted
  the prod agent reads the log and fetches the three files (a read-only request on `notes/ops-handoff`).
* **Saving a few real documents (`--save-documents N`, OPEN-1011).** The probe normally keeps bills and votes, never the
  text pages. For a state whose pages the Mac cannot reach (West Virginia: OPEN-991), add `--save-documents N` to the
  task command (`probe-on-fargate wv --sample-bills 10 --max-objects 200 --save-documents 3 --prefix dev-probe-wv-<date>
  --out probe-wv-<date>`; `--dry-run` prints the task command with the flag). After the bounded scrape the task saves up to
  N documents of each type (HTML, DOCX, PDF) from the sampled bills' version links, first sampled bill first, into
  `_probe/<st>/docs/` as `doc_<bill>__v<version>__<html|pdf|docx>.<ext>`, so they come down in `sample.tar.gz`. Rules: the
  scraper's own client, pacing and user agent; one GET at a time; **at most N x 3 GETs**; **the first refusal, challenge
  page, timeout or empty 200 ends it** (no retry, no further request; a PDF or Word link that answers with a web page
  counts as a challenge); a document over **5 MB** is skipped and counted. `report.md` (gate D's lines) and
  `result.json` (`save_documents`, `documents`: GETs made, files saved with url and size, oversize count, the stop
  reason) say what happened. Only with `--fargate`; default 0 changes nothing (same command, report and `result.json`).
  The `docs/` files are not in the `sample_files` hash list, so `--from-dir` accepts them, and gate C still reads links only.
  **Needs an image built after this change:** an older image stops the task with exit 2 (unknown option).
* **Opening a few pages with a real browser (`--browser-pages URL ...`, OPEN-1206).** For a site whose plain client is challenged (Kansas,
  Cloudflare "Just a moment...", 403 on request 1) but where a real browser may be let through. `probe-on-fargate <st> --browser-pages URL
  [URL ...]` (one state, at most 6 URLs, not with `--save-pages`) makes the task open each page once with the image's headless Chromium, 10 s
  apart, and report status, title, size, challenge wording and the vote counts shown (`browser-pages:` lines in `report.md`, `browser` in
  `result.json`, up to 3 rendered pages in `_probe/<st>/browser/`). The first block ends the run; no click, no challenge solving, no stealth
  setting, no retry. It runs under Ramon's blanket probe approval (probe only: no scrape, no load). Needs an image built after OPEN-1206 (an
  older image exits 2). Example: `probe-on-fargate ks --prefix dev-probe-ks-<date>-browser --sample-bills 1 --max-objects 20
  --browser-pages https://www.kslegislature.gov/ <bill list URL> <a bill URL> <the vote list URL> <a roll-call URL> --dry-run` first. The
  prod agent reads `report.md` and `result.json` as for any probe. **A browser that is let through says the site serves a cloud browser; it
  does not make the scraper work (the scraper is a plain client), and nothing here is a way around a challenge.**
  **Answer line (OPEN-1559).** Each page also gets a `browser-pages: <url>: answer status ..., type ..., content-length ..., bytes ..., first bytes
  ..., kind ..., accept ..., user-agent ..., accept-language ...` line: what the page load itself was answered (`%PDF-1.7` for a real PDF,
  `<!doctype html>` for a JavaScript shell) and the three request headers the browser sent (recorded, never set). A PDF answer is saved as
  `_probe/<st>/browser/page_*.pdf`. **A host the declared site does not list needs `--also-host <host>`** (for example `--also-host iga.in.gov`
  for Indiana's bill-text PDFs): without it the URL is refused before any load. Needs an image built after OPEN-1559.
* **A headed browser and the cookie names it was given (`--browser-headed`, OPEN-1634).** Only with `--browser-pages`. Opens the same pages in a
  headed Chromium on a virtual screen (the image's entrypoint runs the task under `xvfb-run -a` when the flag is in the command) instead of the
  headless one, to see whether a site's WAF (Michigan's Barracuda: `x-bni-fpc`, `x-bni-rncf`, OPEN-1082) issues its cookies to it. Every
  `--browser-pages` page (headed or not) now also gets a `browser-pages: <url>: cookies in the browser after the load: <names or none or not read>;
  failed sub-resource requests: N` line: names only, never a value; the list is the whole browser's, cumulative over the pages loaded so far. Same stop rules, same limits, no click, no stealth. Like `--browser-cookies` it is allowed for a `waf.fargate_safe: false` state such as Michigan (the cookie there is minted on the Mac): that is the test. Needs an image built after
  OPEN-1634 (the `Dockerfile` adds `xvfb` and `xauth`; an older image exits 2 on the unknown option). Example, dry first (rule 18, ONE page):
  `probe-on-fargate mi --prefix dev-probe-mi-<date>-headed --sample-bills 1 --max-objects 20 --browser-pages https://www.legislature.mi.gov/
  --browser-headed --dry-run`; the real run is the same line without `--dry-run`, after the House-rules approval for a live request to that host.
* **Loading a published cookie into that browser (`--browser-cookies`, OPEN-1238).** For Kansas's Michigan-style route (a Mac browser mints the Cloudflare cookie, ddp-sync publishes it,
  the Fargate run loads it; the Mac runs no scrape). `--browser-cookies` (only with `--browser-pages`) makes the task read
  `<MEMORY_PREFIX>/<st>/_cache/<st>_waf_cookies.json` from the memory store (the same `{name: {value, expires}, "_meta": {user_agent}}` file core's CookieProvider
  writes and Michigan's publisher uploads) from THIS run's own prefix, put its unexpired cookies in the browser for the declared site's hosts only, then open the pages as above. No
  file or no unexpired cookie: no page is loaded (a cookie-less load only shows the challenge again). The report names cookies and expiry, never a value; the browser's own
  User-Agent is NOT changed by default (OPEN-1206's no-stealth rule). Tests use a fake file only.
  **`--browser-cookies-ua` (OPEN-1307; Ramon's 2026-12-05 decision, a probe option for Kansas only).** The first Kansas probe (`probe-ks-20261205`) loaded the cookies and still got the
  Cloudflare 403, so Ramon decided to try the minting browser's identity string. With `--browser-cookies-ua` (only with `--browser-cookies`; the launcher and the task both refuse it
  without) the browser context is created with the file's `_meta.user_agent` (a non-empty string) as its User-Agent, and nothing else changes: no other header, no stealth
  setting, no fingerprint change, no retry, no solving service. The report line says `presented to the browser: <the string>` (the string is not a secret), or that the file records
  none (the run then goes on with the browser's own User-Agent), or that no page was loaded. Add it to the launch command in step (2) below for the one UA probe; it needs a scrapers image built after OPEN-1307 and a freshly minted cookie.
  **When a real minted cookie exists** (a request note on `notes/ops-handoff` for the prod agent, probe only, GO 6f58ed0): (1) copy the published file to the probe's own prefix
  `dev-probe-ks-<date>/ks/_cache/ks_waf_cookies.json` (the probe never reads `prod/`); (2) launch from the Mac:
  `probe-on-fargate ks --prefix dev-probe-ks-<date> --out probe-ks-<date>-cookie --sample-bills 1 --max-objects 1 --browser-pages https://www.kslegislature.gov/ https://www.kslegislature.gov/b2025_26/measures/fragment/?per_page=20 --browser-cookies`
  (two pages at most, no retry; `--browser-cookies` is the one way past a `waf.fargate_safe: false` refusal, and the probe's bounded dry scrape still makes its first request cookie-less, one object); (3) prod reads `probe/ks/<run id>/` (`report.md` `browser-pages:` lines): a real page = the route works from Fargate, the challenge again = it does not (Cloudflare ties the cookie
  to address and browser) and OPEN-1226 (the request to Kansas IT) is the way. Nothing here tries to defeat the challenge.
* **Fetching specific pages (`--save-pages URL ...`, OPEN-1021).** For a site that refuses this Mac but answers the cloud
  address and wants the scraper's own headers (Colorado answers HTTP 406 without its browser-like User-Agent and Accept),
  `probe-on-fargate <st> --save-pages URL [URL ...]` (one state, at most 8 URLs, default none) makes the task fetch exactly
  those pages once each after the bounded scrape, through the scraper's own client and the `HEADERS` its module defines,
  into `_probe/<st>/pages/` in `sample.tar.gz`. Rules: only the host of the sampled bills' own source URLs, and, always (also when no bill was sampled, as in Connecticut), the exact host of the
  state's declared site, the `url` in the openstates metadata that the jurisdiction reads (`juris.url`, not the scraper module; OPEN-1089; the report line names where each allowed host came from;
  needs an image built after that change). Another host or a
  ninth URL is refused before any request; **OPEN-1137: `--also-host HOST` (with `--save-pages`, one host, default none) names ONE more host for this run only: the declared site's host without `www.` or a subdomain of it, e.g. `--also-host ftp.ilga.gov` for Illinois (declared `www.ilga.gov`), the legislature's own file repository; anything else (a different site, `notilga.gov`, an IP address, a port, a path) is refused, and the report line and `result.json` (`pages.also_host.refused`) say whether the host was accepted. A refused host is NOT a failed run: every URL on it is refused before any request, one line each, exactly as for any other disallowed host (`probe-on-fargate` can only check the host's shape; the declared-site check runs inside the task). Needs an image built after that change (an older image exits 2 on the unknown option, as for every probe option), and each use still needs Ramon's word per read**); **OPEN-1201: `--max-page-mb MB` (with `--save-pages`, 5 to 40, default 5) raises the size limit of these pages only (Ohio HB 96's version pages are 26-31 MB); needs an image built after that change**; at least 10 s between requests; **a redirect is followed only to one of those hosts (OPEN-1121, Ramon 2026-11-30:
  exact host match, http or https, no `key=`, at most 2 hops, each hop a GET with the same pause that counts against the 8-GET cap; any other
  redirect ends the run)**; the first refusal, challenge, timeout, rate limit, 406 or empty 200 ends it (no retry); a page over 5 MB is skipped and counted. `report.md` has one line per URL
  (status, size, what happened); `result.json` has `save_pages` and `pages`. The files are not in the `sample_files` hash
  list, so `--from-dir` accepts them. `--dry-run` shows the task command with the (shell-quoted) URLs. **Needs an image
  built after this change** (older image: exit 2). **OPEN-1417: PDFs and text files are saved too.** A page whose answer is a PDF
  (`Content-Type: application/pdf`, or a body that starts `%PDF`) or `text/plain`, `text/csv`, `application/json`, `text/xml` or
  `application/xml` is saved as the raw bytes the site sent, next to the HTML pages in `_probe/<st>/pages/`, as `page_<url path>.pdf`
  (`.txt`, `.csv`, `.json`, `.xml`); HTML (and any other type) behaves as before. No new option and no change to `probe-on-fargate`; same
  one GET per address, same 10 s gap, same hosts (`--also-host`), same 8-page limit, same stop at the first refusal. A PDF answer that is
  not a PDF (an error or challenge page under a PDF link) ends the run like any other refusal. `report.md` and `result.json` (`pages.saved`
  and `pages.pages`) give each page's content type, byte length and `sha256`, never a request header, cookie or key. **A file over the
  size limit (5 MB; `--max-page-mb 5..40` raises it for `--save-pages`) is not saved and not cut short:** its line says `skipped: over N MB`
  with its size and type, and `pages.skipped_oversize` counts it. The cap bounds what is stored, not what is downloaded: the whole answer is read into the task's memory before that check
  (the client has no streaming, as before this change), so use `--max-page-mb` only for a file you know is large (a multi-hundred-page journal PDF can pass 5 MB).
  `sample.tar.gz` is the whole `_probe/` folder with no size limit of its own (S3 takes it in one `put_object`); a PDF is already
  compressed, so the tarball grows by about the PDF's size (8 pages at the 5 MB limit: up to about 40 MB; at 40 MB, up to 320 MB, built in the
  task's memory, so keep big caps to one or two pages). **The saved files are UNTRUSTED data from a website:** un-tar `sample.tar.gz` into a
  new, empty folder, never open or run anything in it with a tool that executes code, and read text or JSON with `python3 -I` from a different
  directory (a PDF is read with `pdftotext`, not opened in a viewer that runs scripts). Colorado, after that image (a Mac command only Ramon runs):
  `( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; probe-on-fargate co --sample-bills 10 --max-objects 400 --save-pages
  https://leg.colorado.gov/bills/HB26-1033 https://leg.colorado.gov/bills/SB26-080 https://leg.colorado.gov/bills/HB26-1410
  https://leg.colorado.gov/bills/HB26-1325 https://leg.colorado.gov/bills/HB26-1226 --prefix dev-probe-co-pages-<date>
  --out probe-co-pages-<date> )`.
* **A list of up to 60 bills' status pages (`--save-bill-pages FILE`, OPEN-1096).** For the states where line 15b was
  authorized (saved raw pages first, then at most 60 GETs per state): `probe-on-fargate <st> --save-bill-pages FILE` (one
  state, never `--all`; default none). FILE is UTF-8, one absolute URL per line taken from api-v3's `sources`; blank lines and
  `#` lines (a `# <st> <session> run <n>` header) are ignored; more than 60 URLs is refused before launch. The task asks each URL
  once through the state's own scraper client and headers, **2 s apart**, only on a host named by the sampled bills' own
  sources, following a redirect only to that same host (at most 2 hops, each a GET and a 2 s pause counted against the 60-GET cap, OPEN-1121), no retry, and **stops at the first refusal, challenge, 406, timeout, rate limit or empty
  200** (later URLs are "not requested"); a URL with `key=` in its query is refused (the report never shows it); a page over 5 MB is
  skipped and counted. Pages are in `_probe/<st>/bill-pages/` in `sample.tar.gz`; `report.md` has one `bill-pages:` line per URL
  plus the GET total and stop reason; `result.json` has `save_bill_pages` and `bill_pages`. `--dry-run` shows the task command.
  The list travels inside the task command (ECS allows 8192 characters for the overrides; 60 URLs of about 120 characters
  use about 7600); a list that does not fit is refused before launch: split it into two runs. Not combinable with
  `--save-pages`. **Needs an image built after this change** (older image: exit 2). Mac command (Ramon runs it):
  `( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; probe-on-fargate <st> --sample-bills 10 --max-objects 400
  --save-bill-pages <list file> --prefix dev-probe-<st>-billpages-<date> --out probe-<st>-billpages-<date> )`.
* **A past or given session (`--session SESSION`, OPEN-1686).** `probe-on-fargate <st> --session 114 ...` dry-scrapes that session
  instead of the one `verify-jurisdiction` picks (it is that tool's own `--session`, passed through; one state, a plain identifier
  such as `114`, `2025R`, `2027-28`; anything else is refused before launch). All limits are unchanged and `--dry-run` shows the
  command. Work out the request count from the scraper's own walk for that session before asking for a go (see the probe
  request-count paragraph above). Gate I is NOT narrowed by it: it still dry-scrapes up to two OTHER active sessions (every active session but the one named) with the same bounded sample, so count those requests too (the Arkansas ticket's gate-I skip is a separate piece).
* **The bodies the scraper itself was given, GET and POST (`--record-responses N`, OPEN-1107).** For a form-driven site where
  no URL addresses a bill (Rhode Island's status.rilegislature.gov: the scraper reaches each bill with a POST):
  `probe-on-fargate <st> --record-responses N` (N 1 to 40; default 0 = nothing changes; N above 40 is refused before launch).
  The dry scrape runs as usual; **no extra request is made**. The first N answers with status 200 and a non-empty body, in the
  order they arrived, are saved to `_probe/<st>/responses/response_<nnn>_<GET|POST>_<path>.body` in `sample.tar.gz`; a body over 5 MB is
  skipped and counted. Recorded: method, host, path, status, size. **Never recorded:** request headers (the key header of key
  states), request form data, query values (the path alone; a `key=`/`token=`/`apikey=`/`api_key=` value in a path is blanked).
  **A refusal is saved too (OPEN-1127).** When the scraper's own request *raises* an HTTP error (a 403, 429 or 5xx), the answer is
  saved as `error_<nnn>_<METHOD>_<path>.http` in the same folder: the status line, only the headers `Content-Type`, `Content-Length`,
  `Server`, `Retry-After`, `Location` (cut to scheme, host and path: no userinfo, query or fragment) and `Date`, a blank line, and the first 64 KB of the body. Its
  own cap is 5 (apart from N); more are counted, not saved. The scraper sees the same exception as before. A timeout or connection
  error has no answer and saves nothing. `Set-Cookie`, `Cookie`, `Authorization` and anything named key or token are never saved.
  **Gate A's session-list call is covered too (OPEN-1130):** `get_session_list()` runs before the dry scrape and outside the scraper's request method (Illinois'
  403 happens there), so gate A saves its refusal itself with the same rules into the same folder; the cap of 5 is shared with gate D's, gate A's error line is
  unchanged, and gate A's details get a `responses:` line naming the saved file. Only gate A makes the scraper's own request before gate D.
  The body is saved as the site sent it, unredacted (a server can echo what it was sent, such as the task's egress address): read it before sharing. **Needs an image built after OPEN-1130.**
  **FTP data ports (OPEN-1134).** A `--fargate` probe of a state that reads FTP (Texas) also records which passive-mode data ports the server named, so a
  firewall rule can be narrowed to what it uses. No option: gate D's report gets one line `ftp data ports (OPEN-1134): N data connection(s), K distinct
  port(s), min A, max B, ports [...]` (the list only when 50 or fewer distinct) and `result.json` gets `ftp_data_ports`; both only when a data connection was
  made. Port numbers only: the address in the server's reply is never recorded. Read it with the prod agent's next read of that probe. **Needs an image built
  after OPEN-1134.** Decision rule for Texas (OPEN-1113): all ports in one band -> narrow the rule to that band plus a margin; spread over the range -> keep 1024-65535.
  `report.md` has one `responses:` line per saved response plus a count line; `result.json` has `record_responses` and `responses`.
  The body is what the site sent: check a saved page for a session token before sharing it. Only the dry scrape's requests are
  recorded (not `--save-pages` / `--save-documents` fetches). **Needs an image built after this change** (older image: exit 2).
  Mac command (Ramon runs it): `( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; probe-on-fargate ri
  --sample-bills 3 --max-objects 100 --record-responses 10 --prefix dev-probe-ri-responses-<date> --out probe-ri-responses-<date> )`.
* **Finish on the Mac** (people loaded first, onboarding order rule 1):

```bash
mkdir probe-co && cd probe-co      # a fresh, empty folder per run; put report.md, result.json and sample.tar.gz here
tar -xzf sample.tar.gz             # creates _probe/
source ~/Developer/repos/ddp-open-states-dev/activate-dev.sh
verify-jurisdiction co --from-dir . [--import]
```

  `--from-dir` takes gates A, B and D from the Fargate run and runs C, E, F, G, H, I and J here against the
  downloaded sample (I compares the vote-key files, J queries the database for the same sessions -- OPEN-261's
  voter-attribution resolution check; neither scrapes). It refuses a folder whose bill and vote files
  are not exactly the ones `result.json` lists (a leftover from another run, an edited or missing file). `--import`
  works as on any Mac run: the people guard, session rows, dev database only.
* **Deploying it:** the probe is one more file in the image (`Dockerfile`'s `COPY` line), so it needs the image
  rebuild and new task-definition revision described above. One family serves every state, so that revision moves
  all of them at once; follow that section's checks.

### Probing many states at once (OPEN-460)

`probe-on-fargate` launches the probe as one task per state, all at the same time, and reads back how they ended. It
needs an image built after OPEN-459 (the probe's `--max-objects` option); on an older one every task stops with exit 2.

```bash
cd ~/Developer/repos/ddp-open-states-dev && source activate-dev.sh      # the scrapers directory comes from this
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate --all --dry-run )                                    # list the states; launches nothing
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate --all --out probe-all-20261101 )                      # launch them
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; \
  ./probe-on-fargate --status --out probe-all-20261101 )                   # how each task ended
```

* **What `--all` launches:** every directory under `openstates-scrapers/scrapers` with a bills scraper, **not
  Michigan** (refused by the probe), with `usa` passed as `us`. Recount before a big run: it is the code in the dev
  checkout, not a list.
* **Canary one state first** (`./probe-on-fargate co --out probe-co-canary`, then `--status`): it shows that the
  rebuilt image, the permissions and the command all work before 55 tasks depend on them.
* **Records and reruns:** `launched.json` in `--out` is written before the first launch and after every task, so an
  interrupted run still lists what it started. It is never overwritten: a rerun into the same `--out` is refused;
  use another `--out`. The record is claimed (created, exclusively) before the first launch, so two runs cannot share
  an `--out`. Each launch carries an ECS idempotency token made from the prefix and the run id, so a retry after a
  timeout that hid a success does not start a second task. **To recover an interrupted launch** (a task ECS accepted
  whose id never reached the file), rerun the same command with the **same `--date`** (and prefix) and a **new
  `--out`**: states already started come back with their task ids, nothing is started twice. States are
  lower-cased, `usa` becomes `us`, and repeats are dropped.
* **Waves:** 20 tasks at a time with a 30-second pause (`--wave`, `--wave-pause`). A state Fargate could not place
  (`failures` in the answer) is retried once after the last wave; one still not placed is listed as NOT LAUNCHED and
  the command exits 1. The account's Fargate vCPU quota is not known; each task is 1 vCPU.
* **Where it writes:** each task under `dev-probe-all-<date>/probe/<state>/probe-<state>-<date>/` in the memory
  bucket. Never `prod` (refused). No database.
* **Which image ran:** each task's task-definition revision is recorded and `--status` prints it, flagged MIXED if
  the active revision changed during the launch.
* **Exit codes (`--status`):** 0 finished and uploaded; 2 an option the image does not know (rebuild); 3 refused to
  start; 4 upload failed. Still-running tasks are counted, not waited for: run `--status` again.
* **Do not launch a state at the moment its scheduled scrape runs** (WA daily 02:30 UTC, USA daily 03:00 UTC, the
  Sunday 02:00 UTC batch). The probe makes only a few requests, but one state's site should not see both at once.
* **Reading the results:** the prod agent reads every task's log and commits each state's `report.md`,
  `result.json` and `sample.tar.gz` (a read-only request on `notes/ops-handoff`); then finish the states that matter
  on the Mac with `--from-dir`, as above. Once a state's `result.json` is committed, `new-jurisdiction <st>
  --from-probe <that folder>` turns it into the Stage 0 manifest entry (OPEN-461) instead of a hand edit — see
  "Adding a jurisdiction, or enrolling one in a feature" below and PRIMITIVES.md.

## California on Fargate: the timed trial (OPEN-1017)

California was left out of onboarding on 2026-10-31 (OPEN-471) because its scraper needs a MySQL database loaded with the
Legislature's public data and the cloud task has none. The trial tests the smallest fix: **MariaDB inside the task**, built on
the live scraper image, loaded at run time and gone when the task ends. Nothing is hosted, and no other state is affected.

**What is read** (2026-11-30). The Legislature publishes `downloads.leginfo.legislature.ca.gov`: a `pubinfo_daily_<day>.zip` of
about 1.1 GB (all current-session data except the code tables, refreshed once a day around 21:20 UTC), the loader kit
`pubinfo_load.zip` (15 KB), and small Monday-to-Saturday increments. The load scripts are MySQL-only. We run every state daily in
session and weekly out of session, so a daily California run would download about 1.1 GB. Upstream Open States runs California in
4 GB and 0.5 vCPU on its own infrastructure; that is a hint, not our measurement.

**Since OPEN-1131 California is part of every release.** `deploy-scrapers-image.sh` (the one release command, "Deploying a Fargate image
change") also builds `Dockerfile.california` on the shared image it just built, runs `check-california-image.sh` on it, pushes it as
`ddp-scrapers:ca-<tag>` and registers the family `ddp-scrapers-ca` (a copy of the new `ddp-scrapers` revision with the California
size, 2 vCPU / 8 GiB / 50 GiB temporary disk; never the database login). If California's checks fail, nothing from that run is pushed
or registered. The family is registered with the others but launched by nobody until ddp-sync is told to use it for California
(SYNC-217). `deploy-california-trial.sh` below remains the way to make a one-off trial image (family `ddp-scrapers-ca-trial`); it shares the
same checks. Rollback lines for all three families are printed at the end of the release. The release is gated, not transactional: every check (the shared image's and California's) completes before the first push, and the registrations come last, California's first; after a failed push nothing is registered, and after a failed registration the printed rollback lines undo the earlier ones. Re-running is safe: the next run takes the next free tag.

California's database load picks its file from the run's session (OPEN-1689): `session=20252026` loads `pubinfo_2025.zip` (the whole 2025-26 session), no session loads only the newest daily file. The task log's `TRIAL download_args=` line says which.

**Not yet done (needs Ramon's go on OPEN-1017):** every step below that pushes, registers or launches. `BUILD_ONLY=1` builds and
checks the image on the test Docker VM and pushes and registers nothing.

1. **Build, check, push, register** (a person, on the Mac, after the PR is merged):

   ```bash
   bash ~/Developer/repos/ddp-open-states/deploy-california-trial.sh            # build + check + push ca-trial-N + register
   BUILD_ONLY=1 bash ~/Developer/repos/ddp-open-states/deploy-california-trial.sh  # build + check only
   ```

   It uses the **test** Docker VM only (OPEN-860), builds `Dockerfile.california` on whatever image the `ddp-scrapers` family runs,
   and registers a **new** family `ddp-scrapers-ca-trial` (default 2 vCPU, 8 GiB, 50 GiB temporary disk; change with
   `CA_TRIAL_CPU`, `CA_TRIAL_MEMORY`, `CA_TRIAL_STORAGE_GIB`). The shared families `ddp-scrapers` and `ddp-scrapers-db` are not
   read for writing or changed; the trial family never holds the database login.

2. **Run once, cheap first: the probe on California** (the same path as every state's probe; no database of ours, nothing written
   outside its own `MEMORY_PREFIX`):

   ```bash
   aws ecs run-task --region us-east-1 --cluster ddp-scrapers --launch-type FARGATE --task-definition ddp-scrapers-ca-trial \
     --network-configuration 'awsvpcConfiguration={subnets=[subnet-0fdc71c33a5cb60bc,subnet-0dbb01bb8fd1cd1e8,subnet-087136704d428e5f2],securityGroups=[sg-09346518873d48a08],assignPublicIp=ENABLED}' \
     --overrides '{"containerOverrides":[{"name":"scraper","command":["ca","--fargate","--sample-bills","50","--max-objects","500"],"environment":[{"name":"RUNNER_SCRIPT","value":"verify-jurisdiction"},{"name":"RUN_ID","value":"ca-trial-1"},{"name":"MEMORY_PREFIX","value":"dev-ca-trial"}]}]}'
   ```

   The subnets, security group and launch shape are the ones `probe-on-fargate` uses. Then, if the probe is clean, a full bills
   collection (`RUNNER_SCRIPT=cloud_collector.py`, command `["ca","session=<current session>"]`, a `MEMORY_PREFIX` that is not
   `prod`); the session spelling California uses is **not verified** and is read from the probe's report.

3. **Read it** (the prod agent: the scraper login cannot read logs or the bucket): the task's log lines that start with `TRIAL `
   (database start seconds, the downloads server's answer, download and load seconds, disk used and free, peak memory, scrape
   seconds and exit code, total seconds), and the probe's `report.md`/`result.json` under the `MEMORY_PREFIX`. One request note,
   read-only. Record them on OPEN-1017 and give the recommendation its acceptance asks for: fits as is, needs a prepared copy of the
   database on S3 or persistent storage, or needs the Postgres port.

4. **Clean up** after the numbers are recorded: deregister the trial family's revisions
   (`aws ecs deregister-task-definition --task-definition ddp-scrapers-ca-trial:<n>`) and delete the `ca-trial-N` image tag.

**What the trial costs and asks.** One run is Fargate time for the task (at list prices, roughly a dollar or less for a few hours at
the default size; not measured) and **one ~1.1 GB download from the Legislature's server**, plus a HEAD request and a 15 KB download
of the loader kit. The database listens on 127.0.0.1 inside a task with no inbound access, has no password, and disappears with
the task.

## Development / testing environment (`ddp-open-states-dev`)

**Never edit code or switch branches directly in this checkout while a scrape is running anywhere**
(`ps aux | grep run-scrape`, or check `/tmp/ddp-openstates-scrapes/` for live PID markers). There's
exactly one production checkout of `openstates-core`/`openstates-scrapers`, shared by every
jurisdiction's scrape — no per-jurisdiction isolation, and `apply-local-patches.sh`'s worktree lock
only guards against a full patch *rebuild*, not a direct file edit. Found the hard way 2026-07-24:
editing `run-scrape.sh` while an 11+ hour FL backfill was actively executing that exact file risked
corrupting it (bash reads running scripts incrementally from disk — caught and reverted in time, no
actual damage, but it was a close call, not a safe-by-design system).

**The fix: a fully separate checkout at `~/Developer/repos/ddp-open-states-dev`.** Same repo,
same nested `openstates-core`/`openstates-scrapers`/`people` structure, but its own venv and its
own Postgres database — completely isolated from production, safe to edit/test at any time
regardless of what's running in this repo.

```bash
cd ~/Developer/repos/ddp-open-states-dev
source activate-dev.sh          # NOT activate.sh — sets isolated paths, see below
os-update fl --scrape bills session=2026F --cachedir "$CACHE_DIR" --datadir "$SCRAPED_DATA_DIR"
os-update fl --import --cachedir "$CACHE_DIR" --datadir "$SCRAPED_DATA_DIR"
os-text-extract archive fl      # Phase 1 bill-document archiving, PLAN-bill-document-provenance.md
```

What `activate-dev.sh` isolates, all under the dev checkout, never touching production paths or
`/Volumes/DDP-HOT`:

| Var | Dev value |
|---|---|
| `DATABASE_URL` | `openstates_dev` database — **same Postgres container** as production (`:5433`), different DB name, so no second container is needed for full data isolation |
| `CACHE_DIR` / `SCRAPED_DATA_DIR` | `ddp-open-states-dev/openstates-scrapers/_cache` / `_data` |
| `ARCHIVE_ROOT_DIR` | `ddp-open-states-dev/_archive_scratch` — a scratch dir, not the real archive |
| `OS_VENV` / `PATH` / `OS_*` | the dev checkout's own `.venv` |

**Not wired into any scheduler** — no launchd plist, no `ddp-sync` job. Purely for manual/
interactive use. **Corrected 2026-07-29 — stale since 2026-07-25:** this used to say `openstates-core`
in this checkout "currently sits on the `phase1-bill-provenance` branch." That branch was deleted
everywhere the same day the archive feature (Phase 1/2 of `ddp-infra/PLAN-bill-document-provenance.md`)
merged to production `main` via `cherry-pick-line` — the feature no longer needs a dedicated branch
to test, since it's live on `main` like everything else. This checkout has since become the general
`ddp-open-states` working checkout for ongoing engineering (per its own `CLAUDE.md`'s
PR-before-production rule), not a narrow Phase-1-only sandbox — check `git branch --show-current`
in each nested repo before assuming what's checked out; don't rely on this doc naming a specific
branch, since whatever's here will drift again the moment someone switches it for other work.

**Rebuilding the dev venv from scratch:** follow the same recipe as the production venv above
(`"$(uv python find 3.13)" -m venv .venv && pip install 'pip<24.1' && pip install --no-deps -r requirements-openstates.txt`).
On Python 3.13 `pip install --no-deps -e openstates-core` works normally (checked 2026-11-13, OPEN-515).
The workaround below is history from the old Python 3.9 venv, where that install failed on its pip/setuptools combination —
the build subprocess can't see `setuptools` even though it's installed (`--no-build-isolation` just
trades it for a missing-`poetry` error instead). Worked around 2026-07-24 by hand-creating what a
successful editable install would have produced:

```bash
# Editable-install marker (adds openstates-core/ to the venv's import path):
echo "$PWD/openstates-core" > .venv/lib/python3.13/site-packages/openstates.pth

# Console-script wrappers -- one per [tool.poetry.scripts] entry in openstates-core/pyproject.toml
# (os-update, os-initdb, os-text-extract, os-people, os-committees, os-scrape, os-validate,
# os-relationships, os-update-computed, os-dbmakemigrations, os-us-to-yaml, os-people-repo-update).
# Each is a 7-line file -- copy the exact template from production's .venv/bin/os-update
# (production's install succeeded when the venv was first built, so its wrappers are the reference).
```

### `os-text-extract refresh-extraction` — retroactive re-extraction after an extractor fix

Neither `reextract` (filters to `is_error=True`) nor `recompute_diff_order` (recomputes from
already-stored `raw_text`) can make an extractor bug fix retroactive — the documents an extractor
fix targets typically extracted "successfully," just badly, so `reextract` skips them, and
`recompute_diff_order` would just recompute diffs from the same bad text. `refresh-extraction`
exists for exactly this: it walks bill by bill, re-extracts every document whose current extractor
output differs from what's stored, and only then recomputes that bill's diffs (order matters —
recomputing while any version still holds stale text reproduces the problem for that hop). Dry-run
by default (`--commit` to write), idempotent, reads only from the local archive (no re-fetching).

```bash
os-text-extract refresh-extraction ut              # dry run — reports counts, changes nothing
os-text-extract refresh-extraction ut --commit      # the real backfill
os-text-extract refresh-extraction all -n 50        # limit to 50 bills, for testing
```

**Run for real against production 2026-08-29** (OPEN-210/211/212, after the XML/WA-HTML
structure-aware extraction fix): Utah (1,021 bills / 3,100 documents), Washington (3,411 / 5,818),
United States (37,672 / 44,723) — zero documents refused in any of the three. One residual, recorded
rather than chased: 5 US documents (4 bills) have a `sha256_hash` from archive time but no
`archive_location`, so there is nothing local to re-extract from — verify directly in Postgres
(`select count(*) from ddp_bill_version_document where media_type in ('text/xml','text/html') and
not is_error and raw_text != '' and position(chr(10) in raw_text) = 0`) rather than trusting the
command's own summary line, which is exactly how that residual was caught.

Verify the same way as production: `.venv/bin/python -c "import openstates; print(openstates.__file__)"`
must point at the dev checkout's `openstates-core/`, not `site-packages`.

**Initializing the dev database** (only needed once, or after a wipe):

```bash
docker exec ddp-openstates-postgres-1 psql -U openstates -d openstates \
  -c "CREATE DATABASE openstates_dev OWNER openstates;"
source activate-dev.sh && os-initdb
```

---

## Scraper state

Scrapers run from `Digital-Democracy-Project/openstates-scrapers` fork `main` (formal org fork
as of 2026-07-03). `apply-local-patches.sh` no longer touches the scrapers — fork `main` IS the
patched state.

**Day-to-day workflow:**
- New fix: `git checkout -b feat/my-change` → PR to fork `main`
- Upstream sync (OPEN-336, plan §8): ddp-sync's daily `fork_upstream_check` job (01:30 UTC, Mac only, needs
  `FORK_UPSTREAM_CHECK_ENABLED=true`) tells #automation-errors when a fork lacks an upstream commit older than
  3 days, and writes `logs/fork-upstream-status.json` for the agent to read; run it by hand with
  `POST /trigger/openstates-scrape/fork-check`. Live since 2026-10-13; check it is registered with
  `curl -s localhost:8001/ddp-sync/v1/schedule | grep fork_upstream_check` (it must not depend on
  `OPENSTATES_SCRAPE_ENABLED`, which is false on the Mac). The trigger needs the service's API key. To test Slack delivery, send a labelled TEST message through `ddp_sync.slack_alerts.post_alert`, loading the token the way `scripts/start-ddp-sync.sh` does (from `ddp-agents/.env`; ddp-sync's own `.env` has none). Tested 2026-10-13: it arrived as CodeBot in #automation-errors.
  The dev-side agent prepares and tests a catch-up PR (branch `catchup-<fork>-<date>`, real merge commit, daytime,
  after the plan §5.B smoke test); Ramon reviews before it is merged; limit one week from the first report. If there
  are conflicts, branch from `main`, `git merge upstream/main`, resolve (`poetry.lock`: take upstream's, re-lock with
  our `pyproject.toml`, except core while OPEN-348 (Python 3.13) is open: core keeps our lock), PR into `main`.
  Preview conflicts read-only with `git merge-tree --write-tree --name-only --no-messages origin/main upstream/main`.
- `people` (plan §8.3): fork `main` = upstream + carried fixes. The same daily check covers it; the catch-up PR
  runs `Lint YAML` (yamllint, `os-people lint` per changed state, duplicate-person and role-date checks); on a
  `catchup-*` branch a dead link in upstream's own data only warns. A carried fix goes in through a fork PR with a green
  `Lint YAML` and `Upstream-PR:` / `Source:` trailers (blank line before them); never put "fix", "close" or "resolve"
  (or fixes, fixed, closes, closed, resolves, resolved) directly before an upstream reference in a PR body or commit
  message (GitHub would close the upstream PR when ours merges). Hosts switch remotes once with the plan's aborting,
  self-restoring script (`origin` = fork, `upstream` = public); rollback is `git remote rename origin ddp && git remote
  rename upstream origin`, `git branch --set-upstream-to=origin/main main`, `git reset --hard <previous HEAD>`.
  No sync tokens or Environment secrets are used.
- Upstream contribution: branch off `upstream/main`, cherry-pick the commit, PR to `openstates/openstates-scrapers`

### DDP commits on fork main (newest first)

| SHA | Description | Upstream target |
|---|---|---|
| `PR #8` | fix: pass House bioguide / Senate lis_id through as a resolvable vote identifier ([PR #8](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/8), **merged 2026-07-26**). Companion to `openstates-core` PR #2 and `ddp-open-states` PR #12 — fixes OPEN-2 (VoteBot's inflated "Unknown/Other" vote-party bucket) | upstream PR candidate |
| `PR #7` | fix(fl): scrape bills incrementally instead of batching the whole session ([PR #7](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/7), merged 2026-07-25) | upstream PR candidate |
| `PR #6` | fix(fl): don't crash the scrape when a vote's tally can't reconcile ([PR #6](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/6), merged 2026-07-23) | upstream PR candidate |
| `PR #5` | fix(fl): refresh flhouse.gov WAF session so long scrapes keep collecting House votes (branch `fix/fl-house-waf-session-refresh`, [PR #5](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/5), **merged 2026-07-18**). Supersedes the crash-avoidance in `565804c` — see "Florida House votes vanish on long scrapes" below | **upstream PR opened 2026-08-05** ([openstates/openstates-scrapers#5751](https://github.com/openstates/openstates-scrapers/pull/5751), OPEN-27) |
| `PR #4` | fix(va): skip not-yet-started sessions in `get_session_list` ([PR #4](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/4), merged 2026-07-13) | upstream PR candidate |
| `PR #3` | fix(va): guard `add_versions` against non-dict API responses ([PR #3](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/3), merged 2026-07-13) | upstream PR candidate |
| `PR #2` | fix(az): don't emit `VoteEvent`s for actions with no recorded vote ([PR #2](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/2), merged 2026-07-11) | upstream PR candidate |
| `PR #1` | feat(mi,wa): emit roll-call number into vote extras ([PR #1](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/1), merged 2026-07-11) | upstream PR candidate |
| `44db0a7` | fix(fl): don't crash the whole scrape on a doubled "final action:" PDF line (`UpperComVote`, `bills.py:614` — `re.split` → 2-tuple unpack `ValueError`; inherited upstream). Killed the FL 2023 historical backfill | upstream PR candidate |
| `807fa57` | fix(classifier): correct motion classification bugs across UT, VA, MI, FL, WA | Phase 3A |
| `65363ef` | fix(va): deduplicate bills from LIS API response | Phase 3A |
| `b7dfd2b` | feat: YAML-driven motion passage classification (all 8 jurs) | Phase 3A |
| `e6dce3c` | feat(ma): re-enable house and senate vote scraping | Phase 3A |
| `50422a9` | feat(va): add start= incremental filtering | Phase 3B |
| `58f006f` | feat(az): add start= incremental filtering | Phase 3B |
| `c211b35` | feat(ma): add start= incremental filtering | Phase 3B |
| `2c1d7a0` | feat(ut): add start= incremental filtering | Phase 3B |
| `8db6514` | feat(mi): add start= incremental filtering | Phase 3B |
| `5d6644b` | feat(wa): add start= incremental filtering | Phase 3B |
| `3295ea4` | feat(fl): add start= incremental filtering | Phase 3B |
| `6d5ce6d` | fix(usa): correct start= datetime format string | Phase 3B |
| `565804c` | FL: don't let flhouse.gov bot detection crash the scrape (crash-avoidance only — never recovered House votes; superseded by PR #5) | Phase 3A |

### `apply-local-patches.sh` (openstates-core and openstates-scrapers)

Run periodically (ddp-sync's nightly `openstates_patch_refresh` job) or whenever someone's
already touching either repo. Both repos are now formal forks — a plain `git checkout main &&
git pull origin main`, same as any other fork. The scrapers block moved to this model in
`8cca7a2` (2026-07-03); core followed 2026-08-01 (below).

**openstates-core retired the cherry-pick-line model 2026-08-01** (`PLAN-fork-management.md`
§6, "drop the cherry-pick-line model entirely and just become a clean fork like
openstates-scrapers"). From 2026-07-25 to 2026-08-01, DDP-only commits for `openstates-core`
landed on a standing `cherry-pick-line` branch, range-picked onto a freshly rebuilt
`local-patches` branch on every refresh — the editable install actually imported
`local-patches`, never `main` directly. Retired because upkeep cost kept exceeding the "cheap,
one commit" premise that justified it: a frozen local ref silently missed two merged PRs
(2026-07-27), `git cherry-pick` crashed on an ordinary merge commit (2026-07-27), and a PR
merged to the wrong base branch went unnoticed until the next rebuild (2026-07-26, see
`notes/openstates-core-cherry-pick-line-targeting-20260726.md` for that incident specifically —
kept for historical record; the targeting gotcha it describes no longer applies now that both
repos use the same plain-fork convention). The last three DDP fixes (core PRs #3, #5, #6) had
already started merging straight to fork `main` in practice, ahead of the docs catching up.

**Remote convention, now identical for both repos:** `origin` = the DDP fork
(`Digital-Democracy-Project/openstates-{core,scrapers}`), `upstream` = the real project
(`openstates/openstates-{core,scrapers}`). `openstates-core`'s remotes were renamed to match
2026-08-01 (previously `origin` = upstream, `ddp` = fork — the opposite of `openstates-scrapers`'
existing convention, itself a minor contributor to the wrong-branch-targeting confusion above).

**Historical: fixes merged via the retired `cherry-pick-line` route** (kept for record; already
part of fork `main` since 2026-08-01, no action needed):

| PR | Description | Status |
|---|---|---|
| [core PR #1](https://github.com/Digital-Democracy-Project/openstates-core/pull/1) | fix(archive): match FL scraper's retry settings for the document downloader | merged 2026-07-26 |
| [core PR #2](https://github.com/Digital-Democracy-Project/openstates-core/pull/2) | fix: resolve vote records by bioguide/lis identifier before falling back to name match (OPEN-2, companion to scrapers PR #8 / ddp-open-states PR #12) | merged 2026-07-26 (retargeted from `main` to `cherry-pick-line` before merge) |
| [core PR #3](https://github.com/Digital-Democracy-Project/openstates-core/pull/3) | fix(archive): detect bot-block/CAPTCHA pages before archiving them as real documents | merged 2026-07-28, direct to fork `main` |
| [core PR #6](https://github.com/Digital-Democracy-Project/openstates-core/pull/6) | OPEN-19: Barracuda-cookie-reuse fetcher for Michigan WAF bypass | merged 2026-08-01, direct to fork `main` |

### Upstream issues

| Issue | State | Description |
|---|---|---|
| #5697 | MI, FL, VA | Pagination overlap / API duplicates → `--allow_duplicates` on import for all three in `run-scrape.sh`; VA scraper-side dedup also added in `65363ef` |

### Recently merged upstream

| PR | Merged | What it fixed |
|---|---|---|
| #5696 | 2026-06-15 | MI House votes: regex mismatch + tab-separated names |
| #5695 | 2026-06-16 | UT 2025+ votes: `yield from` fix, XPath fix, duplicate vote identifier fix |

**On #5695 and OPEN-67 (added 2026-08-13):** this PR fixes a *missing-votes* bug (2025+
API-rendered UT bills emitted zero votes before the `yield from` fix) -- it is **not** confirmed
to be, and structurally could not have been, the fix for the separate House/Senate
chamber-assignment swap OPEN-67 investigated (2026-03-05–2026-04-26, `ddp-broker-py`'s dev DB).
The dead code this PR fixed produced no votes at all before it merged, so it can't have produced
wrong-chamber ones either. Full git archaeology across `openstates-scrapers` and
`openstates-core` found no reversed-then-fixed chamber mapping anywhere in either repo's history
for this window -- see `notes/open-67-utah-chamber-swap-investigation-20260813.md`. Don't cite
this PR as the chamber-swap fix without reading that note first.

---

## Incremental scraping

**The watermark moves only after a good load (SYNC-226, 2026-12-03).** The cloud collector no longer publishes `<key>.ts`. It stages the watermark with its run (`working-tier/<source>/<run>/_pending/<key>.ts`, outside the manifest's objects, written before the manifest) and `cloud_loader.py` publishes it as the real `.ts` only after a good import, and only if it is newer than the published one (a late manual load of an older run never moves it back). Before this, a load that failed after a good collect left the watermark advanced and the next incremental run skipped the never-loaded bills (every `start_filter` state). A failed load now leaves the old watermark, so the next run covers the same window again; the first-ever run gets a watermark only from its load. **On deploy no existing watermark is rewritten.** Mixed versions: the protection exists only once the NEW COLLECTOR image is live; until then the old collector still publishes `.ts` itself and the old hole remains (no new risk). A new collector with an old loader never advances `.ts` (a bigger window each run, or a full walk if there is none: slower, never a skipped bill), so deploy the loader first (the scrapers image for Fargate loads; the Mac checkout for Mac-side loads) and the collector image with or after it; do not run old and new collectors for one state at the same time. An old collector's run, loaded by the new loader, finds nothing staged ("watermark none") and changes nothing. Promotion runs inside the loader's per-key import lock (cloud_loader.main), so two loads of one key cannot interleave; it publishes only after os-update exits 0. **The watermark's value is when the collect STARTED (SYNC-227)**, not when it ended: the next incremental run covers everything from that cutoff, so a bill read early in a long walk (Minnesota: 3 days) and changed later in the same walk is still inside the next window. The next window is larger by the length of the run before its watermark (lock wait, hydrate and scrape), once, and never smaller; no stored watermark is rewritten. The Mac-side `run-scrape.sh` also writes its watermark at the end of its run (`date -u` after the import): the same issue applies there, not changed here. A load that fails is still recovered by hand: `cloud_loader.py <source> <run-id>` loads that exact run and then publishes its watermark.

After each successful import, `run-scrape.sh` writes a UTC timestamp to
`logs/last-run/<key>.ts`. On the next run it reads this file, subtracts 1 hour
as a safety overlap, and passes `start=<timestamp>` to `os-update`. Each scraper
skips bills whose last-action date is ≤ the cutoff.

### Timestamp files

```
logs/last-run/
  fl_session_2026.ts          # last successful FL 2026 regular import
  fl_session_2026D.ts         # FL 2026D special
  fl_session_2026E.ts
  fl_session_2026F.ts
  wa.ts
  usa_session_119_chamber_lower.ts
  usa_session_119_chamber_upper.ts
  va.ts  mi.ts  ut.ts  az.ts  # secondary states (weekly Sunday)
  ma_session_194th.ts         # MA (session-keyed; backfilled 2026-07-03)
  # va.ts now present (as of 2026-07-18) — the 2026-06-29 DuplicateItemError on HB 1054 that
  #   kept VA on full-scrape-only is resolved (scraper-side dedup added 65363ef); incremental
  #   mode is live for VA like every other jurisdiction.
  # .count files store bill counts for anomaly detection (see below)
  fl_session_2026.count
  ...
```

### Force a full scrape

Delete the `.ts` file for that jurisdiction:

```bash
rm logs/last-run/fl_session_2026.ts
./run-scrape.sh fl "session=2026"    # will run full, then write a new timestamp
```

### Backfilling historical (non-scheduled) sessions

`ddp-sync`'s schedule (`ddp-sync/config/sync_schedule.yaml`) only tracks the **current**
session per jurisdiction, so the replica normally holds current-session bills only. When
the broker needs older sessions (e.g. cross-jurisdiction legislators' prior terms), scrape
them manually — one full scrape per session, no `.ts` file so each runs full:

```bash
source activate.sh
./run-scrape.sh fl "session=2024"                 # FL: --allow_duplicates applied automatically
./run-scrape.sh usa "session=118 chamber=lower"   # US: scrape each chamber separately
./run-scrape.sh usa "session=118 chamber=upper"
```

Closed sessions are static, so this is a one-time backfill (no need to add them to the
schedule). Historical scrapes exercise code paths the daily current-session runs never hit
— that is how the `bills.py:614` FL PDF-parse crash surfaced.

**FL multi-session backfill — use `backfill-fl-historical.sh`.** A single FL *regular*
session is a large full scrape (26–30+ hrs each), so a naive one-off
`./run-scrape.sh fl "session=2023"` gets preempted by the nightly runner before it finishes
and never writes a marker. (Historically these runs also crawled at ~1 bill/min because the
flhouse.gov WAF cookie expired after ~1 hr and every later House lookup hit a 60s backoff —
fixed in PR #5; see "Florida House votes vanish on long scrapes" below.) The driver script runs the
sessions sequentially, smallest-first, and **skips any session that already has a `.ts`
marker**, so it is resumable — re-run it and it picks up only what hasn't landed:

```bash
mkdir -p logs/backfill
# All 8 sessions 2023+ (detach — the 3 regulars take days; run off the nightly window):
nohup ./backfill-fl-historical.sh >> logs/backfill/fl-historical.out 2>&1 &
# Or an explicit subset (e.g. just the fast specials):
./backfill-fl-historical.sh 2023B 2023C 2025A 2025B 2025C
```

Live scraper output goes to `logs/scraper.log` (run-scrape.sh tees there); the per-session
`logs/backfill/fl_<id>.log` only holds the wrapper's own lines. Track the driver with
`grep -aE "DONE|FAILED|complete" logs/backfill/fl-historical.out`.

**Backfill status (updated 2026-07-21):**
- **US 118** — done 2026-07-08 (House 12,556 + Senate 6,759 = ~19,315 bills in the replica).
- **FL specials 2023B/2023C/2025A/2025B/2025C** — done 2026-07-16 (14/21/22/2/7 bills).
- **FL regular 2025** — done 2026-07-18 12:13 EDT, with the flhouse WAF fix (PR #5) live —
  1959 bills, 2148 vote events, DB-verified against `ddp-openstates-postgres-1`.
- **FL regular 2024 — RUNNING**, started 2026-07-21 12:28 EDT:
  `SKIP_PATCHES=1 nohup ./backfill-fl-historical.sh 2024 >> logs/backfill/fl-historical.out 2>&1 &`
  (`SKIP_PATCHES=1` needed — see the `apply-local-patches.sh` blocker note below). Next FL
  weekly scrape (wipes `_data/fl`) is Sun 2026-07-26 02:00 UTC — plenty of margin at the 2025
  run's actual rate (~13h for 1959 bills).
- **FL regular 2023 — STILL PENDING.** Run
  `SKIP_PATCHES=1 nohup ./backfill-fl-historical.sh 2023 >> logs/backfill/fl-historical.out 2>&1 &`
  after 2024 lands (markers make it safe to just re-run `./backfill-fl-historical.sh` with no
  args too — it skips anything already done). (Note: earlier Jul-8 FL 2023–2025 attempts failed
  to land — the first successful FL historical backfill is the 2026-07-16 specials run.)

**`apply-local-patches.sh` blocker (found 2026-07-21) — check before any manual `run-scrape.sh`
invocation.** The script's first step is `cd openstates-core && git checkout main`. If
`openstates-core` is parked on a feature branch with uncommitted changes (e.g. `phase1-bill-
provenance`, mid-work on `PLAN-bill-document-provenance.md`'s `diff_from_previous_version`
field as of 2026-07-20), that checkout fails with "local changes would be overwritten" and
`run-scrape.sh` aborts immediately via its `on_failure` trap — before the scrape itself even
starts. This also silently breaks the nightly `openstates_patch_refresh` ddp-sync job (cron
01:00 UTC) whenever core is left on a dirty feature branch. **Do not stash/discard that WIP to
unblock it** — pass `SKIP_PATCHES=1` to `run-scrape.sh` (or the backfill driver) instead; it's
safe as long as core's current branch already has whatever `apply-local-patches.sh`'s cherry-pick
list would apply (check its own commit history — e.g. `phase1-bill-provenance` already has
`d6653a5`'s content via `b0c297a`). Real fix is to get `openstates-core` back to a clean `main`
checkout (commit/push the WIP, or intentionally stash it) so the nightly patch refresh can
succeed again — not yet done as of 2026-07-21.

### Metrics and anomaly detection

Every run emits a clearly-visible summary line in `scraper.log`:

```
=== SCRAPE SUMMARY: fl session=2026 | mode=incremental | bills_scraped=47 | prev_run=62 (incremental) ===
```

And a warning if two consecutive incremental runs diverge by more than 80%:

```
WARNING: bills_scraped (3) is <20% of previous incremental run (62) — possible over-filtering for fl session=2026
```

**Incremental no-op (not a failure):** when an incremental run finds nothing changed since
the cutoff, openstates raises `no objects returned` and exits non-zero. `run-scrape.sh` detects
this in incremental mode and treats it as a clean **no-op** — it logs
`bills_scraped=0 | no changes since cutoff (no-op)`, advances the cutoff, skips the import, and
exits 0 (**no Slack alert**). Real failures, and any failure during a *full* scrape, still alert.

To check recent summaries:

```bash
grep "SCRAPE SUMMARY\|WARNING.*over-filtering" logs/scraper.log | tail -30
```

### The lookback margin on `start=` (OPEN-1467)

The cloud collector's `start=` is the previous watermark minus 1 hour **minus a margin of days** (default 7, `DEFAULT_START_MARGIN_DAYS`
in `cloud_collector.py`; per-state `scrape.start_margin_days` in `jurisdictions.yaml`, optional, 1..60). Without it a bill that the
legislature lists days after its last action (Florida: ~2-5 days) is skipped by every following incremental run. Cost: each run re-reads
the bills whose last action falls in the margin; an unchanged re-read bill imports as `noop` (core `import_item`: no `save()`, so no
`updated_at` bump). The run is never bigger than the full walk its timeout was sized for. Raise a state's margin (a manifest
change, and the host validator must already be the OPEN-1467 one) if a lag longer than the margin is seen; lower it for a nightly
state whose in-season cost matters. **A bill already lost** (Florida/Virginia 2027, before the image carrying this) is not found by the
margin: run that state once without `start` (`/trigger/openstates-scrape/<state>?full=true`). The Mac `run-scrape.sh` path is unchanged.

### Per-jurisdiction caveats

| State | Signal used | Known limitation |
|---|---|---|
| USA | GovInfo sitemap `lastmod` | None — clean server-side filter |
| FL | Last-action date in HTML `td[3]` | Column verified 2026-06-22; re-verify if flsenate.gov changes layout |
| WA | `CurrentStatus/ActionDate` from GetLegislation | Still O(n) GetLegislation calls; only downstream calls are skipped |
| MI | `dateFrom=` URL param in search | **Unverified**: may filter by intro date, not last-action date. If MI incremental runs return unexpectedly few bills, force a full scrape and compare counts |
| UT | `actionHistoryList[0].actionDate` | Saves processing time only; still one HTTP call per bill |
| MA | `PrimarySponsor.ResponseDate` | **Weak proxy** — sponsor date, not action date. Bills with new floor actions but unchanged sponsors will be incorrectly skipped. Note: MA does scrape vote events (re-enabled 2026-06-22) so this proxy is more risky than originally noted |
| AZ | `max(BillStatusAction.ReportDate)` | Still O(n) API calls; only sub-calls skipped |
| VA | `max(EventDate)` from events call | Events call unavoidable; saves 3 of 4 per-bill calls |
| PA | Daily Bill History export (`palegis.us/data`, one zip per session): per-bill `lastUpdate` or any action dated on/after `start` minus 2 days (OPEN-574) | One export download per run, then only changed bills are fetched (median ~62 a night in 2026). Full walk if the export is unreadable or more than a day old. A fiscal note posted later for an existing printer's number, with no new action, waits for the bill's next change |
| NM | Newest action day (`EntryDate`, a day) of each bill in the downloaded LegInfo file, on or after `start` minus 1 day (OPEN-1820) | No extra request to decide. A bill with no actions or an unreadable action date is always read. A bill dropped by the cutoff is not emitted and its bill page is not read (the page-date reader, OPEN-1817, then reads only changed bills). A new version file on a bill whose newest action is older than the cutoff (no new action line) is NOT picked up until a full walk: the 7-day margin only helps bills with an action inside it, and `scrape.full_walk` is true for nm (OPEN-1820, Ramon 2026-12-24) but does nothing until ddp-sync's `full_walk.enabled` is on (one shared 30-day interval), so until then a full walk is a manual `?full=true` run |
| NC | None | `scrapers/nc/bills.py`'s `scrape()` takes no `start=` argument — no incremental support at all, every run is a full walk (Phase 1 pilot state, onboarded 2026-08-31; see `PLAN-push-button-onboarding.md`) |

### ddp-sync compatibility

No changes needed in ddp-sync. It calls `run-scrape.sh <state> [session_arg]` with
`SKIP_PATCHES=1` — the incremental logic is entirely internal to `run-scrape.sh` and
invisible to the scheduler. The per-jurisdiction timeouts (FL=16h, WA=8h, USA=4h,
others=6h) were sized for full scrapes and remain valid as safety nets for the first
run of each state (when no `.ts` file exists yet).

Note: a ddp-sync scheduling bug caused secondary states (VA, MI, MA, UT, AZ) to run
on 2026-06-22 (Monday) when they should only run on Sundays. It also preempted WA
mid-scrape at ~18:38 by starting the secondary batch concurrently, leaving WA without
a completion marker. WA and USA were manually restarted. **Fixed/verified 2026-06-24:**
`secondary` is scoped to `sync_day: sunday`, and the running scheduler was confirmed
(`GET /ddp-sync/v1/schedule`) to fire secondaries Sunday-only. The separate scheduler
timezone bug (firing at local EDT instead of UTC) was also fixed for the openstates jobs
the same day. A coarse worktree lock (PID markers; `apply-local-patches.sh` + `run-scrape.sh`)
now prevents a manual patch rebuild from clobbering a running scrape.

### Recovery from a bad incremental run

If the incremental filter over-eagerly skipped bills (evidence: upstream has bills/votes
we're missing in the local DB):

```bash
# 1. Force full rescrape for the affected jurisdiction
rm logs/last-run/<key>.ts
./run-scrape.sh <state> [session=...]

# 2. Confirm counts look right after the full run
grep "SCRAPE SUMMARY" logs/scraper.log | tail -5
```

The full run re-imports everything and resets the timestamp cleanly.

---

## Verifying a Michigan scraper fix against the live site (OPEN-137)

Michigan is the fleet's most WAF-sensitive jurisdiction and the only one excluded from scrape
retries entirely (OPEN-53: retrying against a WAF worsens a block, because each attempt is more
traffic from an already-suspect client). So "just run the scraper and see" is the wrong instinct
here — a full MI run is roughly 3,800 requests and 7–8 hours at the live 10 rpm cap, and it has
been explicitly declined as a verification budget more than once.

This is the cheap procedure. Roughly three requests.

**Step 0 — check the fix is actually deployed before testing it.**

Easy to skip, and it invalidates everything after it. Merging a PR on GitHub does not update this
host; `apply-local-patches.sh` does, on its daily 01:00 UTC run
(`openstates_scrape.patch_refresh` in ddp-sync's `config/sync_schedule.yaml`).

**Check for the fix itself, not just for "up to date".** A zero commit count does not prove your
fix is present — the checkout could be diverged, dirty, or on another branch, and a non-zero count
may be entirely unrelated commits:

```bash
cd ~/Developer/repos/ddp-open-states/openstates-scrapers
git branch --show-current                       # expect: main
git status --porcelain | head                    # expect: empty
git fetch origin
git merge-base --is-ancestor <FIX_COMMIT> HEAD && echo "fix commit present"
grep -c '<FIX_SYMBOL>' scrapers/mi/bills.py      # expect: non-zero
```

`<FIX_SYMBOL>` is whatever the fix introduced — for OPEN-132 it was `_redirected_single_bill`.
The grep is the check that actually matters: it asks whether the running code contains the fix,
which is the question, rather than whether git thinks the branch is current.

**Two things worth knowing about the refresh, because they mislead in opposite directions.**

It works: the reflog shows real `pull origin main: Fast-forward` entries on consecutive days. So a
checkout that is a few commits behind is usually just "merged after last night's run", and waiting
until 01:00 UTC is a legitimate answer.

But it **skips silently when a scrape is running**, by design — both nested repos are installed as
pip *editable* packages, so pulling underneath a live scrape would swap the code out from under it.
The skip is logged to `scraper.log` as `skipping patch refresh (run manually after scrape
completes)`, and **ddp-sync still records the job as `done`**, because skipping is a clean exit.
There were 11 such skips in the retained logs. Nobody runs it manually afterwards.

So do not infer "deployed" from the job having run. Check the grep above. And if you do pull
manually, confirm no scrape is in flight first — `ls /tmp/ddp-openstates-scrapes/` must be empty —
for exactly the reason the script guards against. Nothing else happens after the pull loop (the
script is 56 lines), so a manual `git checkout main && git pull` really is doing that job early
rather than instead of it.

**Step 1 — is the thing you are about to "recover" actually missing?**

Free, and it has already saved one unnecessary scrape. A dropped bill often reappears in a later
run, so check before spending requests:

```bash
psql "$DATABASE_URL" -c "
SELECT b.identifier, b.created_at::date, b.updated_at::date
FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id
JOIN opencivicdata_jurisdiction j ON j.id = ls.jurisdiction_id
WHERE j.name = 'Michigan' AND b.identifier = 'SR 135';"
```

If `updated_at` is later than the incident date, a subsequent run already picked it up and there
is nothing to recover. Verified 2026-08-23 for OPEN-132's dropped bill: `SR 135` present, created
2026-07-11, updated 2026-08-08 — the 2026-07-25 drop cost that run's update, not the bill.

> ### STOP — everything below writes to the production database
>
> Steps 2 and 3 run `run-scrape.sh`, which scrapes **and imports**. There is no dry-run flag.
> Proceed only with named approval from whoever owns the data, and record that approval on the
> ticket you are working. A read-only session stops here, at the end of step 1.

**Step 2 — one targeted bill fetch, if recovery IS needed.**

`bill_no=` targeting (OPEN-81) exists for exactly this and needs no full run:

```bash
source activate.sh
./run-scrape.sh mi bill_no=<BILL_NO_ARG>        # e.g. bill_no=SR135
```

Note the two formats differ and both are correct: the database stores `SR 135` with a space, the
scraper argument takes `SR135` without one. `_mi_bill_id_to_no()` normalises the padding and
spacing, so `SR135`, `sr 0135` and `SR 0135` all resolve to the same bill.

**Step 3 — confirm the behaviour, both directions.**

Over-firing matters as much as under-firing, so check both. The redirect case and the genuinely
empty case must be **distinguishable in `logs/scraper.log`**, not merely both "successful":

| Case | Expected `scraper.log` line |
|---|---|
| one match, redirected | `MI search matched exactly one bill and redirected to its page: ... (OPEN-132)` |
| genuinely empty window | `MI search returned a results page with no matching bills -- genuine empty result` |
| neither shape | `MI search response is neither a results page nor a bill page ...` |

Pass for the one-match case is the bill present in the database afterwards, **not** that the
scrape exited 0 — a silent drop exits 0, which is the entire reason OPEN-132 existed.

Choosing the windows is the fiddly part, and it is worth doing from the scrapelib cache before
spending any live request: `_cache/` already holds real `ExecuteSearch` responses for many
`dateFrom` values, so you can often find a one-match window without asking the site anything. See
`notes/open134-mi-recency-signal-investigation-20260823.md` for how to read them.

**If a targeted scrape imports something wrong**, the bill's row is updated rather than duplicated
(the importer matches on the natural key), so the remedy is a corrected re-scrape of the same
`bill_no=`, not a delete. Record what you ran either way.

**Record the cost on the ticket**, in the shape every prior MI investigation used: how many
requests you made, to which endpoints, and whether the cache could have answered it instead. Two
of them — OPEN-89 and OPEN-134 — answered their questions with **zero** live requests by reading
`_cache/` first, and both wrote that down, which is why the number is now the first thing anyone
asks. If a run starts making more requests than you expected, stop it rather than letting it
finish: MI is the one jurisdiction where the recovery from over-scraping costs more than the
information.

---

## Motion classification

`opencivicdata_voteevent.motion_classification` is a PostgreSQL ARRAY column. The scrapers
set it at scrape time using `classify_motion()` from `openstates-scrapers/scrapers/classify_motion.py`,
driven by YAML patterns in `openstates-scrapers/scrapers/config/motion_classification.yaml`.

### Current accuracy (as of 2026-07-03, after `807fa57`)

| Jurisdiction | Classified | Total votes | Notes |
|---|---|---|---|
| Arizona | 97% | 3,460 | "Retained on Calendar" correctly unclassified |
| Florida | 99% | 1,889 | A–XXXXXX amendment texts correctly unclassified |
| Massachusetts | 64% | 45 | "Item X passed over veto" intentionally unclassified |
| Michigan | 95% | 1,083 | Bare "roll call Roll Call #N" texts unclassified |
| United States | 58% | 732 | Cloture-to-proceed, recommit, table intentionally unclassified |
| Utah | 81% | 1,917 | "Senate/ passed 2nd reading" intentionally unclassified |
| Virginia | 77% | 11,526 | Many procedural VA texts unclassified by design |
| Washington | 89% | 2,302 | Per-amendment line-level texts (page/line refs) unclassified |

**Remaining unclassified that are intentional (not bugs):**
- UT "Senate/ passed 2nd reading": 2nd reading is an intermediate floor vote, not final passage
- MA "Item X passed over veto": veto overrides on specific budget line items — distinct action class
- USA cloture-to-proceed, recommit, table: procedural motions, not passage attempts
- WA page/line amendment texts: individual amendment votes at the amendment level
- VA constitutional reading dispensed, reconsider, insist: procedural non-passage votes

### Re-running the backfill

After changing `motion_classification.yaml`, re-run the backfill to update existing DB records
(records scraped before the current YAML revision):

```bash
# Dry run first to preview changes
python3 backfill-motion-classification.py --dry-run 2>&1 | head -30

# Live run
python3 backfill-motion-classification.py

# Regenerate audit files after backfill
python3 audit-motion-texts.py
```

Arizona's labels come from each roll call's floor step, which stored votes do not keep (OPEN-625). Arizona is left
as it is unless the run is given the scrape cache with its Bill pages; the reviewed list is then applied where the
cache is not:

```bash
# Mac, read-only on the replica: the list to review
PGOPTIONS='-c default_transaction_read_only=on' python3 backfill-motion-classification.py --jurisdiction az \
  --az-cache openstates-scrapers/_cache --dry-run --list az-votes-dry-run.csv
# where the list is applied (Ramon's go): exactly the reviewed list, then the undo if needed
python3 backfill-motion-classification.py --apply-list az-votes-dry-run.csv --expect <rows> --list az-votes-committed.csv
python3 backfill-motion-classification.py --undo az-votes-committed.csv --list az-votes-undone.csv
```

The backfill writes every record whose label differs from the current YAML output (Arizona only with
`--az-cache`) — re-running after a YAML fix always produces the correct state.

### Utah: floor vote lines under the chamber that voted (OPEN-622)

Utah's scraper stores a floor vote line (passage, concurrence or its refusal, a failed vote, a conference report's
final passage) under the chamber its text names (before, under the chamber the bill went to next). `fix-ut-vote-chamber.py`
moves the stored ones; it changes only the action's organization and moves the touched bills' `updated_at`, so it runs
in Utah's silent window, after the scrapers image with the scraper fix (an import on an older image puts the old
chamber back). Dry run unless `--commit`:

```bash
# Mac, read-only on the replica: the list to review (2026-11-18: 1,172 actions on 696 bills,
# notes/open622-ut-vote-chamber-dry-run-20261118.csv)
PGOPTIONS='-c default_transaction_read_only=on' python3 fix-ut-vote-chamber.py --list ut-chamber-dry-run.csv
# where it is applied (Ramon's go): exactly the reviewed list, then the undo if needed
python3 fix-ut-vote-chamber.py --apply-list ut-chamber-dry-run.csv --commit --expect <rows> --list ut-chamber-committed.csv
python3 fix-ut-vote-chamber.py --undo ut-chamber-committed.csv --commit --list ut-chamber-undone.csv
```

Afterwards: a second dry run must find 0, and `validate_bill_stages --jurisdictions ut` with the broker's Utah reader
switched off must show `passed_both_without_passed_one` 0 (OPEN-622's table). Only then can BROKER-490 drop the broker's
Utah chamber re-point. `--apply-list` and `--undo` do not run the scraper's rule: the reviewed list is what is written.

### Audit files

`audit-motion-texts.py` generates `motion-text-audit/<jurisdiction>.md` — one row per unique
motion text, with classification and pass/fail counts. Use these to identify unclassified texts
that might warrant new YAML patterns.

Pre-classifier baseline snapshots (before `b7dfd2b`) are in `motion-text-audit-before/` for
comparison.

```bash
# Quickly see unclassified texts by jurisdiction
grep "unclassified" motion-text-audit/utah.md

# Check overall coverage
for f in motion-text-audit/*.md; do
  name=$(basename "$f" .md)
  head -3 "$f" | tail -1
done
```

### Known classification design choices

- **VA**: The `bill_action` field (from `LegislationActionDescription`) is NULL on most subcommittee
  records scraped before `807fa57`. The YAML now falls back to motion_text-based patterns
  (`"^subcommittee recommends reporting"`, `"^reported from"`) for committee_passage classification.
- **MI**: `concurr`/`concur`/`conference report` were in `not_passage` (wrong — chamber concurrences
  and conference report adoptions ARE passage events). Removed in `807fa57`.
- **UT**: `concur` was in `not_passage` (wrong — chamber concurrences ARE final passage). Removed.

---

## Known gotchas

### Module name is `usa`, not `us`

```bash
# Wrong
os-update us --scrape bills session=119

# Correct
os-update usa --scrape bills session=119 chamber=lower
os-update usa --scrape bills session=119 chamber=upper
```

### `start=` date format (USA scraper — fixed)

`USBillScraper` previously had a strptime bug (`%I` instead of `%M`). Fixed in `ddp-incremental` commit `371e7e6`. Incremental mode for USA now works correctly via the GovInfo sitemap `lastmod` field.

### `docker-compose up -d --force-recreate` on `deploy/docker-compose.ddp.yml` recreates ALL services, not just the one you meant to update

Found 2026-07-29 deploying api-v3 fork PRs #1/#2: running `--force-recreate` with no service name
recreated `ddp-openstates-postgres-1` (the dedicated Postgres on :5433) along with
`ddp-openstates-api-1`, even though only the api image had changed. That Postgres is the same DB
`run-scrape.sh` writes to — two live scrapes (`va`, `ut`) were mid-write at the time and both got
killed with `OperationalError: server closed the connection unexpectedly`. No bill/vote data was
lost (both had already finished their scrape+import phase; what got killed was the separate,
long-running `os-text-extract archive` pass) and the incremental-cutoff marker files weren't
advanced by the failed runs, but both archive passes had to be manually restarted
(`bash run-scrape.sh ut` / `bash run-scrape.sh va session=...`), staggered — launching both at
the same instant races on `apply-local-patches.sh` and one will fail near-instantly with no scrape
output at all.

**Always target the specific service when only one changed:**
```bash
# Wrong — recreates postgres too
docker-compose -f deploy/docker-compose.ddp.yml up -d --force-recreate

# Correct — only the api container
docker-compose -f deploy/docker-compose.ddp.yml up -d --force-recreate api
```
Check `ps aux | grep run-scrape` for live scrapes before touching this compose stack at all, same
as the git-checkout rule at the top of this file — the dedicated Postgres is shared infrastructure,
not just an api-v3 implementation detail.

### Virginia requires an LIS API key

`os-update va` fails until `VA_API_KEY` is set. Registration: https://lis.virginia.gov/developers

When the key arrives, add to `activate.sh`:
```bash
export VA_API_KEY=<your-key>
```
No code changes needed — the scraper is fully implemented; `va` is already in production rotation (`ddp-sync`'s own schedule, not a per-repo list).

**LIS API structure** (from swagger.json):
- Auth: `WebAPIKey: <key>` header on all requests
- Bill list: `POST /Legislation/api/getlegislationlistasync` with `{"SessionCode": 20261, "IncludeFailed": true}`
- Session codes: `20261` = 2026 Regular, `20262` = 2026 Special I (from `__init__.py` extras)
- The scraper also calls `/LegislationEvent/api/` (actions) and separate vote/sponsor endpoints — all under `lis.virginia.gov`, all use the same key
- `SessionCode` is typed as integer in the Swagger but the scraper passes it as a string — usually fine, but if results come back empty this is the first thing to check

### Michigan needs `--allow_duplicates` on import

The MI scraper produces duplicate bill JSON files (pagination overlap, issue #5697).
`run-scrape.sh` handles this automatically for `mi`. Do not use bare `os-update mi --import`.

### Florida uses PDF parsing — requires PyMuPDF

`scrapers/fl/events.py` imports `fitz` (PyMuPDF). It's already pinned in
`requirements-openstates.txt` (the toolchain venv). If missing after a manual venv build:
```bash
.venv/bin/pip install pymupdf
```

### `os-people` subcommand is `to-database` (hyphen) and needs `OS_PEOPLE_DIRECTORY`

```bash
# Wrong
os-people to_database fl

# Correct (after source activate.sh)
$OS_PEOPLE to-database fl
```

### Florida House votes vanish on long scrapes (flhouse.gov session handling)

`flhouse.gov`'s bot-detection issues a session cookie that expires well before a full FL
scrape finishes. Once it expires, every subsequent House request gets rejected — silently
dropping all remaining House committee votes (not a crash, just missing data). Not rate/IP
based: a fresh cold request works fine; only the *stale* cookie is rejected.

**Fixed in PR #5** (`_FLHouseWAFSource` in `scrapers/fl/bills.py`): stale cookies are dropped
before each request, so every House search starts a fresh session. The earlier `565804c`
handling (accept the block page after a 60s sleep) only prevented a crash — it never
recovered the votes.

**Residual gap fixed in OPEN-63** (`HouseSearchPage.accept_response` in `scrapers/fl/bills.py`):
PR #5 fixed the *systemic* case (every request rejected once the cookie goes stale past the
~1-hour mark), but left a rarer, still-live gap — a one-off, *transient* WAF challenge or empty
search result unrelated to cookie staleness. `accept_response` used to accept that page
unconditionally (`return True`) on the very first try, so a single bad request permanently and
silently zeroed that bill's House committee votes with zero retries. It now returns `False` for
that page (up to `HOUSE_SEARCH_MAX_ATTEMPTS`, currently 3), which feeds spatula's own retry loop
— a fresh `get_response()` call, re-triggering `_FLHouseWAFSource`'s cookie-drop — before finally
giving up and falling back to today's accept-and-skip behavior. Bounded so it can never let
spatula's own retry budget run out and raise `RejectedResponse` (which would crash the scrape).
See `notes/fl-open-63-tier1-tier2-root-cause-and-fix-20260811.md` for the diagnosis and
before/after evidence.

If you see `flhouse.gov WAF rejection persists` warnings, the site behavior has changed again.
Full technical detail (WAF vendor/cookie specifics) is in `RUNBOOK.internal.md` (not public).

### Michigan blocking (Barracuda WAF) — cookie-reuse fetcher (OPEN-19)

`legislature.mi.gov` runs Barracuda's bot-detection/WAF, which validates clients via a
JavaScript challenge a plain `requests`/scrapelib client can't execute — the actual root
cause behind the `get_session_list()` crash (OPEN-17) and disguised-404 bill-fetch blocks
(OPEN-18), and behind the archiver's long-standing MI `fetch_errors`/circuit-breaker trips.

**Primary fix (this ticket):** `openstates.utils.mi_cookies.MI_COOKIE_PROVIDER` launches a
real Playwright browser once to pass the WAF challenge, extracts the two long-lived cookies
(`x-bni-fpc`/`x-bni-rncf`) that let a plain HTTP client back in, and caches them to disk
(`CACHE_DIR/mi_waf_cookies.json`, keyed by their real expiry) — see
`openstates/utils/cookie_provider.py` for the generic mechanism. `scrapers/mi/bills.py`,
`events.py`, `__init__.py`'s `get_session_list()`, and `os-text-extract archive mi` all
attach these cached cookies to every request via the shared `mi_waf_get`/`fetch_with_retry`
helpers, invalidating and re-warming exactly once on a detected block before treating it as
a real failure. Requires the Playwright browser binary — see "Playwright browser binaries"
above.

OPEN-17/OPEN-18's own fallbacks (known-sessions safety net, block-page heuristics) remain in
place as defense-in-depth for if/when this cookie strategy stops working — this is
behavioral evidence from testing, not a guarantee about Barracuda's internals (see the
module docstring in `mi_cookies.py`).

**Second-layer defense — disguised-404 blocks in `scrape_bill()` (OPEN-18):** even with cached
WAF cookies attached, a request can still come back as a *genuine* HTTP 404 whose body is
legislature.mi.gov's own generic "The specified URL cannot be found" error page — for a bill
that demonstrably exists (confirmed live 2026-08-01 via Playwright). This isn't caught by the
200-status `BLOCK_PAGE_MARKERS` heuristic above, so `mi_waf_get()`'s `do_request` also catches
`scrapelib.HTTPError` and checks the body against a separate marker,
`content_matches_fake_404_block()` (`openstates/utils/cookie_provider.py`) — a match raises
`WafBlockDetected` (feeding into the same invalidate-and-retry-once dance), while a body that
doesn't match re-raises the original `HTTPError` unchanged, so a real dead link (e.g. a
malformed `ObjectName`) still fails exactly as before. `MIBillScraper.scrape_bill()` catches a
`WafBlockDetected` that survives the retry, logs a warning, and skips just that bill — but
aborts the whole scrape with a `ScrapeError` after `MAX_CONSECUTIVE_WAF_BLOCKS` (3) consecutive
detections, so a fully-blocked run fails fast and visibly instead of silently skipping hundreds
of bills. Because the detection lives in the shared `mi_waf_get()`, `events.py`'s two call
sites benefit from the same block-vs-real-error distinction automatically.

**Circuit breaker parity for `MIEventScraper` (OPEN-22 AC7):** the counting/threshold/raise
logic above is shared (`scrapers/mi/_waf_circuit_breaker.py`, `MIWafCircuitBreakerMixin`) rather
than duplicated, so `MIBillScraper` and `MIEventScraper` can't drift into two different abort
conventions. `MIEventScraper.scrape_event_page()` (called once per event link found on the
calendar page, analogous to `scrape_bill()`'s per-bill loop) uses the same skip-and-count/abort-
at-`MAX_CONSECUTIVE_WAF_BLOCKS` pattern. `MIEventScraper.scrape()`'s calendar-page fetch is
different in kind — it runs exactly once per scrape, not in a loop — so there's nothing to count
to 3 against; a block surviving `mi_waf_get`'s own retry there aborts immediately with
`ScrapeError` instead of the 3-strikes wait, converting what used to be an uncaught
`WafBlockDetected` crash into an explicit, intentional abort.

**MI-specific rate limit + `http_resilience_mode` opt-in (OPEN-21):** scoping a fix for the
wider IP-reputation/rate-history problem found MI got exactly the same request pacing as every
other, less-sensitive jurisdiction — `Scraper.__init__` (`openstates-core`'s
`openstates/scrape/base.py`) applies the platform-wide `SCRAPELIB_RPM` default (60 req/min,
`openstates/settings.py`) uniformly, and the richer `http_resilience_mode` (jittered
per-request delay, circuit breaker, connection-pool reset, retry-with-backoff) sits unused —
wired only as an opt-in CLI flag, never set `True` anywhere. `MIBillScraper.__init__` and
`MIEventScraper.__init__` (both via a shared `MIResilientScraperMixin` in `scrapers/mi/bills.py`)
now force `http_resilience_mode=True` unconditionally, regardless of what the CLI/`State`
instantiation path passes for other jurisdictions, and lower `self.requests_per_minute` to
`MI_SCRAPELIB_RPM` (env var, default **10/min** — roughly 1/6th of the platform default, ~1
request every 6s). This is a deliberately conservative *starting point*, not a measured
threshold (none exists yet) — chosen to put several real seconds of spacing between requests on
top of `http_resilience_mode`'s own 1-3s jittered delay, without making a full MI scrape
impractically slow. **Trade-off:** MI scrapes run measurably slower than before in exchange for
a meaningfully lower request footprint against the one jurisdiction with a confirmed,
escalating reputation-based block — expected to be revisited once OPEN-22's
sustained-blocking-escalation investigation has more data on what volume/cadence actually
triggers or clears a reputation hit. `MI_SCRAPELIB_RPM` is env-configurable so it can be tuned
without a redeploy, matching this codebase's existing convention (`SCRAPELIB_RPM`,
`STATS_BATCH_SIZE`, etc.).

**Retry-stacking correction (also OPEN-21):** enabling `http_resilience_mode` naively would have
made things *worse*, not better. `scrapelib.HTTPError` inherits
`requests.exceptions.RequestException`, and `retry_on_connection_error`'s except clause already
catches bare `RequestException` — so both `scrapelib.HTTPError` and
`requests.exceptions.ConnectionError` would be retried there too (3x, exponential backoff
10s→20s→40s) *before* `mi_waf_get()`'s own invalidate-and-retry-once dance (above) ever saw
them, silently doubling MI's request volume on every WAF block instead of reducing it. Resolved
by adding a generic, opt-in `_resilience_retry_excluded_exceptions` attribute to
`openstates-core`'s `Scraper` base (`openstates/scrape/base.py`) — empty tuple by default, so
every existing/future `http_resilience_mode` consumer keeps today's broad retry behavior unless
it explicitly opts out — and having `MIResilientScraperMixin` set it to
`(scrapelib.HTTPError, requests.exceptions.ConnectionError)`. This keeps `mi_waf_get()`'s
invalidate-and-retry-once dance as the *only* retry layer for WAF-related failures, while
`http_resilience_mode`'s other benefits (jittered delay, circuit breaker, connection-pool reset,
retry-with-backoff for genuine timeouts/URL errors/connection resets unrelated to the WAF) still
apply normally. Chose this over tuning `retry_on_connection_error`'s own backoff numbers because
it fully removes the double-retry rather than just resizing it, and because it's a two-line,
backward-compatible change to shared code rather than a duplicated retry loop living only in
MI's module.

**Live-verified 2026-08-02** (not just unit-tested, per this ticket's AC) against the real
`legislature.mi.gov`, using a real Playwright cookie warm-up and a real `MIBillScraper`, with the
raw transport call (`scrapelib.Scraper.get`) instrumented to count physical HTTP attempts:
confirmed `http_resilience_mode is True`, `requests_per_minute == 10 < 60`, and
`_resilience_retry_excluded_exceptions == (scrapelib.HTTPError, requests.exceptions.ConnectionError)`
on a real instance. Two real scenarios both produced exactly **2** physical HTTP attempts (1
initial + `mi_waf_get()`'s 1 rewarm-retry) rather than the 6+ the un-excluded resilience layer
would have caused: (a) a real WAF block-page response (200 status, matched
`BLOCK_PAGE_MARKERS`) on both attempts, correctly raising `WafBlockDetected` after the retry was
exhausted; (b) a request made with deliberately corrupted cookie values, which got a real
disguised-404 (`scrapelib.HTTPError`, OPEN-18's `content_matches_fake_404_block()` heuristic) on
the first attempt and a real block-page match on the rewarm attempt — exercising both of
`mi_waf_get()`'s detection paths live in one low-footprint run (4 real GETs total across the
whole check). **Incidental finding, out of scope for this ticket:** the live Playwright warm-up
returned zero matching cookies in this run (`x-bni-fpc`/`x-bni-rncf` absent from the warmed set)
and every request in the check hit a real block regardless of cookies presented — consistent
with the reputation-based override already documented in `mi_cookies.py`'s docstring and
relevant to OPEN-19/OPEN-20/OPEN-22, but not something OPEN-21's rate-limit/retry-stacking scope
addresses.

**Cookie session presenting three inconsistent User-Agent identities (OPEN-23):** found
2026-08-02 while live-testing OPEN-21's fix with a real Playwright browser
(`notes/mi-ip-reputation-block-confirmed-20260802.md`). Independent of the IP-reputation/WAF
question above, a real, separate bug: within a single MI scrape attempt, the cached cookie pair
got reused across three mutually inconsistent browser/OS identities — the real headless Chromium
that minted the cookies (`MI_COOKIE_PROVIDER`'s Playwright warm-up), a hardcoded
`"Firefox/118.0 on Ubuntu Linux"` string (`scrapers/mi/bills.py`'s old module-level `USER_AGENT`
constant) that every cookie-authenticated request sent instead, and a third, randomly-rotated
identity from `get_random_user_agent()`'s 7-entry pool whenever `http_resilience_mode`'s circuit
breaker, connection-error handling, or periodic fresh-session reset fired — a direct, unintended
side effect of OPEN-21's own `http_resilience_mode=True` opt-in for MI, since none of that
rotation code ever ran for MI before OPEN-21. A single cookie session presenting as three-plus
unrelated identities within one scrape attempt, sometimes within seconds of each other, is exactly
the kind of inconsistency bot-mitigation products like Barracuda are built to flag.

**Fix, part 1 — capture and reuse the real warm-up UA:** `CookieProvider`'s Playwright warm-up
(`openstates/utils/cookie_provider.py`) now also captures `navigator.userAgent` from the exact
page/browser that receives the WAF-passing cookies (`page.evaluate("() => navigator.userAgent")`,
right after the page load, before the browser closes), and caches it alongside the cookies in the
same on-disk JSON file (a reserved `_meta.user_agent` key) — one warm-up populates both, never two
independent derivations. A cache file missing that key (e.g. one written before this change) is
treated like a missing/expired cookie: rewarmed once rather than silently handing back cookies
with no matching UA. `CookieProvider.get_user_agent()` mirrors `get_cookies()`, and
`fetch_with_retry(do_request)`'s contract changed so `do_request(cookies, user_agent)` always
receives a matched pair — including on the one retry-after-invalidate, so a mid-scrape re-warm
can never pair fresh cookies with a stale UA. `mi_waf_get()` (shared by `bills.py`, `events.py`,
`__init__.py`'s `get_session_list()`, and — found via a related-code search, not originally in
this ticket's file list — `openstates-core`'s `text_extract.py` archiver, which shares
`MI_COOKIE_PROVIDER.fetch_with_retry` and previously sent no MI-specific UA at all) passes this
through, and every call site now builds `headers={"User-Agent": user_agent}` explicitly from the
live value instead of a hardcoded/guessed string. `bills.py`'s old `USER_AGENT` constant is gone;
`events.py`'s two request sites, which previously set no explicit headers at all (silently
inheriting whatever resilience-mode's rotation last set), now get them too. Since scrapelib merges
explicit per-call headers over session-level `self.headers`, this explicit-per-request value is
what actually goes out on the wire regardless of `self.headers`' own state — the real correctness
mechanism.

**Correction, same day, post-merge:** an earlier revision of this fix also set
`self.headers["User-Agent"]` once at the top of each scraper's `scrape()`, purely for
introspection/logging hygiene (so a live debugger or log line would see the same consistent
identity too). **Reverted** — reviewed against the full `scrapers/mi/tests/` suite (not just the
subset this PR's own testing section originally ran) and found it forced an unscheduled
`MI_COOKIE_PROVIDER` warm-up at the very top of `scrape()`, before any request actually needed
one: an extra, unplanned hit against a WAF-sensitive site, and a footgun for any test that calls
`scrape()` without stubbing `get_user_agent()` — confirmed it broke 3 of `MIEventScraper`'s own
existing tests exactly that way (`ModuleNotFoundError` in an environment with no Playwright
installed; a real live warm-up attempt in one that has it). Not load-bearing for the actual fix
above, so simply removed rather than patched. Full suite: 34/34 passing after the revert.

**Fix, part 2 — stop `http_resilience_mode` from clobbering it:** a new
`_resilience_user_agent_rotation_enabled` flag on `openstates-core`'s `Scraper`
(`openstates/scrape/base.py`), default `True`, guards all 4 of `get_random_user_agent()`'s call
sites (`__init__`, the circuit breaker's post-timeout rotation, the generic connection-error
rotation, and `_create_fresh_session()`'s periodic reset) — mirrors OPEN-21's own
`_resilience_retry_excluded_exceptions` precedent (an opt-out attribute, not a platform-wide
behavior change) over the alternative of re-deriving the rotation from MI's own warm-up mechanism,
since it keeps `openstates-core` generic and is a smaller diff. `MIResilientScraperMixin`
(`scrapers/mi/bills.py`) sets it `False`. **Important implementation subtlety:** this had to be a
**class attribute**, not an instance attribute assigned inside `__init__` (which is how
`_resilience_retry_excluded_exceptions` itself works) — `Scraper.__init__`'s own rotation call
fires *during* `super().__init__()`, before a subclass mixin's post-`super()` `__init__` body ever
runs, so only a class-level override (resolved via MRO from the moment the instance exists) actually
suppresses that specific call site; an instance-attribute copy of the existing pattern would have
silently missed it. The rest of `http_resilience_mode` (jittered delay, circuit breaker pause,
connection-pool reset) stays fully intact for MI — only the `self.headers["User-Agent"]` mutation
itself is suppressed. Scoped to MI alone; no other jurisdiction currently uses
`http_resilience_mode`, and a regression test (`openstates/scrape/tests/test_scraper.py`) confirms
`get_random_user_agent()` still fires normally at every call site for a scraper that hasn't opted
out.

**Live-verified 2026-08-02** against the real `legislature.mi.gov`: a real Playwright warm-up
(fresh temp cache file, not the real `CACHE_DIR/mi_waf_cookies.json` a scheduled scrape might be
using) captured a genuine headless-Chromium UA
(`Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ... HeadlessChrome/151.0.7922.34 Safari/537.36`),
and a real `MIBillScraper` (`http_resilience_mode=True`,
`_resilience_user_agent_rotation_enabled=False` confirmed on the live instance) made two real
`mi_waf_get()`-wrapped requests against MI's own warm-up URL, with `requests.Session.send`
instrumented to record every real outgoing `User-Agent` header. All 4 physical GETs across both
attempts (each triggered `mi_waf_get()`'s own invalidate-and-retry-once, since both attempts hit a
real block) presented the identical, warm-up-captured UA — including the second attempt, made
*after* forcibly tripping the circuit breaker (`_consecutive_failures` set to threshold,
`_circuit_breaker_timeout` temporarily reduced to 1s to avoid a real 120s sleep) — confirming the
opt-out holds under a real resilience-mode event, not just in unit tests. **What this check
does not show:** it drove `mi_waf_get()` directly rather than a full `scrape()` call, so
`self.headers`'s own hygiene-only sync (part 1, above) wasn't exercised live — that's covered by
the unit tests in `scrapers/mi/tests/test_user_agent_consistency.py` instead. **Incidental
finding, same as OPEN-21's own live check:** every request in this run hit a real WAF block
regardless of the (correctly matched) cookies/UA presented, and the warm-up itself returned zero
of the required `x-bni-fpc`/`x-bni-rncf` cookies — consistent with the reputation-based override
documented in `mi_cookies.py`, not something this ticket claims to have solved. This ticket
removes one detection signal (identity inconsistency); it does not by itself clear the sustained
IP-reputation block OPEN-22 is tracking.

### Utah blocking (le.utah.gov WAF on default User-Agent) + closed-session incremental aborts (OPEN-106)

The weekly `ut` scrape failed 2026-08-15 with `CommandError: no sessions from
Utah.get_session_list()`. Two distinct, compounding causes, both confirmed live:

1. **`get_session_list()` had no resilience of its own.** It called `url_xpath()` with no
   `user_agent=`, falling back to `requests`' bare default UA. A direct repeated fetch of
   `le.utah.gov/bills/billSearch.jsp` with that default header came back `200 OK` with a
   246-byte `"Request Rejected"` WAF page — zero sessions, no exception, nothing to
   distinguish from a genuinely empty page. The same endpoint is also independently
   flaky/rate-limited on top of that (a bare-UA request failed twice then succeeded a third
   time with no code change at all) — a browser-shaped UA measurably reduces rejections but
   does not make the site reliable.
2. **An incremental scrape of a closed session legitimately yields zero bills, and that used
   to abort the whole run.** The weekly run scrapes every "active" session in one invocation
   (currently `2025S2`, a closed special, and `2026`, current) — every `2025S2` bill predates
   the incremental `start=` cutoff, so `UTBillScraper.scrape()` correctly yields nothing for
   it, but zero net output tripped `openstates-core`'s blanket `ScrapeError`, aborting the run
   before the still-active `2026` session (queued right after) was ever reached.

**Fixed in OPEN-106** ([PR #36](https://github.com/Digital-Democracy-Project/openstates-scrapers/pull/36),
merged 2026-08-21): `get_session_list()` sends a browser-shaped UA (`get_random_user_agent()`,
same helper FL/MI use) and retries 3× with backoff, raising a specific `ScrapeError` naming the
last real failure if still empty. `UTBillScraper` defaults to the same UA. `scrape()` now raises
`EmptyScrape` (the existing `openstates-core` escape hatch) when it found real bill-list
candidates but every one predates the incremental cutoff, instead of falling through to the
blanket `ScrapeError` — a session whose list page itself came back empty (real breakage) is
unchanged and still raises normally. Live-reverified post-merge against the real site: see
`notes/open-106-utah-session-list-waf-and-empty-scrape-fix-20260821.md` for the full trace
(exit 0, both sessions handled correctly, 1,021 bills checked in ~34 min at the platform's
60 req/min default).

Residual, explicitly out of scope: `le.utah.gov`'s own flakiness/rate-limiting beyond what a UA
change fixes. If `billlist.jsp` itself comes back genuinely empty (not just the incremental
filter finding nothing), that's still the ordinary "no objects returned" `ScrapeError` —
intentionally not masked.

### `SELECT DISTINCT + ORDER BY RANDOM()` fails in PostgreSQL

Must use a subquery. Already fixed in `quality_check.py`.

### ECS `RunTask` overrides support `command`/`environment`, not `entryPoint`

Confirmed directly against the API (2026-09-09), not assumed: passing `entryPoint` inside
`containerOverrides` at `run-task` time fails client-side with `ParamValidation: Unknown
parameter in overrides.containerOverrides[0]: "entryPoint"`. The only override-compatible way
to make one image/task-definition run a *different* script per invocation is an environment
variable the entrypoint itself reads — not a per-task entrypoint override, which doesn't exist.

This is why `docker-entrypoint.sh` (the `ddp-scrapers` image) dispatches on a `RUNNER_SCRIPT`
env var rather than a positional/subcommand argument:

```bash
exec python3 "/app/${RUNNER_SCRIPT:-cloud_collector.py}" "$@"
```

An env var, not `argv[0]`, deliberately — `cloud_collector.py`'s own first argument is a
jurisdiction abbreviation (`fl`, `wa`, ...), so any scheme consuming `argv[0]` as a mode
selector would eventually collide with a real jurisdiction code. `RUNNER_SCRIPT` defaults to
`cloud_collector.py` when unset, so every existing scrape-trigger invocation (which never sets
it) is unaffected. `cloud_archiver.py` selects itself the same way, set as a
`containerOverrides[].environment` entry alongside `command`/`RUN_ID` (`ddp-sync`'s
`_launch_archive_fargate_task`, OPEN-192).

### Two Dockerfiles claiming to "mirror" each other can still drift — verify, don't trust the comment

`ddp-sync`'s own `infrastructure/Dockerfile` (the OPEN-248 bundled-toolchain image) has a
header comment claiming it mirrors `ddp-open-states`' root `Dockerfile` "exactly." It didn't:
the root Dockerfile added `poppler-utils` 2026-08-29 (a real FL scrape hit `FileNotFoundError:
'pdftotext'`), and `ddp-sync`'s copy never picked it up — even though its own `libgdal32`
addition (same file, same "found missing by actually running a real command here" reasoning)
landed a full week *later*, 2026-09-02, and still missed it. Found live 2026-09-09 running
`refresh-extraction` from a container built off `ddp-sync`'s image: every PDF-sourced document
refused unconditionally (`[Errno 2] No such file or directory: 'pdftotext'`), inflating a
`docs_refused` count to look exactly like an extractor regression (6,270 refused for UT alone)
until traced back to this one missing binary. Fixed in `ddp-sync` `infrastructure/Dockerfile`
(added to the same final-stage `apt-get install` as `libgdal32`).

**The lesson generalizes beyond this one pair of files**: a comment saying two build artifacts
are kept in sync is not evidence they actually are. If a runtime dependency gets added to one
image because a real command failed without it, check every *other* image that runs the same
toolchain, don't assume the comment already covers it.

### A stale `ddp-open-states-dev` checkout makes `quality_check.py` print a false Stage 3 failure (OPEN-1485)

**Symptom:** `quality_check.py --structural <st>` run from `~/Developer/repos/ddp-open-states-dev`
fails the version-stage gate with a large number, while the same check on current code reads a
fraction of a percent. Observed 2026-12-10 for South Carolina: 61.5% from the stale checkout vs
45/10,513 = 0.4% on current `origin/main` with core `fcb67055` (an example, not expected values).
**Cause:** the dev checkout is long-lived and can sit on an old commit (it sat on `1fbaf118` from
2026-12-02), so it lacks the Stage 3 gate patch from PR #656 (merge `e9feeb45`) that passes the
stored page text to the state's stage rule. **Check before trusting any Stage 3 result:**
`git -C <checkout> log -1`, and `git -C <checkout> merge-base --is-ancestor e9feeb45 HEAD`; exit 0
means the patch is there, any other result (including "not a valid commit") means it is not
established, so fetch or use the fix below. **Fix:** run the script from a current `origin/main`,
not the dev checkout: `git -C ~/Developer/repos/ddp-open-states fetch -q origin`, then a scratch
worktree of `origin/main` (`git -C ~/Developer/repos/ddp-open-states worktree add <scratch>/qc
origin/main`), and run `python3 quality_check.py --structural <st>` from inside it with the Mac
replica `DATABASE_URL` set and the core checkout on `PYTHONPATH` (see "Data quality check" above).

### A missing system binary on the *investigating* host can look exactly like a data-quality regression

`refresh-extraction`'s dry-run reports a bare `docs_refused` count with no reason attached
(fixed 2026-09-09, OPEN-259 — the reason `_reextract_document()` already computed was being
discarded before it reached the report). Before that fix landed, an unusually high refused
count read as "the current extractor is regressing on real content." The real cause, once the
reason was actually surfaced, was `[Errno 2] No such file or directory: 'pdftotext'` on every
single one — the *host running the check* was missing `poppler-utils`, not a problem with the
archived documents or the extraction logic at all. **Before trusting any `docs_refused` /
extraction-failure count as a real regression, confirm `pdftotext` (and any other
subprocess-shelled-out tool the extractor path uses) is actually installed on the exact host
running the check** — a bare venv or a freshly-bundled container image is not guaranteed to
have the same system packages as the image that's actually been running this in production.

### `refresh-extraction`/`reextract` can leak a live AWS credential via DEBUG-level logging (fixed)

Fixed 2026-09-09, OPEN-258/openstates-core#42. `openstates/settings.py`'s Django root logger is
`DEBUG` with `propagate: True`; `text_extract.py` had no override for the `boto3`/`botocore`/
`s3transfer`/`urllib3` loggers the way `people.py` already does before touching S3. Once PR #40
gave `refresh-extraction`/`reextract` a real S3 fallback read path, every S3 call under
`os-text-extract` inherited that `DEBUG` level and logged the full signed request — including
the live credential (an EC2 instance-profile STS token in the case that surfaced this, but a
long-lived key on any host running under one) — to stdout/wherever that got captured. If you're
running an `os-text-extract` build that predates this fix and it touches S3, treat its full
output as sensitive until you've confirmed the fix is in (grep for `x-amz-security-token` in
your own capture before sharing it, don't assume).

### Glacier Deep Archive / Glacier (Flexible) block `aws s3 sync`; Glacier Instant Retrieval does not

Confirmed directly in `awscli`'s own source (`customizations/s3/fileinfo.py`,
`FileInfo._is_glacier_object`), not assumed: it hardcodes exactly two storage classes as
unreadable for a sync/cp/mv download — `GLACIER` and `DEEP_ARCHIVE`. `GLACIER_IR` isn't in that
list at all; a sync tool treats it exactly like `STANDARD`/`STANDARD_IA` — no restore, no
special-casing, same millisecond-latency `GetObject`. The same source also checks the object's
`Restore` header (`ongoing-request="false"`), not just its storage class — a *temporarily
restored* Deep Archive object is downloadable too, even though its permanent class still says
`DEEP_ARCHIVE`, right up until the restore's `expiry-date` passes and it reverts. Relevant any
time a bulk archive migration or a `sync-ddp-hot.sh`-style mirror job needs to reason about
which storage classes are safe to leave something in.

### A migration ticket marked Done doesn't mean the new path is actually live — grep for it

OPEN-192 ("move the archive step to the cloud") was marked Done on 2026-09-01: `cloud_archiver.py`
was built, tested, and pm-reviewed to convergence. But `ddp-sync`'s scheduler
(`_register_openstates_archive_jobs()` → `run_single_archive_job()` → `_run_archive()`) still
called the pre-migration `run-archive.sh` wrapper — `cloud_archiver.py` had zero references
anywhere in `ddp-sync` (code, config, or docs) until 2026-09-09, when a real production check
(`~/Developer/repos/ddp-sync/.env` + `config/sync_schedule.yaml` on the Mac Studio, where
production `ddp-sync` was still actually running as a live process) confirmed archiving was
still running the old wrapper, on the Mac's local Postgres, eight days after the "Done" ticket.
This also explained a separate, previously-unresolved finding (a batch of US Congress bills
landing in Deep Archive instead of the new direct-upload tier) that had looked like a bug in the
new code path — it wasn't; the new path was simply never being invoked at all.

**"Built, tested, and merged" is not the same claim as "the scheduler that runs production
actually calls this."** For any ticket whose acceptance criterion is "X now happens via the new
path," grep the actual scheduler/orchestrator code for a real call site before trusting the
ticket status — a passing test suite proves the new code works in isolation, not that anything
in production invokes it.

### `gh pr create` in a forked repo can silently target the real upstream project, not your fork

Confirmed live 2026-09-09: from a checkout of `Digital-Democracy-Project/openstates-core` (a
fork of the real, independently-maintained `openstates/openstates-core` project), running `gh
pr create` with no `--repo` flag opened the PR against the **upstream** project, not the DDP
fork — even though the local `git remote` was named `ddp` and pointed at the fork's own URL.
`gh` appears to resolve the default target repo from GitHub's own fork-parent relationship, not
from local git remote configuration. Had to close the accidental upstream PR immediately and
re-run with `--repo Digital-Democracy-Project/openstates-core` explicit to land it correctly.
**Always pass `--repo <org>/<repo>` explicitly to `gh pr create` (and likely other `gh`
subcommands) when working in `openstates-core` or `openstates-scrapers`** — both are forks of
real, actively-maintained upstream projects with maintainers who would see an accidental PR
land in their queue.

---

## Data quality check

`quality_check.py` samples bills and people from the local DB, fetches the same records
from both `localhost:8002` and `v3.openstates.org`, and diffs key fields.

**`RESOLVE_RDS_LIVE=true`** (OPEN-260): opt-in, default off. When set, the script resolves its
RDS database credential live from Secrets Manager at call time instead of a cached `.env` value —
RDS's own master-credential rotation (every 7 days) makes a cached value go stale on that cadence
regardless of how recently the script last ran. Only relevant when pointing this at RDS directly
rather than the Mac's local Postgres; leave unset for a normal local run.

**Expected warnings** (not failures):
- `local has MORE votes/data than live` — likely one of our fork-only fixes that hasn't been
  contributed upstream yet (the FL WAF session fix, AZ empty-vote-event filtering, MI/WA
  roll-call numbers, or the VA fixes — see "Scraper state" above). UT 2026 and MI House votes
  used to be the example of this via PRs #5695/#5696, but those merged upstream 2026-06-15/16,
  so that specific gap should have closed — a *new* instance pointing at those two now would be
  worth investigating. In general this class of warning is a sign our data is *better*, not
  broken.

**Actual failures to investigate:**
- `local is MISSING votes vs live` — we have fewer votes than upstream
- `title differs` — possible scraper or data normalization issue
- `missing from local api-v3` — bill exists upstream but we haven't scraped it

Default run uses 5 bills + 3 people per jurisdiction ≈ 56 requests, well within the 250/day limit.

**Coverage/completeness mode** (`--coverage`, see `PLAN-coverage-completeness-check.md` for the
full design): checks whether upstream has any bills we never scraped at all, not just whether
scraped bills match. **As of OPEN-289, "upstream" here primarily means each jurisdiction's
govbot-data git clone** (`GOVBOT_DATA_DIR`, default `~/.govbot-data`), not the live API — govbot
has no per-request rate limit, so coverage isn't capped to a sample. It falls back to the
live-API methodology only when a jurisdiction's govbot repo can't be cloned/updated or doesn't
have the requested session yet, never as a standing second check run alongside govbot. **MI's
govbot identifiers are zero-padded** (e.g. `"SB 0001"` vs the live API's `"SB 1"`) — coverage
normalizes both sides before comparing (`_normalize_bill_identifier`), so don't be alarmed by
raw identifier strings looking different in govbot's own `metadata.json`. **Where govbot keeps
one session folder for several of ours** (OPEN-847: Maine's `132` is our 132R1+132S1+132R2;
Maryland's `2026` also holds our 2026s1), `GOVBOT_SESSION_GROUPS` in `quality_check.py` lists
them: `--coverage me 132` (or `me 132R2`) compares govbot's whole `132` against all three of ours.
A new legislature or special session that govbot folds the same way needs a row there.

```bash
OPENSTATES_API_KEY=<key> python3 quality_check.py --coverage <jurisdiction> <session>
OPENSTATES_API_KEY=<key> python3 quality_check.py --coverage mi 2025-2026 --tier2-limit 500 --tier2-random
```

- `--tier2-limit N` caps the sub-record (Tier 2) check to N bills instead of every bill present
  in both APIs; omit for a full sweep.
- `--tier2-random` (combine with `--tier2-limit`) samples N bills at random instead of the first
  N in sorted order — without it, `--tier2-limit` always returns the same lowest-numbered,
  earliest-filed bills, which isn't a representative sample of a session's health.
- Output also written to `logs/quality-check/<jurisdiction>_<session>.log`.
- **Known caveat (2026-08-03):** running a Tier 2 sample concurrently with a separate Tier 1
  sweep can produce a burst of live-API `429 Too Many Requests` errors — each process
  self-rate-limits to the licensed tier's 2 req/sec but they don't coordinate with each other.
  These show up as `live API error` failures that are rate-limit noise, not real findings; don't
  run two coverage checks against the live API at the same time if avoidable.
- **US federal (`us`) coverage was broken until 2026-08-03** (fixed in
  [PR #69](https://github.com/Digital-Democracy-Project/ddp-open-states/pull/69)) — if you're
  reading an older `--coverage us <session>` log showing 100% of bills "missing," that's the bug,
  not a real gap.
- **Tier 2's "local" side does not read `DATABASE_URL` — it always hits the single shared
  `localhost:8002` api-v3 instance** (found 2026-08-13, OPEN-63 round-3 verification).
  `fetch_bill(LOCAL_API, ...)` uses the module-level `LOCAL_API = "http://localhost:8002"`
  constant unconditionally; only Tier 1's direct-DB identifier diff (`fetch_all_local_identifiers`)
  actually honors `DATABASE_URL`. On this Mac Studio, `localhost:8002` is always DDP's one
  always-on production api-v3 container (`docker-compose.ddp.yml`, `DATABASE_URL` hardcoded to
  the `openstates` DB) — so pointing your own shell's `DATABASE_URL` at `openstates_dev` (or any
  other DB) to test freshly-scraped dev data will make Tier 1's coverage numbers correct but
  **Tier 2's per-bill title/votes/sponsorships comparison will silently keep reading production
  data regardless.** Caught this by getting a Tier 2 result that flatly contradicted a direct
  query against `openstates_dev` for the same bill. If you need Tier 2 to genuinely test
  non-production data, either query the DB directly yourself for the "local" half instead of
  trusting Tier 2's own report, or stand up a second api-v3 container from the existing
  `ddp-openstates-api:local` image on a different host port with `DATABASE_URL` pointed at the DB
  you actually want to test (hit a Colima host-port-forwarding snag doing this once — worth
  budgeting time to debug that, or falling back to the direct-query workaround).

### Stage 3 structural gates (OPEN-445)

Tier 1/Tier 2 above compare **counts** (bill identifiers, vote-event counts, sponsorship counts)
against the live API — NC passed 2,338/2,338 bills and 1,081/1,081 Tier 2 checks while every vote
and sponsorship was unresolved, because a count gate can't see an unresolved reference, a
cross-session key collision, or missing structural fields. Four read-only DB queries close that
blind spot, wired into `--coverage`'s existing Stage 3 report:

| Gate | What it checks | Blocking? |
|---|---|---|
| People loaded | `count_people_loaded()` (shared with `verify-jurisdiction`'s gate H, `qa_primitives.py`) > 0 for the jurisdiction | Yes — FAIL on 0 |
| Unique vote keys | For jurisdictions with >1 session that has votes, every `VoteEvent.dedupe_key` is unique across sessions/bills (OPEN-397's rule, run over the full imported dataset instead of `verify-jurisdiction` gate I's bounded sample) | Yes — FAIL on any collision. **Not applicable** (reported, not failed) with ≤1 session with votes |
| Version stage coverage | Share of the jurisdiction's `BillVersion.note` rows that classify as `STAGE_UNKNOWN` via openstates-core's canonical `note_stage()` (never reimplemented). **Database mode leaves out papers flagged not-a-version** (`ddp_bill_version_document.is_bill_version` false, OPEN-492) and says how many in the detail ("332 flagged not-a-version excluded", OPEN-1293); a version with no document row or an undecided flag still counts. `--api-url` mode cannot see the flag and counts every note | Yes — FAIL above `VERSION_STAGE_UNKNOWN_CEILING` (`quality_check.py`). **Not applicable** with 0 bill versions |
| Attribution resolution | Share of `PersonVote`/person-type `BillSponsorship` rows with a NULL `voter_id`/`person_id` (a name with no resolved person — NC's exact failure mode) | Yes — FAIL above `ATTRIBUTION_UNRESOLVED_CEILING` (`quality_check.py`), **votes and sponsorships checked separately**. **Not applicable** with 0 rows on either side |

```bash
# Full Stage 3 report: Tier 1 + Tier 2 + all four structural gates
OPENSTATES_API_KEY=<key> python3 quality_check.py --coverage nc 2025

# Structural gates only -- DB-only, no OPENSTATES_API_KEY/live API/govbot needed, cheap to sweep
# every tracked jurisdiction repeatedly (used to calibrate the two ceilings above)
python3 quality_check.py --structural nc

# The same, through api-v3 with no database login (OPEN-958). Needs the core api-v3 runs:
# --core-commit from `check-core-pin-drift.py --print-image-core`, --openstates-core-root a core
# checkout at or after it. --coverage <state> <session> --api-url works the same way (govbot only).
python3 quality_check.py --structural nc --api-url \
    --openstates-core-root <core checkout> --core-commit <40-hex>
```

Both numeric ceilings are module-level constants in `quality_check.py`, derived from a real sweep
of every tracked jurisdiction, never invented — see
`notes/OPEN-445-stage3-structural-gates-floors-20261030.md` for the full per-state table, the
exact derivation, and which jurisdictions were excluded from deriving their own bar (NC, the
ticket's test subject; VA and MA, which that sweep found genuinely exceed it with no prior
ticket — see that note before assuming either is a false positive).

**On any failure**, the run exits non-zero exactly like a Tier 1/Tier 2 failure already does (this
is a blocking gate, not an advisory one) and prints a Recommendation block naming the failing
gate(s), the measured number, and the ceiling. As with every other failure this script reports,
**it does not file the ticket itself** — no Jira client exists anywhere in this repo. File a
`quality-regression`-labeled ticket (copy the AC shape from OPEN-233/234 for an attribution
finding, or OPEN-397/OPEN-366 for a vote-key/version-stage finding) and route the jurisdiction's
fix-cycle work back through Stage 1, the same convention `verify-jurisdiction`'s own gate failures
already use ("File templated tickets per RUNBOOK.md §5 Stage 1" — see that script's
`render_report()`). This script also does **not** write to `jurisdictions.yaml`'s `status` field —
that enum has no Stage 1 value, and a deliberate human override (e.g. NC's own `status: live`,
OPEN-417) should never be silently reversed by a QA script.

**People loaded is checked at two points, not just here**: `verify-jurisdiction`'s gate H already
refuses `--import` when no people are loaded (OPEN-446, the original root-cause fix), and this
Stage 3 gate re-asserts the same invariant afterward via the shared `qa_primitives.count_people_loaded()`
— defense in depth, since NC's actual incident was this exact check silently never running at either
point. The AC's third checkpoint, "again before routing," has no entry point in this repo —
jurisdiction routing is `ddp-broker-py`'s concern (BROKER-302); only the two checkpoints above
exist in `ddp-open-states` today.

---

## First-time setup (for reference)

```bash
# 1. Create DB
docker exec -it ddp-agents-postgres-1 psql -U cams -c "
  CREATE USER openstates WITH PASSWORD 'openstates_dev';
  CREATE DATABASE openstates OWNER openstates;
  GRANT ALL PRIVILEGES ON DATABASE openstates TO openstates;"

# 2. Build the OpenStates toolchain venv (see "OpenStates toolchain venv" above)
"$(uv python find 3.13)" -m venv .venv
.venv/bin/pip install 'pip<24.1'
.venv/bin/pip install --no-deps -r requirements-openstates.txt

# 3. Initialize schema + seed all jurisdictions (~5 min)
source activate.sh && $OS_INITDB

# 4. Import legislator YAML for target states
for state in fl wa us va mi ma ut az al; do
    $OS_PEOPLE to-database $state
done

# 5. api-v3 dependencies — OBSOLETE. api-v3 is now a Docker container (see "Services");
#    its deps live in the image, built from deploy/Dockerfile.ddp. Do NOT install these
#    into the toolchain venv or shared env — fastapi[all] pulls pydantic 2.x and breaks
#    the scrapers (this is precisely what happened Jun 2026). Kept for historical reference:
#    (cd api-v3 && pip3 install gunicorn fastapi[all] sqlalchemy==1.4.* psycopg2-binary \
#        sqlalchemy_utils sentry-sdk pybase62 python-slugify redis \
#        prometheus-fastapi-instrumentator uvicorn[standard])   # containerized 2026-06-24

# 6. Create api-v3 auth table + API key
docker exec -i ddp-agents-postgres-1 psql -U openstates -d openstates <<'SQL'
CREATE TABLE IF NOT EXISTS profiles_profile (
    id VARCHAR PRIMARY KEY, api_key VARCHAR, api_tier VARCHAR);
CREATE INDEX IF NOT EXISTS ix_profiles_profile_api_key ON profiles_profile (api_key);
INSERT INTO profiles_profile VALUES (
    '00000000-0000-0000-0000-000000000001',
    '00000000-0000-0000-0000-000000000001', 'unlimited') ON CONFLICT DO NOTHING;
SQL

# 7. Register launchd services (scraping is scheduled by ddp-sync, not launchd).
#    Both are system LaunchDaemons (migrated 2026-07-17, PLAN-cams-hardening-isolation
#    Phase 2, ddp-agents repo) — installed/managed via the `cams` CLI, not a bare
#    `launchctl bootstrap gui/...` against a `~/Library/LaunchAgents` plist:
sudo cams install-daemons

# 8. Run initial scrapes
./run-scrape.sh ut "session=2026"
./run-scrape.sh mi
# ... etc
```

---

## api.digitaldemocracyproject.org proxy

`ddp-api` exposes the local api-v3 at `/openstates/*` via WireGuard for services
that don't have direct tunnel access (e.g. ddp-broker-py). Real WireGuard IP and AWS
role/secret names below are in `RUNBOOK.internal.md` (not public).

**Route:** `GET|POST https://api.digitaldemocracyproject.org/openstates/{path}`
**Auth:** Standard ddp-api bearer token — `Authorization: Bearer <ddp-api-token>`
**Forwards to:** `http://<mac-studio-wireguard-ip>:8002/{path}` (Mac Studio over WireGuard)
**Internal key:** The UUID key for api-v3 is injected transparently as `x-api-key` header. Callers never supply it.
**Code:** `ddp-api/app/routes/openstates_proxy.py`
**Env vars (ddp-api):** `OPENSTATES_SERVICE_URL=http://<mac-studio-wireguard-ip>:8002` (only one needed)

**Test:**
```bash
curl -si -H "Authorization: Bearer <ddp-api-token>" \
  "https://api.digitaldemocracyproject.org/openstates/bills?jurisdiction=ut&session=2026&identifier=HB+5"
```

ddp-sync and votebot (EC2, have WireGuard) hit `http://<mac-studio-wireguard-ip>:8002` directly at cutover —
they use the internal UUID key, **not** a ddp-api bearer token. ddp-broker-py (EC2, no WireGuard)
goes through `https://api.digitaldemocracyproject.org/openstates` and needs a ddp-api bearer token.

### ddp-api read key for the OpenStates proxy (issued 2026-06-25)

> **⚠️ 2026-06-27:** the `ddp-ro-…` key issued 2026-06-25 **is** persisted in the org-credentials
> secret — stored as `key_hash` (sha256), by design; the plaintext is shown once at issuance and is not
> recoverable. The `{"detail":"Invalid Bearer token"}` failure was a **wrong/lost plaintext**, not a
> missing key: the token being sent didn't hash to the stored `key_hash`. **Fix:** compare
> `printf '%s' "$TOKEN" | shasum -a 256 | cut -d' ' -f1` against the stored hash; if it differs and the
> original plaintext is lost, **rotate** (`POST /admin/keys/<id>/rotate`) to mint a fresh plaintext and
> update `DDP_OPENSTATES_BEARER_TOKEN` in prod ddp-broker-py. (Separately, the key store is being
> **decoupled onto a dedicated api-keys secret** for separation of concerns — ddp-api
> `PLAN_key_management.md` addendum 2026-06-27 — independent of this token issue, not yet deployed.)

A **read-scoped** managed key (`ddp-ro-…`) was issued for OpenStates consumers and loaded into
**prod ddp-broker-py** as `DDP_OPENSTATES_BEARER_TOKEN` (with `DDP_OPENSTATES_API_ROOT=https://api.digitaldemocracyproject.org/openstates`).
ddp-broker-py decides which jurisdictions it switches on from each state's go-live `status` in the manifest
(OPEN-1328, BROKER-715); the old `DDP_OPENSTATES_JURISDICTIONS` list and the manifest's routing flag
are gone. (Historical: cutover used to be gradual and per-jurisdiction through that list, starting empty and adding
canaries such as `UT,MI`.)

**Key management** (admin auth — `Bearer $API_BEARER_TOKEN` or a `ddp-admin-…` key):
```bash
BASE=https://api.digitaldemocracyproject.org
curl -s -X POST "$BASE/admin/keys" -H "Authorization: Bearer $ADMIN" -H "Content-Type: application/json" \
  -d '{"name":"open-states-replica-read-only","scopes":["read"]}'   # issue (plaintext shown once)
curl -s "$BASE/admin/keys" -H "Authorization: Bearer $ADMIN"                 # list
curl -s -X DELETE "$BASE/admin/keys/<id>" -H "Authorization: Bearer $ADMIN"  # revoke
```
The ddp-api EC2 role needs **`secretsmanager:PutSecretValue`** on the org-credentials secret
for issuance/revocation/rotation (read-only `GetSecretValue` makes the *service* work but 500s on issue).
(Once the api-keys decoupling is deployed, that grant moves to the new secret; the
rewritten persist path also **500s loudly** on a missing-`PutSecretValue` write rather than silently
falling back to a local file. Exact role/secret names are in `RUNBOOK.internal.md`, not public.)
**ddp-api logs → journald:** `journalctl -u ddp-api -n 50` (the old `/var/log/ddp-api.*` file redirect
is removed; see ddp-api README).

---

## Session dates: upstream versus our fork (OPEN-1265)
Why: Voatz polls expire on the last day of a state's regular session, taken from our `legislative_sessions` list in the scrapers fork.
* **Run it by hand:** `python3 check-session-dates.py --out /tmp/session-date-status.json --candidates /tmp/c.json` (about 90 s for 40 states; read-only). Read `summary` first (`states_failed` must be empty), then each state's `differences` and `needs_candidate`.
* **Record a candidate you found on the legislature's own calendar:** `python3 check-session-dates.py --candidates logs/session-date-candidates.json --record-candidate oh 136 2026-12-31 --source https://<the legislature's page> --read-on 2026-12-03`. A candidate is a note, not a change.
* **To change a date:** a pull request to the scrapers fork with the official source in its comment (OPEN-1247 is the pattern); never edit the list from this check.
* **What an alert looks like and how often (ddp-sync job):** one message listing the NEW differences (first 8 and the count) and how many sessions need a real source; a difference already reported is not repeated, and one that goes away and comes back is reported again. **The first time the job is enabled it reports every difference that exists then, once** (a backlog message, expected). A state that could not be read (GitHub error, a missing or unparsable file) is a failure for that state, never "no change": it alerts on the first and third consecutive run, then weekly; a run with a failed state never forgets the differences already reported.
* **The schedule row** is in ddp-sync (`openstates_scrape.session_date_check`, ships disabled); enabling it is a one-line yaml change that a running ddp-sync picks up within a minute (SYNC-232).

## Cutover (future — not yet)

When the shadow pipeline has run reliably for ≥4 weeks:

1. Make `OPENSTATES_API_BASE` env-configurable in 7 files across ddp-broker-py, ddp-sync, votebot
2. Fix `GET /people/{id}` → `GET /people?id=` in `votebot/services/bill_votes.py`
3. Fix WA biennial + US Congress session aliases in votebot's `BillVotesService.get_bill_info()`
4. Set env vars per service:
   - `ddp-broker-py`: `OPENSTATES_API_BASE=http://localhost:8002`
   - `ddp-sync` (EC2): `OPENSTATES_API_BASE=http://<mac-studio-wireguard-ip>:8002`
   - `votebot` (EC2): `OPENSTATES_API_BASE=http://<mac-studio-wireguard-ip>:8002`
5. `OPENSTATES_API_KEY=00000000-0000-0000-0000-000000000001` in all three

Revert = restore original env vars + restart. No image rebuild.
