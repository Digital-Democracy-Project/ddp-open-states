#!/usr/bin/env bash
# OPEN-101: repeatable refresh (checkout+pull+rebuild+redeploy) for the api-v3 fork.
#
# Every patch so far (PR #1, PR #2/OPEN-13, OPEN-118) has needed a fully manual pull/rebuild/
# redeploy cycle -- and the first time that manual cycle ran (2026-07-29), it used a bare
# `docker-compose ... up -d --force-recreate` with no service name, which also recreated the
# *shared* dedicated Postgres (`ddp-openstates-postgres-1`, :5433 -- the same DB native
# scrapers write to) and killed two live scrapes (va, ut) mid-write. This script's whole
# reason to exist is closing that exact failure mode: every docker-compose invocation below is
# explicitly scoped to the `api` service (never a bare `up -d`/`--force-recreate`), passes
# `--no-deps` so compose won't even consider `api`'s `depends_on: postgres` (belt-and-
# suspenders on top of the explicit scoping -- pm-review's own question was "could
# --force-recreate on a named service ever still cascade to its dependencies?", and this
# removes that ambiguity structurally rather than relying on observed behavior), and verifies
# postgres's container start-time is unchanged after the fact rather than trusting either of
# those on faith.
#
# Unlike apply-local-patches.sh, this doesn't need the worktree-lock/scrape-running check --
# api-v3's checkout is only ever read at `docker-compose build` time (the Dockerfile's
# `COPY . /app`), not live by a running process the way openstates-core/openstates-scrapers
# are (installed editable into the scrape venv).
#
# OPEN-1834 (HOUSE-RULES rule 20: images are built on the TEST Docker VM only): this script no longer builds on the
# default VM. It builds the api image under the test VM's context (`eval "$(colima-test.sh env)"`, and `docker context
# show` must read colima-test, else it refuses and builds nothing), carries the SAME image to the real VM with
# `docker save | docker --context <real> load` (no second build), checks both sides hold one image id, and only then
# recreates the `api` service on the real VM with `--no-build --no-deps --force-recreate`. Every check above is kept, in
# the same order. `--dry-run` prints the plan and changes nothing (no pull, no sync, no build, no load, no recreate).
# Settings (environment): DDP_COLIMA_TEST_SH (path of ddp-agents' colima-test.sh), REAL_DOCKER_CONTEXT (default
# `colima`, the production VM). It starts, stops and restarts no VM, and leaves no DOCKER_HOST / context change behind
# (the test context is set only inside subshells).
#   SCRAPERS_IMAGE_CORE=<40-character commit> ./refresh-api-v3.sh [--dry-run]
#
# Run manually after merging a PR to Digital-Democracy-Project/api-v3's main -- no cron/
# scheduling wired up yet (deploys are still infrequent enough that this is fine; revisit if
# that changes, same call PLAN-fork-management.md §5.F made for drift visibility).
set -euo pipefail

DRY_RUN=0
for arg in "$@"; do
    case "$arg" in
        --dry-run) DRY_RUN=1 ;;
        *) echo "usage: $0 [--dry-run]" >&2; exit 2 ;;
    esac
done

# The paths can be overridden (the tests do); the defaults are the production checkout.
API_V3_DIR="${API_V3_DIR:-/Users/agentsmith/Developer/repos/ddp-open-states/api-v3}"
COMPOSE_DIR="${COMPOSE_DIR:-/Users/agentsmith/Developer/repos/ddp-open-states/deploy}"
COMPOSE_FILE="docker-compose.ddp.yml"
LOG="${LOG:-/Users/agentsmith/Developer/repos/ddp-open-states/logs/os-api.log}"
REPO_DIR="${REPO_DIR:-$(cd "$(dirname "$0")" && pwd)}"   # where check-core-pin-drift.py lives (OPEN-579)

COLIMA_TEST_SH="${DDP_COLIMA_TEST_SH:-$HOME/Developer/repos/ddp-agents/deployment/scripts/colima-test.sh}"
REAL_DOCKER_CONTEXT="${REAL_DOCKER_CONTEXT:-colima}"   # the production (default) VM's context
IMAGE="ddp-openstates-api:local"                         # image: in deploy/docker-compose.ddp.yml's api service

log() { echo "$(date -u '+%Y-%m-%dT%H:%M:%SZ') [refresh-api-v3] $*" | tee -a "$LOG"; }

