#!/usr/bin/env bash
# Pull latest people data and import all states into the database.
# Called by ddp-sync's weekly people_refresh job (Sundays after secondary scrapes).
# Can also be run manually.
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$SCRIPT_DIR/logs"

source "$SCRIPT_DIR/activate.sh"

log() { echo "[$(date '+%Y-%m-%d %H:%M:%S')] $*" | tee -a "$LOG_DIR/scraper.log"; }

log "--- people refresh ---"

cd "$SCRIPT_DIR/people"
git pull --ff-only >> "$LOG_DIR/scraper.log" 2>&1

source "$SCRIPT_DIR/activate.sh"

# OPEN-285: activate.sh's OS_PEOPLE always resolves to $SCRIPT_DIR/.venv, which is built
# directly on the bare EC2 host for host-level execution -- its own python is a symlink to the
# host's interpreter (python3.9 when written), present on the host but not inside ddp-sync's own
# container. That venv is
# still visible in the container (this whole directory is bind-mounted), just not executable
# there. ddp-sync's container already bundles a separate, working copy of the same toolchain at
# /opt/venv-openstates (OPEN-248, built for os-update inside this exact container) -- os-people
# lives in that same venv. Prefer it when present, without touching activate.sh's own
# resolution (still correct for every other caller running directly on the bare host, where
# /opt/venv-openstates doesn't exist and shouldn't be preferred).
if [ -x /opt/venv-openstates/bin/os-people ]; then
    OS_PEOPLE=/opt/venv-openstates/bin/os-people
fi

# OPEN-285: a per-state failure used to be logged and swallowed (`|| log ... continuing`) with
# no effect on this script's own exit code, so the overall job always reported "completed" in
# Redis flow-status even when every single state failed -- confirmed live, this masked a real
# venv/interpreter mismatch that produced zero actual imports for a full run. Still continuing
# through every state on a per-state failure (one bad state's data shouldn't block the rest),
# but now tracking whether any state failed and reflecting that in the script's own exit code,
# so a real failure actually surfaces as "failed" in flow-status and reaches OPEN-286's alerting
# instead of silently reporting success.
any_failed=0
failed_states=""
# OPEN-327: the states come from jurisdictions.yaml (enrollment.people_refresh), not a list typed here.
# This is what NC was missing: it was never on the old hand-kept list, so its legislators never refreshed.
# No manifest, or an empty list, is an error (exit 1 reaches the scheduler's failure alert); it must not
# quietly refresh nobody.
. "$SCRIPT_DIR/jurisdiction-field.sh"
people_states="$(jurisdiction_codes enrollment.people_refresh)" \
    || { log "ERROR: cannot read enrollment.people_refresh from jurisdictions.yaml"; exit 1; }
[ -n "$people_states" ] || { log "ERROR: enrollment.people_refresh lists no jurisdiction in jurisdictions.yaml"; exit 1; }
for state in $(echo "$people_states" | tr ',' ' '); do
    log "  os-people to-database $state"
    "$OS_PEOPLE" to-database "$state" >> "$LOG_DIR/scraper.log" 2>&1 \
        || { log "ERROR: os-people to-database $state failed (continuing)"; any_failed=1; failed_states="${failed_states:+$failed_states,}$state"; }
done

if [ "$any_failed" -ne 0 ]; then
    log "People refresh finished with at least one state failure."
    # OPEN-1833: the one machine-readable line ddp-sync reads (SYNC-302) so it can send the scorecard
    # signals of the states that worked and skip only these. Manifest codes, in manifest order, comma
    # separated, no spaces. A plain echo on stdout, not log(): log() writes a timestamp prefix. Exit
    # paths that are not about one state (manifest unreadable, empty list) exit above and print no line.
    echo "PEOPLE_REFRESH_FAILED_STATES: $failed_states"
    exit 1
fi

log "People refresh done."
