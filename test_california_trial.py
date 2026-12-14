"""OPEN-1017: the California trial image's files (Dockerfile.california, docker-entrypoint-california.sh,
california_trial_taskdef.py, deploy-california-trial.sh).

Nothing here builds an image, calls AWS or downloads the Legislature's data: the entrypoint runs with stand-in commands that
only record what they are asked, the task-definition step runs on stand-in definitions, and the Dockerfiles are read as text.
The real MariaDB start and load is checked on the test Docker VM by hand (see the PR), because it needs a database server."""

import json
import os
import stat
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import california_trial_taskdef as td  # noqa: E402


def _text(name):
    with open(os.path.join(HERE, name)) as f:
        return f.read()


# ---- the shared image is untouched; the trial image is a separate file --------------------------------------------------

def test_shared_dockerfile_has_no_mariadb():
    """No other state gets a database server: the California variant is its own file."""
    shared = _text("Dockerfile").lower()
    assert "mariadb" not in shared and "mysqlclient" not in shared


def test_california_dockerfile_builds_on_the_live_image_and_adds_the_database():
    df = _text("Dockerfile.california")
    code = "\n".join(l for l in df.splitlines() if not l.lstrip().startswith("#"))
    assert "ARG BASE_IMAGE" in code and "FROM ${BASE_IMAGE}" in code
    assert "mariadb-server" in code and "mysqlclient==" in code        # the server, and MySQLdb the scraper imports
    assert "wget" in code and "unzip" in code                           # what download.py shells out to
    assert code.rstrip().splitlines()[-1].startswith("ENTRYPOINT") and "docker-entrypoint-california.sh" in code
    assert "USER scraper" in code                                       # the database runs unprivileged


# ---- the task definition ---------------------------------------------------------------------------------------------

def _current(**container):
    c = {"name": "scraper", "image": "350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:v107",
         "environment": [{"name": "MEMORY_BUCKET", "value": "b"}], "secrets": [{"name": "VA_API_KEY", "valueFrom": "arn:x"}]}
    c.update(container)
    return {"family": "ddp-scrapers", "revision": 9, "status": "ACTIVE", "taskDefinitionArn": "arn:x", "cpu": "1024",
            "memory": "4096", "networkMode": "awsvpc", "executionRoleArn": "arn:role", "taskRoleArn": "arn:role2",
            "requiresCompatibilities": ["FARGATE"], "containerDefinitions": [c]}


def test_trial_definition_is_a_new_family_with_the_new_image_and_a_bigger_size():
    new = td.trial_task_definition(_current(), "ca-trial-3", env={})
    c = new["containerDefinitions"][0]
    assert new["family"] == "ddp-scrapers-ca-trial"
    assert c["image"].endswith("/ddp-scrapers:ca-trial-3")
    assert (new["cpu"], new["memory"], new["ephemeralStorage"]) == ("2048", "8192", {"sizeInGiB": 50})
    for key in ("revision", "status", "taskDefinitionArn"):
        assert key not in new                                           # ECS's read-only fields are dropped


def test_trial_definition_keeps_roles_logs_environment_and_secrets_of_the_live_one():
    new = td.trial_task_definition(_current(), "ca-trial-3", env={})
    c = new["containerDefinitions"][0]
    assert (new["executionRoleArn"], new["taskRoleArn"], new["networkMode"]) == ("arn:role", "arn:role2", "awsvpc")
    assert c["environment"] == [{"name": "MEMORY_BUCKET", "value": "b"}] and c["secrets"][0]["name"] == "VA_API_KEY"


@pytest.mark.parametrize("where, entry", [("secrets", {"name": "RDS_PASSWORD", "valueFrom": "arn"}),
                                           ("environment", {"name": "DATABASE_URL", "value": "x"}),
                                           ("environment", {"name": "RDS_HOST", "value": "h"})])
def test_trial_definition_refuses_to_carry_the_database_login(where, entry):
    with pytest.raises(SystemExit):
        td.trial_task_definition(_current(**{where: [entry]}), "ca-trial-3", env={})


