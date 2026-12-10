#!/usr/bin/env bash
# Build, verify, push and register a new ddp-scrapers image -- the one command a human operator runs
# to deploy scraper changes to Fargate. Follows RUNBOOK.md -> "Deploying a Fargate image change".
# Run on the Mac (never the EC2 host), as yourself: it loads the AWS IAM credentials and the GitHub
# token from the dev checkout's .env, which an agent session can't be expected to read.
#
#   bash deploy-scrapers-image.sh              # verifies, pushes, then registers the new revision
#   CONFIRM=1 bash deploy-scrapers-image.sh    # same, but asks before the one step that goes live
#   TASK_RDS_SECRET_ARN=<arn> TASK_RDS_HOST=<host> TASK_RDS_PORT=5432 TASK_RDS_DBNAME=<db> \
#     bash deploy-scrapers-image.sh            # OPEN-633/639: also gives the ddp-scrapers-db definition (load and
#                                              # archive only) the RDS secret, once; later revisions copy it forward
#
#   DB_DROP_PLAIN_ENV=VA_API_KEY,CONGRESS_GOV_API_KEY \
#     bash deploy-scrapers-image.sh            # OPEN-880: removes those plain entries from ddp-scrapers-db only
#   COLLECTION_PLAIN_TO_SECRET=VA_API_KEY,CONGRESS_GOV_API_KEY TASK_VA_API_KEY_SECRET_ARN=<arn> \
#     TASK_CONGRESS_GOV_API_KEY_SECRET_ARN=<arn> bash deploy-scrapers-image.sh
#                                              # OPEN-880: on ddp-scrapers, those names become secrets (one secret ARN, or ARN:json-key::, each)
#                                              # and the plain entries are dropped; later revisions copy them forward
#
#   ADD_SECRET_ENTRIES=LEGISCAN_API_KEY TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY=VA_API_KEY \
#     bash deploy-scrapers-image.sh            # OPEN-1528 (PREFERRED: no ARN to look up): the new entry's value is the live VA_API_KEY entry's
#                                              # secret ARN with the new name as JSON key (all five keys share one secret; any works). Or give
#                                              # TASK_LEGISCAN_API_KEY_SECRET_ARN='<secret ARN>:LEGISCAN_API_KEY::' instead (not both).
#                                              # OPEN-1526: ADDS a new secrets entry to ddp-scrapers (shared; ca copies it from the new
#                                              # revision, db is untouched); same value again: "already present"; another value: stops
#
# OPEN-1131: the same run also builds the California image (Dockerfile.california, MariaDB inside the task) ON the image it just
# built, checks it (check-california-image.sh), pushes it as <repo>:ca-<tag> and registers its own family `ddp-scrapers-ca`, copied
# from the new ddp-scrapers revision with California's size. That family never carries the database login. The California image
# is therefore rebuilt on every shared release and never left on an old base; if it fails its checks nothing is pushed at all.
#
# OPEN-1148: DDP_CORE_REF=<branch | tag | full 40-character commit sha> (default main: unchanged) is the core the image carries,
# passed to the shared build as --build-arg OPENSTATES_CORE_REF. Pin it to the core api-v3 and ddp-sync already run and the
# image needs no pin cycle. A sha is fetched directly, and the script stops, before anything is pushed, unless the image
# records exactly that sha. California's image is built on the shared one and inherits its core.
#   DDP_CORE_REF=034a1d5c235d195d55bf20c5b859da991339daf2 bash deploy-scrapers-image.sh
#
# Stops at the first failed check. Nothing goes live until the final register step.
#
# The image is built and checked on the Mac's TEST Docker VM (Colima profile `test`, on /Volumes/DDP-HOT), never on the
# main VM that runs CAMS's Postgres and Redis (OPEN-860, AGENTS-250): a --no-cache build of both forks filled the main
# VM's disk to 99% twice. If the test VM is not available the script stops before doing anything; it never falls back.
# DDP_COLIMA_TEST_SH overrides the path of ddp-agents' colima-test.sh (the script's own tests use it).
#
# OPEN-1418: one run at a time, in its own private working directory. The old fixed /tmp/ddp-open-states-deploy was wiped by
# `rm -rf` at the start of ANY run (the script's own test runs it with stand-in docker/aws/git), which deleted a real build's
# clone between the shared build and step 4b ("Dockerfile.california not found", twice on 2026-12-08). Now: a lock directory
# (a second run stops at once and names the holder's pid), a mktemp -d working directory removed on exit, and the files every
# later step needs are checked right after the clone and again at 4b. DDP_DEPLOY_TMP (default /tmp: working directory, build
# logs and task-definition files) and DDP_DEPLOY_LOCK_DIR (default /tmp/deploy-scrapers-image.lock) exist for the tests, so a
# test run never touches the real ones.
set -euo pipefail

