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
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INNER="$HERE/check-california-in-container.sh"
# a missing, unreadable or blank file would make the -c argument empty, which bash runs successfully: the database check would pass without
# running. So the text is read in a step whose failure stops the check, and must hold something other than whitespace.
CHECK_TEXT="$(cat "$INNER")" || { echo "STOP: $INNER could not be read, so the in-image database check cannot run (OPEN-1136)" >&2; exit 1; }
[ -n "${CHECK_TEXT//[[:space:]]/}" ] || { echo "STOP: $INNER is missing or blank, so the in-image database check cannot run (OPEN-1136)" >&2; exit 1; }
# the in-container script's text goes to `bash -c` as one argument (no shell string to nest quotes in)
docker run --rm --network none --entrypoint bash "$IMG" -c "$CHECK_TEXT"
echo "-- the base image's own entrypoint is still there for the scrape step"
docker run --rm --entrypoint bash "$IMG" -c "test -x /app/docker-entrypoint.sh && echo base entrypoint OK"