def _with_sidecar(first_sidecar=False, sidecar_env=None):
    cur = _current()
    side = {"name": "log-router", "image": "x/log:1", "environment": sidecar_env or []}
    cur["containerDefinitions"] = [side, cur["containerDefinitions"][0]] if first_sidecar else cur["containerDefinitions"] + [side]
    return cur


def test_the_database_login_is_refused_on_any_container_not_only_the_first():
    with pytest.raises(SystemExit):
        td.trial_task_definition(_with_sidecar(sidecar_env=[{"name": "DATABASE_URL", "value": "x"}]), "t", env={})


def test_the_image_is_replaced_on_the_container_named_scraper_even_when_a_sidecar_comes_first():
    new = td.trial_task_definition(_with_sidecar(first_sidecar=True), "ca-trial-9", env={})
    by_name = {c["name"]: c for c in new["containerDefinitions"]}
    assert by_name["scraper"]["image"].endswith(":ca-trial-9") and by_name["log-router"]["image"] == "x/log:1"


@pytest.mark.parametrize("names", [["worker"], ["scraper", "scraper"]])
def test_a_definition_without_exactly_one_scraper_container_is_refused(names):
    cur = _current()
    cur["containerDefinitions"] = [dict(cur["containerDefinitions"][0], name=n) for n in names]
    with pytest.raises(SystemExit):
        td.trial_task_definition(cur, "t", env={})


def test_the_default_environment_is_the_process_environment(monkeypatch):
    monkeypatch.setenv("CA_TRIAL_MEMORY", "12288")
    assert td.trial_task_definition(_current(), "t")["memory"] == "12288"


def test_trial_definition_sizes_can_be_set_and_storage_is_bounded():
    new = td.trial_task_definition(_current(), "t", env={"CA_TRIAL_CPU": "4096", "CA_TRIAL_MEMORY": "16384", "CA_TRIAL_STORAGE_GIB": "100"})
    assert (new["cpu"], new["memory"], new["ephemeralStorage"]["sizeInGiB"]) == ("4096", "16384", 100)
    for bad in ("20", "201"):
        with pytest.raises(SystemExit):
            td.trial_task_definition(_current(), "t", env={"CA_TRIAL_STORAGE_GIB": bad})


def test_trial_definition_leaves_the_input_alone():
    cur = _current()
    before = json.dumps(cur, sort_keys=True)
    td.trial_task_definition(cur, "t", env={})
    assert json.dumps(cur, sort_keys=True) == before


# ---- the entrypoint, with stand-in commands -------------------------------------------------------------------------------

STUBS = {
    # every stand-in appends its name and arguments to $LOG, then behaves as the test needs
    "mariadb-install-db": "exit 0",
    "mariadbd": "exit 0",
    "mariadb-admin": "exit 0",
    "sleep": "exit 0",
    "python3": 'if [ "${1:-}" = "-m" ]; then exit "${STUB_DOWNLOAD_RC:-0}"; fi; echo 200',   # the loader
    # prints only when called with -S, as real wget does (without -S no response headers appear)
    "wget": 'case " $* " in *" -S "*) printf "%b" "${STUB_WGET_OUT:-  HTTP/1.1 200 OK\\n}" >&2;; esac',                                 # the HEAD check (wget --spider -S)
    "du": 'echo "5\t$3"',
    "df": 'printf "Filesystem 1M-blocks Used Available\\nx 1 1 99\\n"',
}


@pytest.fixture()
def sandbox(tmp_path):
    """A directory of stand-in commands, an /app with a stand-in docker-entrypoint.sh, and a log of every call."""
    bindir = tmp_path / "bin"
    bindir.mkdir()
    log = tmp_path / "calls.log"
    for name, body in STUBS.items():
        path = bindir / name
        path.write_text(f'#!/usr/bin/env bash\necho "{name} $*" >> "$LOG"\n{body}\n')
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
    app = tmp_path / "app"
    app.mkdir()
    (app / "docker-entrypoint.sh").write_text('#!/usr/bin/env bash\necho "base-entrypoint $*" >> "$LOG"\nexit "${STUB_SCRAPE_RC:-0}"\n')
    (app / "docker-entrypoint.sh").chmod(0o755)
    script = tmp_path / "entry.sh"
    # the real script, with its one hard-coded directory (/app) pointed at the stand-in
    script.write_text(_text("docker-entrypoint-california.sh").replace("cd /app", f"cd {app}"))
    script.chmod(0o755)
    return tmp_path, bindir, log, script