REGION=us-east-1
REPO=350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers
CLUSTER=ddp-scrapers
TMPBASE="${DDP_DEPLOY_TMP:-/tmp}"
DEV_ENV="$HOME/Developer/repos/ddp-open-states-dev/.env"
say() { printf '\n==> %s\n' "$*"; }
die() { printf '\nSTOP: %s\n' "$*" >&2; exit 1; }
CORE_REF="${DDP_CORE_REF:-main}"
printf '%s' "$CORE_REF" | grep -Eq '^[A-Za-z0-9][A-Za-z0-9._/-]{0,99}$' || die "DDP_CORE_REF '$CORE_REF' is not a branch, tag or full commit sha. Nothing was built."
if printf '%s' "$CORE_REF" | grep -Eq '^[0-9a-f]{7,39}$'; then die "DDP_CORE_REF '$CORE_REF' looks like a short commit sha: give all 40 characters. Nothing was built."; fi

# RUN-GUARD (OPEN-1418)
LOCK="${DDP_DEPLOY_LOCK_DIR:-/tmp/deploy-scrapers-image.lock}"
LOCK_HELD=0
WORK=
# On exit: this run's private directory (the build token copy .env is in it) and, LAST, the lock, only if THIS run took it.
drop_work() { if [ -n "$WORK" ]; then rm -rf "$WORK" || true; fi; }
drop_lock() { if [ "$LOCK_HELD" = 1 ]; then rm -rf "$LOCK" || true; fi; }
trap 'drop_work; drop_lock' EXIT
if ! mkdir "$LOCK" 2>/dev/null; then
    HOLDER=$(cat "$LOCK/pid" 2>/dev/null || true)
    if [ -n "$HOLDER" ] && kill -0 "$HOLDER" 2>/dev/null; then
        die "another deploy-scrapers-image.sh run is in progress (pid $HOLDER, lock $LOCK). Nothing was touched. Wait for it to finish."
    fi
    die "the lock $LOCK exists but its holder (pid ${HOLDER:-not recorded}) is not running, or is still starting. If no deploy-scrapers-image.sh run is going, remove it with: rm -rf $LOCK . Nothing was touched."
fi
LOCK_HELD=1
echo "$$" > "$LOCK/pid"
WORK=$(mktemp -d "$TMPBASE/ddp-open-states-deploy.XXXXXX")
echo "this run: pid $$, working directory $WORK (removed on exit)"
# Every file the later steps read from the clone; checked right after the clone and again before the California build.
need_files() {
    local f
    for f in Dockerfile Dockerfile.california check-california-image.sh check-california-in-container.sh california_trial_taskdef.py; do
        [ -f "$WORK/$f" ] || die "$f is missing from the working directory $WORK ($1). Nothing was pushed or registered."
    done
}

