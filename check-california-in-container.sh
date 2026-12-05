# OPEN-1131: the in-image database check, run INSIDE the California image as the `scraper` user, with no network. It is a file of
# its own, and check-california-image.sh passes its text to `bash -c` as ONE argument: the SQL below therefore crosses no nested
# shell quoting (an earlier version carried it inside a single-quoted shell string, which lost the quotes around '%' and sent
# MariaDB `capublic@% IDENTIFIED BY capublic`: syntax error 1064). Change the SQL here, in plain quotes, and nowhere else.
set -e
test "$(id -un)" = scraper
D=/tmp/dbcheck
mkdir -p "$D"
mariadb-install-db --datadir="$D" --auth-root-authentication-method=normal --skip-test-db >/dev/null 2>&1
mariadbd --datadir="$D" --socket="$D/s.sock" --pid-file="$D/m.pid" --bind-address=127.0.0.1 --local-infile=1 >/tmp/dbcheck.log 2>&1 </dev/null &
for _ in $(seq 1 30); do
  mariadb-admin --host=127.0.0.1 --user=root ping --silent >/dev/null 2>&1 && break
  sleep 1
done
python3 - <<'PY'
import getpass

import MySQLdb

c = MySQLdb.connect(host="127.0.0.1", user="root", passwd="", local_infile=1)
c.cursor().execute("SELECT 1")
c.cursor().execute("GRANT ALL ON capublic.* TO capublic@'%' IDENTIFIED BY 'capublic'")
print("MariaDB as " + getpass.getuser() + " and MySQLdb over TCP: OK")
PY