def _run(sandbox, *args, **env):
    tmp, bindir, log, script = sandbox
    e = dict(os.environ, PATH=f"{bindir}:{os.environ['PATH']}", LOG=str(log), CA_WORKDIR=str(tmp / "work"), **env)
    p = subprocess.run(["bash", str(script), *args], env=e, capture_output=True, text=True, timeout=60)
    return p, (log.read_text().splitlines() if log.exists() else [])


def _first(calls, prefix):
    return next(i for i, c in enumerate(calls) if c.startswith(prefix))


def test_entrypoint_starts_the_database_then_loads_then_runs_the_normal_entrypoint_with_its_arguments(sandbox):
    p, calls = _run(sandbox, "ca", "session=20252026")
    assert p.returncode == 0, p.stderr
    assert _first(calls, "mariadb-install-db") < _first(calls, "mariadbd") < _first(calls, "mariadb-admin")
    assert _first(calls, "mariadb-admin") < _first(calls, "python3 -m scrapers.ca.download") < _first(calls, "base-entrypoint")
    assert "base-entrypoint ca session=20252026" in calls                # RUNNER_SCRIPT and its arguments work as before


# OPEN-1689: the year the downloader is asked for comes from the session argument
def _download_calls(calls):
    return [c for c in calls if c.startswith("python3 -m scrapers.ca.download")]


def test_session_20252026_loads_the_2025_file(sandbox):
    p, calls = _run(sandbox, "ca", "session=20252026", "full=true")
    assert p.returncode == 0, p.stderr
    assert _download_calls(calls) == ["python3 -m scrapers.ca.download --year 2025"]
    assert "base-entrypoint ca session=20252026 full=true" in calls


@pytest.mark.parametrize("args", [("ca",), ("ca", "session="), ("ca", "session=2025S2"), ("ca", "session=2025-2026"), ("ca", "session=202520261"), ("ca", "full=true")])
def test_no_or_unrecognised_session_keeps_the_no_year_command(sandbox, args):
    p, calls = _run(sandbox, *args)
    assert p.returncode == 0, p.stderr
    assert _download_calls(calls) == ["python3 -m scrapers.ca.download"]


def test_entrypoint_prints_one_trial_line_per_measurement(sandbox):
    p, _ = _run(sandbox, "ca")
    lines = [l for l in p.stdout.splitlines() if l.startswith("TRIAL ")]
    keys = " ".join(lines)
    for expected in ("step=db_start", "downloads_status=200", "step=download_load", "disk download=", "memory_peak_bytes=",
                     "step=scrape", "exit=0", "total_seconds="):
        assert expected in keys, expected


def test_the_database_listens_on_localhost_only_and_nothing_is_exposed(sandbox):
    _, calls = _run(sandbox, "ca")
    start = next(c for c in calls if c.startswith("mariadbd"))
    assert "--bind-address=127.0.0.1" in start and "--local-infile=1" in start and "--max_allowed_packet=512M" in start


def test_the_database_keeps_its_grant_tables_because_the_loaders_sql_runs_a_grant(sandbox):
    # the first trial died with MariaDB error 1290: capublic.sql's GRANT is refused under --skip-grant-tables
    _, calls = _run(sandbox, "ca")
    assert "--skip-grant-tables" not in next(c for c in calls if c.startswith("mariadbd"))
    assert "--skip-grant-tables" not in _text("docker-entrypoint-california.sh").split("set -euo pipefail", 1)[1]
    assert "GRANT ALL ON capublic" in _text("check-california-in-container.sh")   # the build-time check (shared, OPEN-1131) runs that statement