say "0a. Which Docker: the test VM on DDP-HOT, never the main VM (OPEN-860)"
COLIMA_TEST_SH="${DDP_COLIMA_TEST_SH:-$HOME/Developer/repos/ddp-agents/deployment/scripts/colima-test.sh}"
[ -r "$COLIMA_TEST_SH" ] || die "$COLIMA_TEST_SH not found, so the test Docker VM cannot be used. Nothing was built (this script never builds on the main VM)."
WHY=$(bash "$COLIMA_TEST_SH" check 2>&1) || die "the test Docker VM is not available. Nothing was built: $WHY"
TEST_DOCKER_HOST=$(bash "$COLIMA_TEST_SH" docker-host) || die "colima-test.sh could not name the test Docker VM's socket. Nothing was built."
# An empty DOCKER_HOST means Docker's DEFAULT daemon, the main VM: so anything but a real socket address stops here.
case "$TEST_DOCKER_HOST" in unix:///?*) ;; *) die "colima-test.sh gave '$TEST_DOCKER_HOST' as the test Docker VM's socket, not a unix:// address. Nothing was built." ;; esac
DOCKER_HOST=$TEST_DOCKER_HOST
export DOCKER_HOST
docker info >/dev/null 2>&1 || die "the test Docker VM is set up but not running ($TEST_DOCKER_HOST). Nothing was built. Start it with: $COLIMA_TEST_SH colima start"
echo "Docker: the test VM ($TEST_DOCKER_HOST)"
# On exit, success or failure: delete the private directory (with the build token copy) and the lock, and empty the test VM's build cache (a --no-cache build of both
# forks leaves several GB of it; the main VM is never touched).
cleanup() {
    drop_work
    if DOCKER_HOST=$TEST_DOCKER_HOST docker builder prune -af >/dev/null 2>&1; then echo "build cache on the test VM emptied"
    else echo "(could not empty the build cache on the test VM; run: DOCKER_HOST=$TEST_DOCKER_HOST docker builder prune -af)"; fi
    drop_lock   # last: a new run must not start while this one still prunes the shared test VM's build cache
}
trap cleanup EXIT

say "0. AWS access (IAM credentials come from the dev .env, as in every earlier deploy)"
[ -f "$DEV_ENV" ] || die "$DEV_ENV not found"
set -a; source "$DEV_ENV"; set +a
DOCKER_HOST=$TEST_DOCKER_HOST; export DOCKER_HOST   # a DOCKER_HOST in the dev .env must never move the build to another VM
export AWS_DEFAULT_REGION=$REGION AWS_REGION=$REGION
aws sts get-caller-identity >/dev/null 2>&1 || die "the AWS credentials in $DEV_ENV were rejected (run: aws sts get-caller-identity)"
aws sts get-caller-identity --query Arn --output text
[ -n "${GITHUB_PERSONAL_ACCESS_TOKEN:-}" ] || die "GITHUB_PERSONAL_ACCESS_TOKEN not set in $DEV_ENV"

say "1. Fresh clone of main + build token (the token copy is deleted when this script exits)"
git clone -q --branch main --depth 1 https://github.com/Digital-Democracy-Project/ddp-open-states.git "$WORK"
cd "$WORK"
git log --oneline -1
need_files "the clone of main does not have it"
cp "$DEV_ENV" .env
aws ecr get-login-password --region "$REGION" | docker login --username AWS --password-stdin "${REPO%%/*}" >/dev/null

say "2. Next unused tag (ECR is immutable)"
TAGS=$(aws ecr describe-images --repository-name ddp-scrapers --region "$REGION" \
        --query 'imageDetails[].imageTags[]' --output text)
