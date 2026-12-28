#!/usr/bin/env bash
# test-run-people-refresh.sh -- OPEN-1833: run-people-refresh.sh prints one machine-readable line,
#     PEOPLE_REFRESH_FAILED_STATES: <code>,<code>
# on stdout before exiting 1 for failed states (ddp-sync reads it, SYNC-302), and nothing new otherwise.
# Pins: all work -> exit 0, no line; one fails -> exit 1, line names only it; two fail -> both, in manifest
# order; manifest unreadable or an empty list -> exit 1, no line.
# The script runs unchanged in a scratch copy of the checkout layout: its own helper
# (jurisdiction-field.sh) is the real one, activate.sh is a stub that points OS_PEOPLE at a stub os-people
# (fails for the codes in FAIL_STATES), and people/ is a throwaway git clone so `git pull` works offline.
# No network, no database, no real os-people, no production paths. Needs python3 with PyYAML (as the real helper does).
#
#     bash test-run-people-refresh.sh

set -u

SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

check() {
    local desc="$1" expected="$2" actual="$3"
    if [ "$expected" = "$actual" ]; then
        PASS=$((PASS + 1)); echo "  ok   $desc"
    else
        FAIL=$((FAIL + 1)); echo "  FAIL $desc"
        echo "         expected: [$expected]"
        echo "         actual  : [$actual]"
    fi
}

WORK="$(mktemp -d "${TMPDIR:-/tmp}/people-refresh-test.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT

# scratch checkout layout
mkdir -p "$WORK/logs"
cp "$SRC_DIR/run-people-refresh.sh" "$SRC_DIR/jurisdiction-field.sh" "$WORK/"
git init -q --bare "$WORK/people-origin.git"
git clone -q "$WORK/people-origin.git" "$WORK/people" 2>/dev/null
(cd "$WORK/people" && git -c user.name=t -c user.email=t@example.com commit -q --allow-empty -m init && git push -q origin HEAD 2>/dev/null)

cat > "$WORK/stub-os-people" <<'STUB'
#!/usr/bin/env bash
# stub os-people: `to-database <code>` fails when <code> is in $FAIL_STATES (comma list)
case ",${FAIL_STATES:-}," in *,"$2",*) exit 1 ;; esac
exit 0
STUB
chmod +x "$WORK/stub-os-people"
printf 'OS_PEOPLE="%s/stub-os-people"\n' "$WORK" > "$WORK/activate.sh"

manifest() {  # one jurisdiction per arg: code:true|false
    : > "$WORK/manifest.yaml"
    local pair
    for pair in "$@"; do
        printf '%s:\n  enrollment: {people_refresh: %s}\n' "${pair%%:*}" "${pair##*:}" >> "$WORK/manifest.yaml"
    done
}

run() {  # <FAIL_STATES> ; sets OUT (stdout) and RC
    : > "$WORK/logs/scraper.log"
    OUT="$(cd "$WORK" && JURISDICTIONS_YAML="${MANIFEST:-$WORK/manifest.yaml}" FAIL_STATES="$1" bash ./run-people-refresh.sh 2>/dev/null)"
    RC=$?
}
line() { echo "$OUT" | grep '^PEOPLE_REFRESH_FAILED_STATES:' || true; }

manifest aa:true bb:false cc:true dd:true

run ""
check "all states work: exit 0" "0" "$RC"
check "all states work: no failed-states line" "" "$(line)"

run "cc"
check "one fails: exit 1" "1" "$RC"
check "one fails: line names only that state" "PEOPLE_REFRESH_FAILED_STATES: cc" "$(line)"
check "one fails: exactly one such line" "1" "$(echo "$OUT" | grep -c '^PEOPLE_REFRESH_FAILED_STATES:')"
check "one fails: the other states were still imported (log shows dd)" "1" "$(grep -c 'os-people to-database dd$' "$WORK/logs/scraper.log")"

run "dd,aa"
check "two fail: exit 1" "1" "$RC"
check "two fail: both named in manifest order" "PEOPLE_REFRESH_FAILED_STATES: aa,dd" "$(line)"

run "bb"
check "a state off the manifest list is never run, so never named" "0" "$RC"

MANIFEST="$WORK/nonexistent.yaml" run ""
check "manifest unreadable: exit 1" "1" "$RC"
check "manifest unreadable: no failed-states line" "" "$(line)"

manifest aa:false bb:false
run ""
check "empty list: exit 1" "1" "$RC"
check "empty list: no failed-states line" "" "$(line)"

echo
if [ "$FAIL" -eq 0 ]; then
    echo "ALL PASS ($PASS assertions)"
    exit 0
fi
echo "$FAIL FAILED, $PASS passed"
exit 1