# OPEN-1834 / rule 20: run a command under the TEST VM's context, in a subshell so nothing leaks into this shell.
# Refuses (exit 1, nothing run) unless `docker context show` and the daemon's name both say colima-test. A missing or
# failing helper refuses too (its output is captured first: `eval "$(false)"` would succeed).
test_vm() (
    [ -r "$COLIMA_TEST_SH" ] || { log "FATAL: $COLIMA_TEST_SH not found, so the test Docker VM cannot be used. Nothing was built."; exit 1; }
    env_lines="$(bash "$COLIMA_TEST_SH" env)" || { log "FATAL: colima-test.sh env failed, so the test Docker VM cannot be used. Nothing was built."; exit 1; }
    eval "$env_lines"
    ctx="$(docker context show 2>/dev/null)" || ctx=""
    [ "$ctx" = "colima-test" ] || { log "FATAL: the Docker context is '$ctx', not colima-test. Images are built on the test VM only (HOUSE-RULES rule 20). Nothing was built."; exit 1; }
    name="$(docker info --format '{{.Name}}' 2>/dev/null)" || name=""
    [ "$name" = "colima-test" ] || { log "FATAL: the Docker daemon is '$name', not colima-test (is the test VM running?). Nothing was built."; exit 1; }
    # docker-compose (a separate client) may read the context differently from the docker CLI: pin BOTH to the checked
    # context's own socket address, so the daemon that was checked is the daemon that builds.
    host="$(docker context inspect colima-test --format '{{.Endpoints.docker.Host}}' 2>/dev/null)" || host=""
    case "$host" in unix:///?*) ;; *) log "FATAL: could not read the colima-test context's socket ('$host'). Nothing was built."; exit 1 ;; esac
    export DOCKER_HOST="$host"
    "$@"
)
# A command on the real (default) VM: the context is named AND pinned to its own socket address (compose reads either),
# and an exported DOCKER_HOST of the caller's (which would beat the context) is dropped.
real_vm() (
    host="$(env -u DOCKER_HOST -u DOCKER_CONTEXT docker context inspect "$REAL_DOCKER_CONTEXT" --format '{{.Endpoints.docker.Host}}' 2>/dev/null)" || host=""
    case "$host" in unix:///?*) ;; *) log "FATAL: could not read the $REAL_DOCKER_CONTEXT context's socket ('$host'); nothing was changed."; exit 1 ;; esac
    DOCKER_HOST="$host" DOCKER_CONTEXT="$REAL_DOCKER_CONTEXT" exec "$@"
)

case "$REAL_DOCKER_CONTEXT" in ""|colima-test) log "FATAL: REAL_DOCKER_CONTEXT must name the real VM's context, not '${REAL_DOCKER_CONTEXT}'. Nothing was built."; exit 1 ;; esac
test_vm true   # refuse before touching anything (the pull, the manifest, the build)

if [ "$DRY_RUN" = 1 ]; then
    cat <<PLAN
DRY RUN: nothing is pulled, synced, built, saved, loaded or recreated.
  build context : colima-test (eval "\$($COLIMA_TEST_SH env)"; refuses unless it is colima-test)
  real context  : $REAL_DOCKER_CONTEXT (the default VM that runs the api container)
  image         : $IMAGE (build arg DDP_CORE_SHA = ${SCRAPERS_IMAGE_CORE:-${SCRAPERS_IMAGE:-NOT GIVEN: a real run stops before the build}})
  plan          :
    1. git checkout main && git pull origin main in $API_V3_DIR
    2. bash $COMPOSE_DIR/sync-manifest.sh
    3. [colima-test] docker-compose -f $COMPOSE_FILE build api
    4. [colima-test] docker save $IMAGE | docker --context $REAL_DOCKER_CONTEXT load   (no rebuild)
    5. refuse unless the image id is the same on both VMs
    6. [$REAL_DOCKER_CONTEXT] docker-compose -f $COMPOSE_FILE up -d --no-build --no-deps --force-recreate api
    7. check Postgres start time unchanged, wait up to 60 s for healthy, run check-core-pin-drift.py
PLAN
    exit 0
fi

cd "$API_V3_DIR"
before="$(git rev-parse --short HEAD)"
git checkout main
git pull origin main
after="$(git rev-parse --short HEAD)"
log "api-v3: $before -> $after"

if [ "$before" = "$after" ]; then
    log "no new commits -- rebuilding/redeploying anyway (idempotent, matches OPEN-101's own manual-cycle precedent of always rebuilding after a pull)"
fi

POSTGRES_CONTAINER="ddp-openstates-postgres-1"
API_CONTAINER="ddp-openstates-api-1"

# The core safety property this script exists for -- verified on every run, not just once by
# hand. `api` depends_on postgres (service_healthy) in docker-compose.ddp.yml, so recreating
# `api` alone could in principle still touch postgres if compose ever decided a dependency
# needed restarting too. `--no-deps` removes that ambiguity structurally (compose won't even
# consider postgres); this start-time check catches it anyway if compose's behavior ever
# changes underneath this script.
postgres_started_before="$(real_vm docker inspect --format '{{.State.StartedAt}}' "$POSTGRES_CONTAINER")"