N=$(printf '%s\n' $TAGS | python3 -c "
import re, sys
nums = [int(m.group(1)) for l in sys.stdin if (m := re.fullmatch(r'v(\d+)', l.strip()))]
print(max(nums) + 1 if nums else 1)")
TAG="v$N"
IMG="$REPO:$TAG"
echo "highest existing tag: v$((N-1))  ->  building $TAG"

say "3. Build (--no-cache is required: both forks are cloned from main at build time)"
DOCKER_BUILDKIT=1 docker build --no-cache --platform linux/arm64 \
    --secret id=github_token,env=GITHUB_PERSONAL_ACCESS_TOKEN \
    --build-arg OPENSTATES_CORE_REF="$CORE_REF" \
    -t "$IMG" -f Dockerfile . 2>&1 | tee "$TMPBASE/deploy-$TAG.log" | tail -15
# (set -e + pipefail stops the script here if the build failed; the full log is /tmp/deploy-$TAG.log)

say "4. Verify inside the image BEFORE pushing"
docker run --rm --entrypoint /opt/venv/bin/python "$IMG" --version
docker run --rm --entrypoint pdftotext "$IMG" -v 2>&1 | head -1

echo "-- the code that will run is importable (both forks are cloned from main at build time)"
docker run --rm --entrypoint python3 "$IMG" -c \
  "import nc.bills, ut.bills, openstates.cli.text_extract, openstates.cli.update, pandas; print('imports OK')"

echo "-- end-to-end scrape smoke test: one Utah bill through the real os-update path (one request to le.utah.gov)"
OUT=$(docker run --rm --entrypoint /bin/sh "$IMG" -c \
  'os-update ut --scrape bills session=2025S2 bill_no=HB2001 --datadir /tmp/d --cachedir /tmp/c >/tmp/o.log 2>&1; \
   echo "RC=$?"; echo "SSL=$(grep -c SSLError /tmp/o.log)"; grep -m1 "bill:" /tmp/o.log' 2>&1)
echo "$OUT"
printf '%s\n' "$OUT" | grep -q '^RC=0$'   || die "UT smoke scrape did not exit 0"
printf '%s\n' "$OUT" | grep -q '^SSL=0$'  || die "UT smoke scrape hit an SSLError"
printf '%s\n' "$OUT" | grep -q 'bill: 1'  || die "UT smoke scrape did not produce 1 bill"
echo "-- the core commit the image records (OPEN-579; compared with api-v3's by check-core-pin-drift.py)"
CORE=$(docker run --rm --entrypoint cat "$IMG" /opt/openstates-core/DDP_CORE_COMMIT)
printf '%s\n' "$CORE" | grep -Eq '^[0-9a-f]{40}$' || die "the image has no core commit record (got: $CORE)"
echo "openstates-core $CORE (DDP_CORE_REF=$CORE_REF)"
# OPEN-1148: a pinned sha must be what the image carries, or nothing is pushed
if printf '%s' "$CORE_REF" | grep -Eq '^[0-9a-f]{40}$' && [ "$CORE" != "$CORE_REF" ]; then
    die "DDP_CORE_REF is $CORE_REF but the image carries $CORE. Nothing was pushed."
fi
echo "all image checks passed"

say "4b. California image (OPEN-1131): Dockerfile.california built ON $IMG and checked before anything is pushed"
cd "$WORK"
need_files "checked again before the California build"
CA_TAG="ca-$TAG"
CA_IMG="$REPO:$CA_TAG"
echo "building $CA_IMG on $IMG (the shared Dockerfile and image carry no MariaDB; only this one does)"
DOCKER_BUILDKIT=1 docker build --platform linux/arm64 --build-arg BASE_IMAGE="$IMG" \
    -t "$CA_IMG" -f Dockerfile.california . 2>&1 | tee "$TMPBASE/deploy-$CA_TAG.log" | tail -8
bash "$WORK/check-california-image.sh" "$CA_IMG"
echo "California image checks passed"

say "5. Push $IMG and $CA_IMG"
docker push "$IMG" | tail -3
docker push "$CA_IMG" | tail -3

say "6. Going live: register a new task-definition revision pointing at $TAG"
echo "ddp-sync launches the families 'ddp-scrapers' (collection, probe) and 'ddp-scrapers-db' (load, archive; OPEN-639); 'ddp-scrapers-ca'"
echo "(California, OPEN-1131) is registered with them but launched only when ddp-sync is told to (SYNC-217),"
echo "which ECS resolves to the LATEST ACTIVE revision, so the next launched task uses $TAG once both are registered."
echo "Tasks currently running on the cluster:"
aws ecs list-tasks --cluster "$CLUSTER" --region "$REGION" --query 'taskArns' --output text \
    || echo "(could not list running tasks, likely no ecs:ListTasks permission; continuing, this list is informational only)"
if [ "${CONFIRM:-}" = "1" ]; then   # opt-in prompt; the default follows the runbook and just registers
    read -r -p "Register the new revision now? [y/N] " ans
    [ "$ans" = "y" ] || [ "$ans" = "Y" ] || { echo "Not registered. $TAG and $CA_TAG are pushed and verified."; exit 0; }
fi
aws ecs describe-task-definition --task-definition ddp-scrapers --region "$REGION" \
    --query taskDefinition > "$TMPBASE/taskdef-current.json"
# OPEN-639: the load and archive tasks run from their own family, ddp-scrapers-db, the only one that may carry the
# database login. It does not exist before the first release with this script; the step below creates it only when
# AWS says exactly that, and stops on any other failure (an access or network error must never rebuild it and lose
# its secret).
set +e
aws ecs describe-task-definition --task-definition ddp-scrapers-db --region "$REGION" \
    --query taskDefinition > "$TMPBASE/taskdef-db-current.json" 2> "$TMPBASE/taskdef-db-describe.err"
echo $? > "$TMPBASE/taskdef-db-describe.rc"
set -e
TAG="$TAG" TMPBASE="$TMPBASE" python3 - <<'EOF'
import copy, json, os, re, sys

DB_FAMILY = 'ddp-scrapers-db'
SECRET_NAMES = {'RDS_USERNAME', 'RDS_PASSWORD'}
ADDRESS_NAMES = ('RDS_HOST', 'RDS_PORT', 'RDS_DBNAME')
DROP = ['taskDefinitionArn', 'revision', 'status', 'requiresAttributes', 'compatibilities',
        'registeredAt', 'registeredBy', 'deregisteredAt']


def next_revision(td):
    """The current revision with the new image tag and ECS's read-only fields removed."""
    td = copy.deepcopy(td)
    c = td['containerDefinitions'][0]
    print(td['family'] + ': previous image', c['image'])
    c['image'] = c['image'].rsplit(':', 1)[0] + ':' + os.environ['TAG']
    for k in DROP:
        td.pop(k, None)
    return td, c


def carries_login(c):
    """Any RDS_* name or DATABASE_URL, as a secret or a plain setting (ECS exposes both as environment variables)."""
    names = [x['name'] for x in c.get('secrets', []) + c.get('environment', [])]
    return any(n.startswith('RDS_') or n == 'DATABASE_URL' for n in names)


def name_list(var):
    """A comma-separated list of variable names from the environment (names only, never values)."""
    names = [n.strip() for n in os.environ.get(var, '').split(',') if n.strip()]
    if not all(re.fullmatch(r'[A-Z][A-Z0-9_]*', n) for n in names):
        raise SystemExit(var + ' has an entry that is not a variable name like VA_API_KEY (the entry is not printed)')
    if len(set(names)) != len(names):
        raise SystemExit(var + ' names the same entry twice')
    return names


def names_in(c, key):
    return {x['name'] for x in c.get(key, [])}


T = os.environ['TMPBASE'] + '/taskdef-'   # OPEN-1418: the run's own temp directory (default /tmp)
current = json.load(open(T + 'current.json'))
main, main_c = next_revision(current)
# OPEN-639: collection and probe tasks fetch and parse outside websites and never touch the database, so the
# ddp-scrapers family must never hold the login (ECS injects a definition's secrets into every task started from it).
if carries_login(main_c):
    raise SystemExit('ddp-scrapers carries RDS_* or DATABASE_URL entries; they belong on ' + DB_FAMILY +
                     ' only (OPEN-639). Remove them from ddp-scrapers before releasing.')

if open(T + 'db-describe.rc').read().strip() == '0':
    db, db_c = next_revision(json.load(open(T + 'db-current.json')))
elif not re.search(r'\(ClientException\) when calling the DescribeTaskDefinition operation: '
                   r'Unable to describe task definition\.\s*\Z', open(T + 'db-describe.err').read()):
    raise SystemExit('could not read ' + DB_FAMILY + ' (not a "does not exist" answer), so it is not rebuilt: ' +
                     open(T + 'db-describe.err').read().strip()[-300:])
else:
    created = copy.deepcopy(current)
    created['family'] = DB_FAMILY
    db, db_c = next_revision(created)
    print(DB_FAMILY + ': not registered yet; created from ddp-scrapers (same image, roles, size and logs)')

# OPEN-633 (D2): the load and archive tasks read the RDS login from their task definition's own secret instead of a
# DATABASE_URL launch variable. Every revision is copied from the current one, so once these entries exist they
# carry forward on every later image. They are added (or replaced) only when TASK_RDS_SECRET_ARN is given, together
# with the three fixed address values, and only ever on the DB family (OPEN-639). The execution role must already
# be allowed to read that secret (an IAM step, done first).
arn = os.environ.get('TASK_RDS_SECRET_ARN', '')
if arn:
    addr = {k: os.environ.get('TASK_' + k, '') for k in ADDRESS_NAMES}
    missing = [k for k, v in addr.items() if not v]
    if missing:
        raise SystemExit('TASK_RDS_SECRET_ARN is set but TASK_' + '/TASK_'.join(missing) + ' is not')
    if not db.get('executionRoleArn'):
        raise SystemExit(DB_FAMILY + ' has no execution role, so ECS cannot read the secret')
    want = {'RDS_USERNAME': arn + ':username::', 'RDS_PASSWORD': arn + ':password::'}
    db_c['secrets'] = [x for x in db_c.get('secrets', []) if x['name'] not in want] + \
                      [{'name': k, 'valueFrom': v} for k, v in want.items()]
    db_c['environment'] = [x for x in db_c.get('environment', []) if x['name'] not in addr] + \
                          [{'name': k, 'value': v} for k, v in addr.items()]
    print(DB_FAMILY + ': RDS secret entries set (RDS_USERNAME, RDS_PASSWORD, RDS_HOST, RDS_PORT, RDS_DBNAME)')
# OPEN-880: scraper API keys (read only by collection scrapers) do not belong in plain settings. On ddp-scrapers each
# named entry becomes a secrets entry (valueFrom = TASK_<NAME>_SECRET_ARN, one secret per name) and the plain entry is
# dropped; later revisions copy the secrets entry forward (next_revision copies the whole definition). Names and
# ARN variable names only are printed, never a value.
to_secret = name_list('COLLECTION_PLAIN_TO_SECRET')
# OPEN-1526: ADD_SECRET_ENTRIES adds a NEW secrets entry (no plain entry to convert) on ddp-scrapers, from the same TASK_<NAME>_SECRET_ARN
# input; the ARN checks below cover both lists.
add = name_list('ADD_SECRET_ENTRIES')
if set(add) & set(to_secret):
    raise SystemExit('ADD_SECRET_ENTRIES and COLLECTION_PLAIN_TO_SECRET name the same entry (' + ', '.join(sorted(set(add) & set(to_secret))) + ')')
if [n for n in add if n.startswith('RDS_') or n == 'DATABASE_URL']:
    raise SystemExit('ADD_SECRET_ENTRIES names an RDS_* or DATABASE_URL entry; the database login belongs on ' + DB_FAMILY + ' only (OPEN-639)')
# The value of each name: TASK_<NAME>_SECRET_ARN, or (ADD_SECRET_ENTRIES only) TASK_<NAME>_SECRET_FROM_ENTRY=<EXISTING_NAME>: the live
# ddp-scrapers entry EXISTING_NAME is `<ARN>:<KEY>::`; the new entry is `<same ARN>:<NAME>::` (one secret, a different JSON key), so no one
# has to look an ARN up in AWS. The five keys (INDIANA, NEW_YORK, DC, VA, CONGRESS) all reference the same secret, so any of them works.
value, derived = {n: os.environ.get('TASK_' + n + '_SECRET_ARN', '') for n in to_secret + add}, {}
for n in add:
    src = os.environ.get('TASK_' + n + '_SECRET_FROM_ENTRY', '')
    if src and value[n]:
        raise SystemExit('give exactly one of TASK_' + n + '_SECRET_ARN and TASK_' + n + '_SECRET_FROM_ENTRY, not both')
    if src:
        if not re.fullmatch(r'[A-Z][A-Z0-9_]*', src):
            raise SystemExit('TASK_' + n + '_SECRET_FROM_ENTRY is not a variable name like VA_API_KEY (the entry is not printed)')
        live = {x['name']: x['valueFrom'] for x in main_c.get('secrets', [])}
        if src not in live:
            raise SystemExit('TASK_' + n + '_SECRET_FROM_ENTRY=' + src + ': ddp-scrapers has no secrets entry of that name' +
                             (' (it is a plain environment entry)' if src in names_in(main_c, 'environment') else ''))
        m = re.fullmatch(r'(arn:aws[a-z-]*:secretsmanager:[a-z0-9-]+:\d{12}:secret:[A-Za-z0-9/_+=.@!-]+):[^:\s]+::', live[src])
        if not m:
            raise SystemExit('TASK_' + n + '_SECRET_FROM_ENTRY=' + src + ': its value is not <secret ARN>:<json-key>:: (the value is not printed)')
        value[n], derived[n] = m.group(1) + ':' + n + '::', src
report = []  # printed only once every refusal below has passed, so a refused release never reads as a success
no_arn = ['TASK_' + n + '_SECRET_ARN' for n in to_secret + add if not value[n]]
if no_arn:
    raise SystemExit('COLLECTION_PLAIN_TO_SECRET or ADD_SECRET_ENTRIES names an entry without its secret: set ' + ', '.join(no_arn))
# The value is ECS's valueFrom: a Secrets Manager ARN (the whole secret), or <arn>:<json-key>:: (one key of a
# multi-key secret, non-empty key). Only the variable name is reported.
bad_arn = ['TASK_' + n + '_SECRET_ARN' for n in to_secret + add if value[n] and not
           re.fullmatch(r'arn:aws[a-z-]*:secretsmanager:[a-z0-9-]+:\d{12}:secret:[A-Za-z0-9/_+=.@!-]+'
                        r'(:[^:\s]+::)?', value[n])]
if bad_arn:
    raise SystemExit(', '.join(bad_arn) + ' is not a Secrets Manager ARN, or ARN:json-key:: (the value is not printed)')
if to_secret:
    moved = [n for n in to_secret if n in names_in(main_c, 'environment')]
    main_c['secrets'] = [x for x in main_c.get('secrets', []) if x['name'] not in to_secret] + \
                        [{'name': n, 'valueFrom': value[n]} for n in to_secret]
    main_c['environment'] = [x for x in main_c.get('environment', []) if x['name'] not in to_secret]
    report = ['ddp-scrapers: secrets entries set for ' + ', '.join(to_secret) + '; plain entry removed for: ' +
              (', '.join(moved) or '(none were present)')]
for n in add:
    want, held = value[n], {x['name']: x['valueFrom'] for x in main_c.get('secrets', [])}
    if n not in held:
        main_c['secrets'] = main_c.get('secrets', []) + [{'name': n, 'valueFrom': want}]
        report.append('ddp-scrapers: secrets entry added: ' + n + ' (<arn>' + (', derived from ' + derived[n] if n in derived else '') + ')')
    elif held[n] == want:
        report.append('ddp-scrapers: secrets entry already present, nothing changed: ' + n + ' (<arn>' + (', derived from ' + derived[n] if n in derived else '') + ')')
    else:
        raise SystemExit('ddp-scrapers already has a secrets entry ' + n + ' with a different value; it is not replaced here (the value is not printed)')
both = sorted(names_in(main_c, 'environment') & names_in(main_c, 'secrets'))
if both:
    raise SystemExit('ddp-scrapers would end with a plain value and a secret for the same name (' + ', '.join(both) +
                     '); remove the plain entry (OPEN-880)')

# OPEN-880: the load and archive tasks never read the scraper API keys, so named plain entries are removed from the DB
# family only (default none). A name still on the DB family afterwards (a secrets entry cannot be removed here) refuses.
drop = name_list('DB_DROP_PLAIN_ENV')
if drop:
    gone = [n for n in drop if n in names_in(db_c, 'environment')]
    db_c['environment'] = [x for x in db_c.get('environment', []) if x['name'] not in drop]
    left = sorted(n for n in drop if n in names_in(db_c, 'environment') | names_in(db_c, 'secrets'))
    if left:
        raise SystemExit(DB_FAMILY + ' still has ' + ', '.join(left) + ' after the removal was requested (OPEN-880)')
    report.append(DB_FAMILY + ': plain entries removed: ' + (', '.join(gone) or '(none were present)'))
print(*report, sep='\n') if report else None
for td, c in ((main, main_c), (db, db_c)):
    have = {x['name'] for x in c.get('secrets', [])}
    print('RDS secret in ' + td['family'] + ':', 'yes' if SECRET_NAMES <= have else 'no')
json.dump(main, open(T + 'register.json', 'w'), indent=2)
json.dump(db, open(T + 'db-register.json', 'w'), indent=2)

# OPEN-1131: California's own family, copied from the NEW ddp-scrapers revision above (same roles, logs, environment and secrets)
# with the California image tag and size. It is a collection-type task: california_task_definition() refuses a definition that
# carries the database login (the guard above for ddp-scrapers, extended to this family), and the result is checked again here.
sys.path.insert(0, os.getcwd())
from california_trial_taskdef import RELEASE_FAMILY, california_task_definition
ca = california_task_definition(main, 'ca-' + os.environ['TAG'], RELEASE_FAMILY)
if any(carries_login(c) for c in ca['containerDefinitions']):
    raise SystemExit(RELEASE_FAMILY + ' would carry RDS_* or DATABASE_URL entries; it must never hold the database login (OPEN-1131)')
json.dump(ca, open(T + 'ca-register.json', 'w'), indent=2)
print(RELEASE_FAMILY + ': image', ca['containerDefinitions'][0]['image'] + ', cpu', ca['cpu'] + ', memory', ca['memory'], 'MiB, temporary disk',
      ca['ephemeralStorage']['sizeInGiB'], 'GiB; RDS login: no')
EOF
# California's family first (OPEN-1131): nothing launches it until ddp-sync is told to (SYNC-217), so a failure after this line
# changes nothing that runs. Then the DB family: ddp-sync uses it only for load and archive, so if the last registration fails the
# collection tasks are still on the previous image, and the printed rollback undoes the earlier ones.
CA_REV=$(aws ecs register-task-definition --region "$REGION" --cli-input-json "file://$TMPBASE/taskdef-ca-register.json" \
        --query 'taskDefinition.revision' --output text)
echo "registered ddp-scrapers-ca:$CA_REV (rollback: aws ecs deregister-task-definition --region $REGION --task-definition ddp-scrapers-ca:$CA_REV)"
DB_REV=$(aws ecs register-task-definition --region "$REGION" --cli-input-json "file://$TMPBASE/taskdef-db-register.json" \
        --query 'taskDefinition.revision' --output text)
echo "registered ddp-scrapers-db:$DB_REV (rollback: aws ecs deregister-task-definition --region $REGION --task-definition ddp-scrapers-db:$DB_REV)"
REV=$(aws ecs register-task-definition --region "$REGION" --cli-input-json "file://$TMPBASE/taskdef-register.json" \
        --query 'taskDefinition.revision' --output text)

say "DONE: $TAG and $CA_TAG pushed, task-definition revisions ddp-scrapers:$REV, ddp-scrapers-db:$DB_REV and ddp-scrapers-ca:$CA_REV registered"
echo "Tell Claude:   tag $TAG, revision $REV (db $DB_REV, ca $CA_REV), California image $CA_TAG, core $CORE"
echo "Core check:    cd ~/Developer/repos/ddp-open-states && DOCKER_HOST=$TEST_DOCKER_HOST python3 check-core-pin-drift.py --image $IMG"
echo "               (DOCKER_HOST: the image is on the test VM, not the main one; without it the check would pull it into the main VM)"
echo "               (fails until both api-v3 copies are rebuilt on core $CORE; RUNBOOK -> api-v3 release)"
echo "ddp-sync:      EC2's ddp-sync loads cloud scrapes with its own core: rebuild it with DDP_CORE_SHA=$CORE (SYNC-180)"
echo "               and DDP_SCRAPERS_SHA=<this image's scrapers commit> (SYNC-188; RUNBOOK -> Scrapers image release)"
echo "Rollback:      aws ecs deregister-task-definition --region $REGION --task-definition ddp-scrapers:$REV"
echo "               aws ecs deregister-task-definition --region $REGION --task-definition ddp-scrapers-db:$DB_REV"
echo "               aws ecs deregister-task-definition --region $REGION --task-definition ddp-scrapers-ca:$CA_REV"