def test_the_downloads_check_uses_wget_and_reports_its_status(sandbox):
    # Python's default client name is refused by the site's Cloudflare rule (403, error 1010): a urllib probe gave a false 403
    p, calls = _run(sandbox, "ca", STUB_WGET_OUT="  HTTP/1.1 403 Forbidden\\n")
    assert any(c.startswith("wget --spider") for c in calls)
    assert "TRIAL downloads_status=403" in p.stdout
    # a redirect chain reports the final answer, not the first (wget follows redirects)
    p, _ = _run(sandbox, "ca", STUB_WGET_OUT="  HTTP/1.1 302 Found\\n  HTTP/1.1 403 Forbidden\\n")
    assert "TRIAL downloads_status=403" in p.stdout and "downloads_status=302" not in p.stdout
    # a response HEADER that merely contains "HTTP/" (real wget -S prints headers) must not replace the status (review finding)
    p, _ = _run(sandbox, "ca", STUB_WGET_OUT="  HTTP/1.1 200 OK\\n  Server: BaseHTTP/0.6\\n")
    assert "TRIAL downloads_status=200" in p.stdout
    assert "import urllib" not in _text("docker-entrypoint-california.sh")


def test_a_failed_download_stops_before_the_scrape_and_reports_the_step(sandbox):
    p, calls = _run(sandbox, "ca", STUB_DOWNLOAD_RC="3")
    assert p.returncode != 0
    assert not any(c.startswith("base-entrypoint") for c in calls)      # no scrape against an empty database
    assert "TRIAL failed step=download_load" in p.stdout


def test_the_scrapers_exit_code_is_passed_through_and_timed(sandbox):
    p, _ = _run(sandbox, "ca", STUB_SCRAPE_RC="7")
    assert p.returncode == 7 and "step=scrape" in p.stdout and "exit=7" in p.stdout


def test_a_database_that_never_answers_fails_at_db_start(sandbox):
    tmp, bindir, _, _ = sandbox
    (bindir / "mariadb-admin").write_text('#!/usr/bin/env bash\necho "mariadb-admin $*" >> "$LOG"\nexit 1\n')
    p, calls = _run(sandbox, "ca")
    assert p.returncode != 0 and "TRIAL failed step=db_start" in p.stdout
    assert not any(c.startswith("python3 -m") for c in calls)


# ---- the human-run script ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("name", ["deploy-california-trial.sh", "docker-entrypoint-california.sh", "check-california-image.sh", "check-california-in-container.sh"])
def test_shell_files_parse(name):
    assert subprocess.run(["bash", "-n", os.path.join(HERE, name)]).returncode == 0


def test_deploy_script_uses_only_the_test_vm_and_never_touches_the_shared_families():
    s = _text("deploy-california-trial.sh")
    assert "colima-test.sh" in s and "never the main VM" in s
    code = "\n".join(l for l in s.splitlines() if not l.lstrip().startswith("#"))
    assert "register-task-definition" in code and "ddp-scrapers-ca-trial" in _text("california_trial_taskdef.py")
    assert "ddp-scrapers-db" not in code                                # the load and archive family is never read or changed
    assert "ca-trial-" in code and "v(\\d+)" not in code                # its own tag series, never the shared image's vN tags
    assert "run-task" not in code                                       # nothing is launched


def test_deploy_script_checks_the_task_definition_and_the_database_before_anything_is_pushed():
    code = "\n".join(l for l in _text("deploy-california-trial.sh").splitlines() if not l.lstrip().startswith("#"))
    build, push, register = code.index("docker build --platform"), code.index("docker push"), code.index("register-task-definition")
    helper = code.index("california_trial_taskdef.py")
    smoke = code.index("check-california-image.sh")                     # OPEN-1131: the in-image checks are one script, shared with the release
    assert helper < build < smoke < push < register                    # refuse a bad definition and a broken database BEFORE the push


