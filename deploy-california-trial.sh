#!/usr/bin/env bash
# OPEN-1017: build, check and push the California TRIAL image, and register its throwaway task definition. Run by a person
# on the Mac, as yourself (it needs the dev .env's AWS credentials), and ONLY after Ramon has said go on OPEN-1017.
#
#   bash deploy-california-trial.sh              # build + check + push, then register `ddp-scrapers-ca-trial`
#   BUILD_ONLY=1 bash deploy-california-trial.sh # build + check on the test VM; push and register nothing
#
# It does not touch the shared image, the `ddp-scrapers` or `ddp-scrapers-db` task definitions, or deploy-scrapers-image.sh.
# It builds on the live ddp-scrapers image (whatever the family's latest revision runs), adds MariaDB (Dockerfile.california),
# pushes under its own tag `ca-trial-N` (ECR tags are immutable; the `vN` tags of the shared image are never reused) and
# registers a NEW family `ddp-scrapers-ca-trial`. Nothing is launched: the run is a separate step (RUNBOOK.md, "California on
# Fargate: the timed trial"). Same Docker rule as deploy-scrapers-image.sh (OPEN-860): the Mac's TEST Docker VM, never the main one.
set -euo pipefail

REGION=us-east-1
REPO=350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers
WORK=/tmp/ddp-open-states-ca-trial
DEV_ENV="$HOME/Developer/repos/ddp-open-states-dev/.env"
say() { printf '\n==> %s\n' "$*"; }
die() { printf '\nSTOP: %s\n' "$*" >&2; exit 1; }

say "0a. Which Docker: the test VM on DDP-HOT, never the main VM (OPEN-860)"
COLIMA_TEST_SH="${DDP_COLIMA_TEST_SH:-$HOME/Developer/repos/ddp-agents/deployment/scripts/colima-test.sh}"
[ -r "$COLIMA_TEST_SH" ] || die "$COLIMA_TEST_SH not found, so the test Docker VM cannot be used. Nothing was built."
WHY=$(bash "$COLIMA_TEST_SH" check 2>&1) || die "the test Docker VM is not available. Nothing was built: $WHY"
TEST_DOCKER_HOST=$(bash "$COLIMA_TEST_SH" docker-host) || die "colima-test.sh could not name the test Docker VM's socket."
case "$TEST_DOCKER_HOST" in unix:///?*) ;; *) die "colima-test.sh gave '$TEST_DOCKER_HOST', not a unix:// address. Nothing was built." ;; esac
DOCKER_HOST=$TEST_DOCKER_HOST
export DOCKER_HOST
docker info >/dev/null 2>&1 || die "the test Docker VM is not running ($TEST_DOCKER_HOST). Start it with: $COLIMA_TEST_SH colima start"
echo "Docker: the test VM ($TEST_DOCKER_HOST)"
cleanup() { rm -rf "$WORK"; DOCKER_HOST=$TEST_DOCKER_HOST docker builder prune -af >/dev/null 2>&1 || true; }
trap cleanup EXIT

say "0. AWS access (IAM credentials come from the dev .env)"
[ -f "$DEV_ENV" ] || die "$DEV_ENV not found"
set -a; source "$DEV_ENV"; set +a
DOCKER_HOST=$TEST_DOCKER_HOST; export DOCKER_HOST   # a DOCKER_HOST in the dev .env must never move the build to another VM
export AWS_DEFAULT_REGION=$REGION AWS_REGION=$REGION
aws sts get-caller-identity >/dev/null 2>&1 || die "the AWS credentials in $DEV_ENV were rejected"

say "1. Fresh clone of main (the files this builds are Dockerfile.california and docker-entrypoint-california.sh)"
rm -rf "$WORK"
git clone -q --branch main --depth 1 https://github.com/Digital-Democracy-Project/ddp-open-states.git "$WORK"
cd "$WORK"
git log --oneline -1
[ -f Dockerfile.california ] || die "Dockerfile.california is not on main yet; merge the OPEN-1017 PR first"
aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "${REPO%%/*}" >/dev/null

