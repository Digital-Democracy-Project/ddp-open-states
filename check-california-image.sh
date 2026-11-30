#!/usr/bin/env bash
# OPEN-1017 / OPEN-1131: the build-time checks of a California image, run inside it BEFORE it is pushed (no network, no download).
#
#   bash check-california-image.sh <image>      # the image is on the Docker the caller chose (DOCKER_HOST is inherited)
#
# One path for both builders: deploy-california-trial.sh (the throwaway trial image) and deploy-scrapers-image.sh (the California
# image built on every shared release). It checks that the MySQLdb/SQLAlchemy toolchain, the packaged MariaDB, wget and unzip are
# there; that the California loader and scraper import; and that the packaged MariaDB starts as the unprivileged `scraper` user with
# its grant tables ON and takes the GRANT the Legislature's loader runs. It stops at the first failed check.
set -euo pipefail
[ $# -eq 1 ] && [ -n "$1" ] || { echo "usage: check-california-image.sh <image>" >&2; exit 2; }
IMG="$1"
printf '\n==> Verify inside the image BEFORE pushing (no network, no download)\n'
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