def test_the_shared_image_check_runs_the_database_as_the_scraper_user_with_no_network():
    outer = "\n".join(l for l in _text("check-california-image.sh").splitlines() if not l.lstrip().startswith("#"))
    inner = "\n".join(l for l in _text("check-california-in-container.sh").splitlines() if not l.lstrip().startswith("#"))
    assert 'test "$(id -un)" = scraper' in inner and "mariadb-install-db" in inner   # it fails unless the database really runs as the scraper user
    assert "--network none" in outer[outer.index("check-california-in-container.sh") - 200:]   # the check needs no network and downloads nothing
    assert "set -euo pipefail" in outer and 'IMG="$1"' in outer         # it stops at the first failed check, and names the image it is given
    assert "GRANT ALL" not in outer                                      # the SQL lives in the in-container file only: no nested shell quoting


# ---- OPEN-1131 (v109): the in-image GRANT check lost its quotes on the way, MariaDB answered 1064 ---------------------------
# The first version sent the SQL inside a single-quoted shell string, and the quotes around '%' ended that string. Stand-in
# docker commands cannot see that, so these tests run the REAL path: real bash, the real script text, a recording MySQLdb.

EXPECTED_SQL = ["SELECT 1", "GRANT ALL ON capublic.* TO capublic@'%' IDENTIFIED BY 'capublic'"]


def _fake_toolchain(tmp_path):
    """bin/ with do-nothing `id` (says scraper), mariadb-install-db, mariadbd, mariadb-admin, and a MySQLdb that records every
    statement it is asked to execute, exactly as received, into sql.log (one JSON string per line)."""
    bindir, pydir, log = tmp_path / "bin", tmp_path / "py", tmp_path / "sql.log"
    bindir.mkdir()
    pydir.mkdir()
    (bindir / "id").write_text("#!/bin/sh\necho scraper\n")
    for name in ("mariadb-install-db", "mariadbd", "mariadb-admin"):
        (bindir / name).write_text("#!/bin/sh\nexit 0\n")
    for f in bindir.iterdir():
        f.chmod(0o755)
    (pydir / "MySQLdb.py").write_text(
        "import json, os\n"
        "class _Cur:\n"
        "    def execute(self, sql):\n"
        "        open(os.environ['SQL_LOG'], 'a').write(json.dumps(sql) + '\\n')\n"
        "class _Conn:\n"
        "    def cursor(self):\n"
        "        return _Cur()\n"
        "def connect(**kw):\n"
        "    return _Conn()\n")
    env = {"PATH": f"{bindir}:{os.environ['PATH']}", "PYTHONPATH": str(pydir), "SQL_LOG": str(log), "HOME": str(tmp_path)}
    return env, log


def test_the_in_container_check_sends_the_grant_to_the_database_with_its_quotes_intact(tmp_path):
    env, log = _fake_toolchain(tmp_path)
    # exactly how docker hands it over: the file's text as the single argument after -c (no shell string around it)
    p = subprocess.run(["bash", "-c", _text("check-california-in-container.sh")], env=env, capture_output=True, text=True, timeout=60)

    assert p.returncode == 0, p.stderr
    assert [json.loads(l) for l in log.read_text().splitlines()] == EXPECTED_SQL     # the quotes around % and the password survive
    assert "MariaDB as" in p.stdout and "MySQLdb over TCP: OK" in p.stdout


def test_the_outer_script_hands_the_in_container_file_to_docker_as_one_unmodified_argument(tmp_path):
    bindir, log = tmp_path / "bin", tmp_path / "argv.log"
    bindir.mkdir()
    (bindir / "docker").write_text(f'#!/usr/bin/env python3\nimport json, sys\nopen({str(log)!r}, "a").write(json.dumps(sys.argv[1:]) + "\\n")\n')
    (bindir / "docker").chmod(0o755)
    env = {"PATH": f"{bindir}:{os.environ['PATH']}", "HOME": str(tmp_path)}
    p = subprocess.run(["bash", os.path.join(HERE, "check-california-image.sh"), "stub/image:1"], env=env, capture_output=True, text=True, timeout=60,
                       cwd=tmp_path)   # run from another folder: the in-container file is found next to the script, not in the cwd

    assert p.returncode == 0, p.stderr
    calls = [json.loads(l) for l in log.read_text().splitlines()]
    (db_call,) = [c for c in calls if "--network" in c]
    assert db_call[:7] == ["run", "--rm", "--network", "none", "--entrypoint", "bash", "stub/image:1"] and db_call[7] == "-c"
    assert db_call[8] == _text("check-california-in-container.sh").rstrip("\n") and len(db_call) == 9   # the file's text (command substitution drops the last newline) as ONE argument
    assert "GRANT ALL ON capublic.* TO capublic@'%' IDENTIFIED BY 'capublic'" in db_call[8]


