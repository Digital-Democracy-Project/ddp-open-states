#!/usr/bin/env bash
# OPEN-1017: the entrypoint of Dockerfile.california (the California trial image). It does four things and times each:
#   1. starts a throwaway MariaDB inside this container (data in the task's temporary disk, localhost only);
#   2. checks the Legislature's downloads server answers from this network (one HEAD request);
#   3. downloads and loads the PUBINFO dump into the `capublic` database (scrapers.ca.download, upstream's own loader; --year from a session=NNNNNNNN argument, OPEN-1689);
#   4. runs the normal image entrypoint (docker-entrypoint.sh: RUNNER_SCRIPT and its arguments, as for every other state).
# Every measurement is one line starting `TRIAL ` in the task's log, so the prod agent can read them all with one grep.
#
# The database root has no password (mariadb-install-db's normal method) and the grant tables stay ON: the Legislature's own
# loader kit runs a GRANT, which MariaDB refuses under --skip-grant-tables (the first trial died on exactly that, error 1290).
# It listens on 127.0.0.1 only, inside a task that has no inbound
# network access, and disappears with the task. Nothing here touches the production database, S3 or any other state.
set -euo pipefail

WORK="${CA_WORKDIR:-/tmp/ca}"
DATADIR="$WORK/mysql"
export MYSQL_HOST=127.0.0.1 MYSQL_USER=root MYSQL_PASSWORD=""
START=$(date +%s)
mkdir -p "$DATADIR" "$WORK/download"

trial() { printf 'TRIAL %s\n' "$*"; }
since() { echo $(( $(date +%s) - $1 )); }
mem_peak() {   # bytes: cgroup v2, then v1; "unknown" if the container does not expose it
    for f in /sys/fs/cgroup/memory.peak /sys/fs/cgroup/memory/memory.max_usage_in_bytes; do
        [ -r "$f" ] && { cat "$f"; return; }
    done
    echo unknown
}
fail() { trial "failed step=$1"; [ -r "$WORK/mariadb.log" ] && tail -n 20 "$WORK/mariadb.log" >&2; exit "${2:-1}"; }

# 1. MariaDB
t=$(date +%s)
mariadb-install-db --datadir="$DATADIR" --auth-root-authentication-method=normal --skip-test-db >"$WORK/install.log" 2>&1 \
    || { cat "$WORK/install.log" >&2; fail db_init; }
mariadbd --datadir="$DATADIR" --socket="$WORK/mysql.sock" --pid-file="$WORK/mysql.pid" \
    --bind-address=127.0.0.1 --port=3306 --local-infile=1 \
    --max_allowed_packet=512M --innodb_file_per_table=1 >"$WORK/mariadb.log" 2>&1 &
ready=0
for _ in $(seq 1 60); do
    if mariadb-admin --host=127.0.0.1 --port=3306 --user=root ping --silent >/dev/null 2>&1; then ready=1; break; fi
    sleep 1
done
[ "$ready" = 1 ] || fail db_start
trial "step=db_start seconds=$(since "$t")"

# 2. Does the Legislature's downloads server accept requests from this network?
# wget, not Python's own client: the site's Cloudflare rule refuses Python's default client name with a 403 (error 1010), so a
# urllib probe reported a false 403 on the first trial. wget is what the loader itself uses to fetch the kit.
status=$(wget --spider -S -q -T 30 -t 1 https://downloads.leginfo.legislature.ca.gov/pubinfo_load.zip 2>&1 | awk '/^ *HTTP\//{s=$2} END{print s}' || true)   # the LAST status: wget follows redirects
trial "downloads_status=${status:-none}"

# 3. Download and load the dump (drops and recreates capublic, then loads the newest pubinfo_daily_<day>.zip)
t=$(date +%s)
cd "$WORK/download"
# OPEN-1689: with no year the loader takes only the newest daily file (the current session's); `--year Y` takes pubinfo_Y.zip, the
# whole session that started in Y. The session reaches this script as an argument (ddp-sync's command is `ca session=20252026`),
# so session=NNNNNNNN (start year, end year) loads that start year's file. No session, or any other spelling: no --year, as before.
year_arg=()
for a in "$@"; do
    case "$a" in
        session=[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]) y="${a#session=}"; year_arg=(--year "${y:0:4}"); break ;;
    esac
done
trial "download_args=${year_arg[*]:-none}"
PYTHONPATH="/opt/openstates-scrapers:${PYTHONPATH:-}" python3 -m scrapers.ca.download ${year_arg[@]+"${year_arg[@]}"} || fail download_load
trial "step=download_load seconds=$(since "$t")"
trial "disk download=$(du -sm "$WORK/download" | cut -f1)MB database=$(du -sm "$DATADIR" | cut -f1)MB free=$(df -m "$WORK" | awk 'NR==2 {print $4}')MB"
trial "memory_peak_bytes=$(mem_peak) after=download_load"

# 4. The normal entrypoint, as a child so the scrape can be timed; a stop signal is passed on to it
cd /app
t=$(date +%s)
./docker-entrypoint.sh "$@" &
child=$!
trap 'kill -TERM "$child" 2>/dev/null || true' TERM INT
rc=0
wait "$child" || rc=$?
if kill -0 "$child" 2>/dev/null; then wait "$child" || rc=$?; fi   # a signal ends the first wait early
trap - TERM INT
trial "step=scrape seconds=$(since "$t") exit=$rc"
trial "memory_peak_bytes=$(mem_peak) after=scrape"
trial "total_seconds=$(since "$START")"
exit "$rc"