say "2. The live image to build on, and the next unused tag"
aws ecs describe-task-definition --task-definition ddp-scrapers --region "$REGION" --query taskDefinition > /tmp/ca-trial-current.json
BASE=$(python3 -c "import json; print(json.load(open('/tmp/ca-trial-current.json'))['containerDefinitions'][0]['image'])")
echo "base: $BASE"
TAGS=$(aws ecr describe-images --repository-name ddp-scrapers --region "$REGION" --query 'imageDetails[].imageTags[]' --output text)
N=$(printf '%s\n' $TAGS | python3 -c "
import re, sys
nums = [int(m.group(1)) for l in sys.stdin if (m := re.fullmatch(r'ca-trial-(\d+)', l.strip()))]
print(max(nums) + 1 if nums else 1)")
TAG="ca-trial-$N"
IMG="$REPO:$TAG"
echo "building $IMG"
echo "-- the throwaway task definition is made and checked NOW, before anything is built or pushed (it refuses a definition that"
echo "   carries the database login or has no single 'scraper' container)"
python3 "$WORK/california_trial_taskdef.py" /tmp/ca-trial-current.json /tmp/ca-trial-new.json "$TAG"

say "3. Build (on the live image; no --no-cache needed, the base already carries the forks)"
DOCKER_BUILDKIT=1 docker build --platform linux/arm64 --build-arg BASE_IMAGE="$BASE" -t "$IMG" -f Dockerfile.california . 2>&1 | tee "/tmp/ca-trial-$TAG.log" | tail -8

say "4. Verify inside the image BEFORE pushing (no network, no download)"
docker run --rm --entrypoint python3 "$IMG" -c "import MySQLdb, sqlalchemy; print('MySQLdb', MySQLdb.version_info, 'SQLAlchemy', sqlalchemy.__version__)"
docker run --rm --entrypoint mariadbd "$IMG" --version
docker run --rm --entrypoint bash "$IMG" -c "which wget unzip && test -x /app/docker-entrypoint-california.sh && echo entrypoint OK"
docker run --rm -e PYTHONPATH=/opt/openstates-scrapers:/opt/openstates-scrapers/scrapers --entrypoint python3 "$IMG" -c \
  "import scrapers.ca.download, scrapers.ca.bills; print('California loader and scraper import OK')"
echo "-- the packaged MariaDB starts as the unprivileged scraper user, with its grant tables ON, MySQLdb reaches it over TCP and a GRANT (the Legislature's loader runs one) succeeds (no network, no download)"
docker run --rm --network none --entrypoint bash "$IMG" -c 'set -e; test "$(id -un)" = scraper; D=/tmp/dbcheck; mkdir -p "$D"
  mariadb-install-db --datadir="$D" --auth-root-authentication-method=normal --skip-test-db >/dev/null 2>&1
  mariadbd --datadir="$D" --socket="$D/s.sock" --pid-file="$D/m.pid" --bind-address=127.0.0.1 --local-infile=1 >/tmp/dbcheck.log 2>&1 &
  for _ in $(seq 1 30); do mariadb-admin --host=127.0.0.1 --user=root ping --silent >/dev/null 2>&1 && break; sleep 1; done
  python3 -c "import MySQLdb; c = MySQLdb.connect(host=\"127.0.0.1\", user=\"root\", passwd=\"\", local_infile=1); c.cursor().execute(\"SELECT 1\"); c.cursor().execute(\"GRANT ALL ON capublic.* TO capublic@'%' IDENTIFIED BY 'capublic'\"); print(\"MariaDB as \" + __import__(\"getpass\").getuser() + \" and MySQLdb over TCP: OK\")"'
echo "-- the base image's own entrypoint is still there for the scrape step"
docker run --rm --entrypoint bash "$IMG" -c "test -x /app/docker-entrypoint.sh && echo base entrypoint OK"
[ "${BUILD_ONLY:-}" = "1" ] && { echo "BUILD_ONLY: built and checked $IMG; nothing pushed or registered."; exit 0; }

say "5. Push $IMG"
docker push "$IMG" | tail -3

say "6. Register the throwaway task definition family ddp-scrapers-ca-trial (a NEW family; ddp-scrapers is not changed)"
aws ecs register-task-definition --region "$REGION" --cli-input-json file:///tmp/ca-trial-new.json \
    --query 'taskDefinition.[family,revision]' --output text
echo
echo "Registered. Nothing is running. To run the trial, see RUNBOOK.md, 'California on Fargate: the timed trial (OPEN-1017)'."