def _build_only_guard():
    lines = [l for l in _text("deploy-california-trial.sh").splitlines() if "BUILD_ONLY" in l and not l.lstrip().startswith("#")]
    assert len(lines) == 1, lines
    return lines[0]


def test_build_only_stops_the_script_after_the_checks_and_before_the_push_and_the_register():
    code = "\n".join(l for l in _text("deploy-california-trial.sh").splitlines() if not l.lstrip().startswith("#"))
    guard, smoke = code.index(_build_only_guard()), code.index("check-california-image.sh")
    push, register = code.index("docker push"), code.index("register-task-definition")
    assert smoke < guard < push < register                              # after the in-image checks, before anything leaves the machine
    assert "exit 0" in _build_only_guard()                              # and it really leaves the script



def _run_deploy_script(tmp_path, **env):
    """Run the REAL deploy script end to end with stand-in docker, aws, git and colima commands that only log what they are asked."""
    bindir, home, log = tmp_path / "bin", tmp_path / "home", tmp_path / "calls.log"
    bindir.mkdir()
    (home / "Developer/repos/ddp-open-states-dev").mkdir(parents=True)
    (home / "Developer/repos/ddp-open-states-dev/.env").write_text("DUMMY=1\n")
    (tmp_path / "colima-test.sh").write_text('case "$1" in docker-host) echo unix:///stub.sock;; esac\n')
    taskdef = json.dumps({"family": "ddp-scrapers", "revision": 1, "containerDefinitions": [{"name": "scraper", "image": "stub/base:1", "environment": []}]})
    stubs = {
        "docker": "exit 0",
        "git": f'[ "$1" = clone ] || exit 0; for last; do :; done; mkdir -p "$last"; cp {HERE}/Dockerfile.california {HERE}/california_trial_taskdef.py {HERE}/check-california-image.sh {HERE}/check-california-in-container.sh "$last"/',
        "aws": f"case \"$*\" in *describe-task-definition*) echo '{taskdef}';; esac",
    }
    for name, body in stubs.items():
        f = bindir / name
        f.write_text(f'#!/usr/bin/env bash\necho "{name} $*" >> "{log}"\n{body}\n')
        f.chmod(0o755)
    e = {"PATH": f"{bindir}:{os.environ['PATH']}", "HOME": str(home), "DDP_COLIMA_TEST_SH": str(tmp_path / "colima-test.sh"), **env}
    p = subprocess.run(["bash", os.path.join(HERE, "deploy-california-trial.sh")], env=e, capture_output=True, text=True, timeout=60)
    return p, (log.read_text().splitlines() if log.exists() else [])


def test_build_only_runs_the_checks_but_never_pushes_or_registers(tmp_path):
    p, calls = _run_deploy_script(tmp_path, BUILD_ONLY="1")
    assert p.returncode == 0, p.stderr
    build = next(i for i, c in enumerate(calls) if c.startswith("docker build"))
    check = next(i for i, c in enumerate(calls) if c.startswith("docker run") and "--entrypoint mariadbd" in c)     # the in-image check
    assert build < check                                                                                           # built, then checked
    assert not any(c.startswith("docker push") for c in calls)
    assert not any("register-task-definition" in c for c in calls)
    assert "nothing pushed or registered" in p.stdout


@pytest.mark.parametrize("env", [{}, {"BUILD_ONLY": ""}, {"BUILD_ONLY": "0"}, {"BUILD_ONLY": "true"}])
def test_without_build_only_the_script_pushes_then_registers(tmp_path, env):
    p, calls = _run_deploy_script(tmp_path, **env)
    assert p.returncode == 0, p.stderr
    push = next(i for i, c in enumerate(calls) if c.startswith("docker push"))
    register = next(i for i, c in enumerate(calls) if "register-task-definition" in c)
    assert push < register