cd "$COMPOSE_DIR"
# OPEN-483: refresh api-v3's copy of jurisdictions.yaml BEFORE any docker-compose call. The compose file mounts
# deploy/manifest/; without it `up` makes Docker create an empty directory there and /ddp/enrollment answers 503. A
# failed sync (set -e) stops the refresh before the build and before the container is touched.
bash "$COMPOSE_DIR/sync-manifest.sh" 2>&1 | tee -a "$LOG"
log "api-v3's copy of jurisdictions.yaml refreshed (deploy/sync-manifest.sh)"
# OPEN-586: build api-v3 at the live scrapers image's core commit (deploy/Dockerfile.ddp's DDP_CORE_SHA), so the two
# run one commit and a rebuild never asks GitHub which commit main is. Say which image is live: SCRAPERS_IMAGE=<ref>
# (read on this host) or SCRAPERS_IMAGE_CORE=<full sha>. Without either (or with an unreadable image) this stops here,
# before the build, with the running container untouched.
image_arg=()
if [ -n "${SCRAPERS_IMAGE:-}" ]; then image_arg=(--image "$SCRAPERS_IMAGE"); fi
if [ -n "${SCRAPERS_IMAGE_CORE:-}" ]; then image_arg+=(--image-core "$SCRAPERS_IMAGE_CORE"); fi
set +e
DDP_CORE_SHA="$(test_vm python3 "$REPO_DIR/check-core-pin-drift.py" --print-image-core ${image_arg[@]+"${image_arg[@]}"} 2>&1)"
core_rc=$?
set -e
if [ "$core_rc" -ne 0 ]; then
    log "FATAL: could not read the scrapers image's core commit, so nothing was built: $DDP_CORE_SHA"
    exit "$core_rc"
fi
export DDP_CORE_SHA
log "building $IMAGE on the test VM at openstates-core $DDP_CORE_SHA (the scrapers image's)"
test_vm docker-compose -f "$COMPOSE_FILE" build api

# Carry that same image to the real VM (no second build), then make sure both sides hold one image id.
log "carrying $IMAGE to the $REAL_DOCKER_CONTEXT VM (docker save | docker load)"
test_vm docker save "$IMAGE" | env -u DOCKER_HOST -u DOCKER_CONTEXT docker --context "$REAL_DOCKER_CONTEXT" load
built_id="$(test_vm docker image inspect --format '{{.Id}}' "$IMAGE")"
loaded_id="$(real_vm docker image inspect --format '{{.Id}}' "$IMAGE")"
if [ -z "$built_id" ] || [ "$built_id" != "$loaded_id" ]; then
    log "FATAL: the image id differs between the test VM ($built_id) and the $REAL_DOCKER_CONTEXT VM ($loaded_id), so the api container was NOT recreated"
    exit 1
fi
log "image $built_id is on both VMs"

log "recreating the api container only on the $REAL_DOCKER_CONTEXT VM -- scoped to 'api', --no-build --no-deps, see header comment"
real_vm docker-compose -f "$COMPOSE_FILE" up -d --no-build --no-deps --force-recreate api

postgres_started_after="$(real_vm docker inspect --format '{{.State.StartedAt}}' "$POSTGRES_CONTAINER")"
if [ "$postgres_started_before" != "$postgres_started_after" ]; then
    log "FATAL: $POSTGRES_CONTAINER's start time changed ($postgres_started_before -> $postgres_started_after) -- it was recreated/restarted, which this script must never do. Investigate immediately -- this is the exact 2026-07-29 failure mode."
    exit 1
fi
log "$POSTGRES_CONTAINER confirmed untouched (start time unchanged)"

# Bounded wait for the api container's own healthcheck rather than trusting `up -d`'s exit
# code alone -- a container can start successfully and still fail its healthcheck a few
# seconds later (e.g. a bad migration, a crashed worker).
log "waiting for $API_CONTAINER to report healthy..."
attempts=0
until [ "$(real_vm docker inspect --format '{{.State.Health.Status}}' "$API_CONTAINER" 2>/dev/null)" = "healthy" ]; do
    attempts=$((attempts + 1))
    if [ "$attempts" -ge 20 ]; then
        log "FATAL: $API_CONTAINER did not report healthy within 60s of being recreated -- check 'docker logs $API_CONTAINER'"
        exit 1
    fi
    sleep 3
done

log "api-v3 refresh complete -- $API_CONTAINER healthy, $POSTGRES_CONTAINER untouched"

# OPEN-579/OPEN-586: confirm what the rebuilt container actually installed is the image's commit (the commit the build used, read above).
set +e
real_vm python3 "$REPO_DIR/check-core-pin-drift.py" --container "$API_CONTAINER" --image-core "$DDP_CORE_SHA" 2>&1 | tee -a "$LOG"
drift_rc=${PIPESTATUS[0]}
set -e
if [ "$drift_rc" -ne 0 ]; then
    log "FATAL: core pin drift check exited $drift_rc (see above): api-v3 and the scrapers image run different openstates-core commits, or one could not be read"
    exit "$drift_rc"
fi