# ---- OPEN-1136: two hardening items on the shared image check (Review Tickets, #560/#561) --------------------------------

def _outer_in_a_folder_without_the_inner_file(tmp_path, content=None):
    import shutil

    folder = tmp_path / "copy"
    folder.mkdir()
    shutil.copy(os.path.join(HERE, "check-california-image.sh"), folder)
    if content is not None:
        (folder / "check-california-in-container.sh").write_text(content)
    bindir, log = tmp_path / "bin", tmp_path / "argv.log"
    bindir.mkdir()
    (bindir / "docker").write_text(f'#!/usr/bin/env python3\nimport json, sys\nopen({str(log)!r}, "a").write(json.dumps(sys.argv[1:]) + "\\n")\n')
    (bindir / "docker").chmod(0o755)
    env = {"PATH": f"{bindir}:{os.environ['PATH']}", "HOME": str(tmp_path)}
    p = subprocess.run(["bash", str(folder / "check-california-image.sh"), "stub/image:1"], env=env, capture_output=True, text=True, timeout=60)
    calls = [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    return p, calls


@pytest.mark.parametrize("content", [None, "", "   \n\t\n"])
def test_a_missing_empty_or_blank_in_container_file_stops_the_check_instead_of_passing_it(tmp_path, content):
    p, calls = _outer_in_a_folder_without_the_inner_file(tmp_path, content)

    assert p.returncode != 0 and "STOP" in p.stderr
    assert not any("--network" in c for c in calls)                      # the database check was never started, so it cannot "pass"


def test_the_in_container_check_stops_at_the_first_failing_step(tmp_path):
    # with set -e removed the script would carry on after a failed step and could still exit 0
    env, log = _fake_toolchain(tmp_path)
    (tmp_path / "bin" / "id").write_text("#!/bin/sh\necho root\n")      # not the unprivileged scraper user
    p = subprocess.run(["bash", "-c", _text("check-california-in-container.sh")], env=env, capture_output=True, text=True, timeout=60)

    assert p.returncode != 0
    assert not log.exists()                                              # nothing after the failed step ran (no SELECT, no GRANT)


def test_a_failing_database_start_also_stops_it(tmp_path):
    env, log = _fake_toolchain(tmp_path)
    (tmp_path / "bin" / "mariadb-install-db").write_text("#!/bin/sh\nexit 1\n")
    p = subprocess.run(["bash", "-c", _text("check-california-in-container.sh")], env=env, capture_output=True, text=True, timeout=60)

    assert p.returncode != 0 and not log.exists()


def test_a_read_failure_after_the_file_is_found_also_stops_the_check(tmp_path):
    import shutil

    folder = tmp_path / "copy"
    folder.mkdir()
    shutil.copy(os.path.join(HERE, "check-california-image.sh"), folder)
    shutil.copy(os.path.join(HERE, "check-california-in-container.sh"), folder)     # present and non-empty: only the read fails
    bindir, log = tmp_path / "bin", tmp_path / "argv.log"
    bindir.mkdir()
    (bindir / "docker").write_text(f'#!/usr/bin/env python3\nimport json, sys\nopen({str(log)!r}, "a").write(json.dumps(sys.argv[1:]) + "\\n")\n')
    (bindir / "docker").chmod(0o755)
    (bindir / "cat").write_text("#!/bin/sh\necho 'cat: read error' >&2\nexit 1\n")
    (bindir / "cat").chmod(0o755)
    env = {"PATH": f"{bindir}:{os.environ['PATH']}", "HOME": str(tmp_path)}
    p = subprocess.run(["bash", str(folder / "check-california-image.sh"), "stub/image:1"], env=env, capture_output=True, text=True, timeout=60)

    calls = [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    assert p.returncode != 0 and "could not be read" in p.stderr
    assert not any("--network" in c for c in calls)
