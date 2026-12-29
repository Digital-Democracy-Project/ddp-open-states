"""
OPEN-1834 (HOUSE-RULES rule 20): refresh-api-v3.sh builds the api image on the TEST Docker VM only, carries the same image to
the real VM (docker save | docker load, no second build) and recreates only `api` there.

Real bash against temp directories; `docker`, `docker-compose` and colima-test.sh are stubs on PATH / in the environment, so
nothing real runs. Every docker call is logged with the DOCKER_CONTEXT and DOCKER_HOST in force when it was made.
"""
import os
import shutil
import stat
import subprocess

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
CORE = "6a5e471ee17c78c5eebb16ca98f9dfb099d73563"

STUB_DOCKER = """#!/usr/bin/env bash
echo "docker ctx=${DOCKER_CONTEXT:-} host=${DOCKER_HOST:-} $*" >> "$STUB_LOG"
case "$*" in
  "context show") echo "${STUB_CTX_SHOW:-${DOCKER_CONTEXT:-default}}"; exit 0;;
  "context inspect "*) c="$3"; echo "unix:///stub/${c}.sock"; exit 0;;
  "info --format {{.Name}}") echo "${DOCKER_CONTEXT:-default}"; exit 0;;
  save*) echo image-bytes; [ "${STUB_SAVE_FAILS:-}" = 1 ] && exit 1; exit 0;;
  *" load") cat >/dev/null; exit 0;;
  *"image inspect"*) if [ "${DOCKER_CONTEXT:-}" = colima-test ]; then echo sha256:built; else echo "${STUB_REAL_ID:-sha256:built}"; fi; exit 0;;
  exec*) echo "{\\"url\\": \\"https://github.com/Digital-Democracy-Project/openstates-core/archive/$STUB_CORE.tar.gz\\"}"; exit 0;;
  *StartedAt*) if [ -e "$STUB_DIR/recreated" ] && [ "${STUB_PG_MOVES:-}" = 1 ]; then echo "2026-12-29T00:00:00Z"; else echo "2026-11-03T00:00:00Z"; fi; exit 0;;
  *Health.Status*) echo healthy; exit 0;;
esac
exit 0
"""
STUB_COMPOSE = """#!/usr/bin/env bash
echo "docker-compose ctx=${DOCKER_CONTEXT:-} host=${DOCKER_HOST:-} core=${DDP_CORE_SHA:-unset} $*" >> "$STUB_LOG"
case "$*" in *" up "*) touch "$STUB_DIR/recreated";; esac
exit 0
"""
HELPER_OK = '#!/usr/bin/env bash\necho "unset DOCKER_HOST"\necho "export DOCKER_CONTEXT=colima-test"\n'


@pytest.fixture
def host(tmp_path):
    deploy = tmp_path / "deploy"
    deploy.mkdir()
    (deploy / "sync-manifest.sh").write_text('echo "SYNC-MANIFEST" >> "$STUB_LOG"\n')
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name, body in (("docker", STUB_DOCKER), ("docker-compose", STUB_COMPOSE)):
        p = bin_dir / name
        p.write_text(body)
        p.chmod(p.stat().st_mode | stat.S_IEXEC)
    (tmp_path / "colima-test.sh").write_text(HELPER_OK)
    origin, api_v3 = tmp_path / "origin.git", tmp_path / "api-v3"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    subprocess.run(["git", "clone", "-q", str(origin), str(api_v3)], check=True, capture_output=True)
    for cmd in (["git", "config", "user.email", "t@t"], ["git", "config", "user.name", "t"]):
        subprocess.run(cmd, cwd=api_v3, check=True)
    (api_v3 / "x").write_text("x")
    subprocess.run(["git", "add", "."], cwd=api_v3, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "x"], cwd=api_v3, check=True)
    subprocess.run(["git", "push", "-q", "origin", "main"], cwd=api_v3, check=True, capture_output=True)
    script = tmp_path / "refresh-api-v3.sh"
    shutil.copy(os.path.join(HERE, "refresh-api-v3.sh"), script)
    (tmp_path / "stub.log").write_text("")
    return dict(tmp=tmp_path, deploy=deploy, bin=bin_dir, api_v3=api_v3, script=script)


def _run(h, *args, **env):
    e = dict(os.environ, PATH=f"{h['bin']}:{os.environ['PATH']}", COMPOSE_DIR=str(h["deploy"]),
             LOG=str(h["tmp"] / "os-api.log"), API_V3_DIR=str(h["api_v3"]), REPO_DIR=HERE,
             STUB_LOG=str(h["tmp"] / "stub.log"), STUB_DIR=str(h["tmp"]), STUB_CORE=CORE,
             DDP_COLIMA_TEST_SH=str(h["tmp"] / "colima-test.sh"), SCRAPERS_IMAGE_CORE=CORE)
    e.pop("SCRAPERS_IMAGE", None)
    e.pop("DOCKER_CONTEXT", None)
    e.pop("REAL_DOCKER_CONTEXT", None)
    e.update(env)
    return subprocess.run(["bash", str(h["script"]), *args], env=e, capture_output=True, text=True, timeout=60)


def _calls(h):
    return (h["tmp"] / "stub.log").read_text().splitlines()


def _index(calls, needle):
    hits = [i for i, c in enumerate(calls) if needle in c]
    assert hits, f"{needle!r} not in {calls}"
    return hits[0]


def _nothing_built_or_changed(calls):
    bad = [c for c in calls if c.startswith("docker-compose") or " save " in c or c.endswith(" load") or "SYNC" in c]
    assert bad == [], bad


# --- the sequence ---------------------------------------------------------------------------------------

def test_the_full_sequence_in_order_on_the_right_vms(host):
    r = _run(host)
    assert r.returncode == 0, r.stdout + r.stderr
    c = _calls(host)
    order = [_index(c, "SYNC-MANIFEST"),
             _index(c, "docker-compose ctx=colima-test"),            # the build, on the test VM
             max(_index(c, "ctx=colima-test host=unix:///stub/colima-test.sock save"), _index(c, "--context colima load")),  # one pipe: either logs first
             _index(c, "docker-compose ctx=colima "),                # the recreate, on the real VM
             _index(c, "Health.Status"),
             _index(c, " exec ")]                                    # the drift check reads the container last
    assert order == sorted(order), c
    assert _index(c, "docker-compose ctx=colima-test") < min(_index(c, "ctx=colima-test host=unix:///stub/colima-test.sock save"), _index(c, "--context colima load"))
    builds = [x for x in c if x.startswith("docker-compose") and " build api" in x]
    assert len(builds) == 1 and "ctx=colima-test host=unix:///stub/colima-test.sock core=" + CORE in builds[0], builds
    ups = [x for x in c if x.startswith("docker-compose") and " up " in x]
    assert len(ups) == 1 and ups[0].endswith("up -d --no-build --no-deps --force-recreate api"), ups
    assert "ctx=colima host=unix:///stub/colima.sock" in ups[0], ups
    # the postgres start time is read before and after the recreate, on the real VM
    pg = [i for i, x in enumerate(c) if "StartedAt" in x]
    assert len(pg) == 2 and pg[0] < _index(c, " up -d") < pg[1] and all("ctx=colima " in c[i] for i in pg), c
    assert "all run core " + CORE in r.stdout


def test_every_compose_and_docker_call_is_pinned_to_the_checked_daemons_socket(host):
    """docker-compose may read DOCKER_CONTEXT differently from docker: each state-changing call carries the socket address of
    its context (DOCKER_HOST), and a DOCKER_HOST/DOCKER_CONTEXT exported by the caller never reaches either VM."""
    r = _run(host, DOCKER_HOST="unix:///somewhere", DOCKER_CONTEXT="whatever")
    assert r.returncode == 0, r.stdout + r.stderr
    c = _calls(host)
    build = next(x for x in c if x.startswith("docker-compose") and " build api" in x)
    up = next(x for x in c if x.startswith("docker-compose") and " up " in x)
    assert "ctx=colima-test host=unix:///stub/colima-test.sock" in build, build
    assert "ctx=colima host=unix:///stub/colima.sock" in up, up
    assert not any("somewhere" in x for x in c), c
    for x in c:
        if x.startswith("docker-compose") and " build " in x:
            assert "colima-test" in x, x
    assert any("ctx=colima-test host=unix:///stub/colima-test.sock save" in x for x in c), c
    assert any("--context colima load" in x and "host= " in x for x in c), c


def test_refuses_when_a_contexts_socket_address_cannot_be_read(host):
    p = host["bin"] / "docker"
    p.write_text(p.read_text().replace('echo "unix:///stub/${c}.sock"; exit 0', 'exit 1'))
    r = _run(host)
    assert r.returncode != 0 and "socket" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_the_script_leaves_the_callers_docker_settings_alone():
    """It runs as a child, and the only `export DOCKER_*` / DOCKER_HOST assignments are inside the two subshell functions."""
    src = open(os.path.join(HERE, "refresh-api-v3.sh")).read()
    code = [l.strip() for l in src.splitlines() if not l.strip().startswith("#")]
    assert not any("context use" in l for l in code)
    body = "\n".join(code)
    outside = body.replace(body[body.index("test_vm() ("):body.index("case \"$REAL_DOCKER_CONTEXT\"")], "")
    assert "export DOCKER_" not in outside and "DOCKER_HOST=" not in outside.replace("env -u DOCKER_HOST", ""), outside


# --- the refusal ----------------------------------------------------------------------------------------

def test_refuses_when_the_context_is_not_colima_test(host):
    (host["tmp"] / "colima-test.sh").write_text('#!/usr/bin/env bash\necho "unset DOCKER_HOST"\necho "export DOCKER_CONTEXT=colima"\n')
    r = _run(host)
    assert r.returncode != 0
    assert "not colima-test" in r.stdout and "Nothing was built" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_refuses_when_docker_context_show_says_anything_else(host):
    """`docker context show` alone refuses, even when the helper and the daemon's name look right."""
    r = _run(host, STUB_CTX_SHOW="default")
    assert r.returncode != 0 and "'default', not colima-test" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_refuses_when_the_helper_is_missing(host):
    (host["tmp"] / "colima-test.sh").unlink()
    r = _run(host)
    assert r.returncode != 0 and "not found" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_refuses_when_the_helper_fails_even_though_it_printed_env_lines(host):
    (host["tmp"] / "colima-test.sh").write_text(HELPER_OK + "exit 3\n")
    r = _run(host)
    assert r.returncode != 0 and "colima-test.sh env failed" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_refuses_when_the_daemon_is_not_the_test_vm(host):
    """The context says colima-test but the daemon answers as something else (or not at all)."""
    p = host["bin"] / "docker"
    p.write_text(p.read_text().replace('"info --format {{.Name}}") echo "${DOCKER_CONTEXT:-default}"', '"info --format {{.Name}}") echo colima'))
    r = _run(host)
    assert r.returncode != 0 and "not colima-test" in r.stdout
    _nothing_built_or_changed(_calls(host))


def test_refuses_a_real_context_that_is_the_test_vm(host):
    r = _run(host, REAL_DOCKER_CONTEXT="colima-test")
    assert r.returncode != 0
    _nothing_built_or_changed(_calls(host))


# --- the image must be the same on both VMs -------------------------------------------------------------

def test_a_different_image_id_on_the_real_vm_stops_before_the_recreate(host):
    r = _run(host, STUB_REAL_ID="sha256:other")
    assert r.returncode == 1 and "image id differs" in r.stdout
    c = _calls(host)
    assert not any(x.startswith("docker-compose") and " up " in x for x in c), c


def test_a_failed_save_stops_the_pipe_before_the_recreate(host):
    r = _run(host, STUB_SAVE_FAILS="1")
    assert r.returncode != 0
    assert not any(x.startswith("docker-compose") and " up " in x for x in _calls(host))


# --- the old checks stay --------------------------------------------------------------------------------

def test_a_postgres_restart_still_aborts(host):
    r = _run(host, STUB_PG_MOVES="1")
    assert r.returncode == 1 and "start time changed" in r.stdout
    assert not any("Health.Status" in x for x in _calls(host))


def test_a_core_drift_still_fails_the_run(host):
    r = _run(host, STUB_CORE="b" * 40)
    assert r.returncode == 1 and "core pin drift check exited 1" in r.stdout


def test_a_missing_image_core_stops_before_any_build(host):
    r = _run(host, SCRAPERS_IMAGE_CORE="")
    assert r.returncode == 2 and "nothing was built" in r.stdout
    assert not any(x.startswith("docker-compose") for x in _calls(host))


# --- --dry-run ------------------------------------------------------------------------------------------

def test_dry_run_prints_the_plan_and_runs_nothing(host):
    head_before = subprocess.run(["git", "rev-parse", "HEAD"], cwd=host["api_v3"], capture_output=True, text=True).stdout
    r = _run(host, "--dry-run")
    assert r.returncode == 0, r.stdout + r.stderr
    for needle in ("DRY RUN", "colima-test", "ddp-openstates-api:local", CORE, "--no-build --no-deps --force-recreate api",
                   "docker save", "docker --context colima load"):
        assert needle in r.stdout, (needle, r.stdout)
    _nothing_built_or_changed(_calls(host))                       # no compose, save, load or sync
    assert not (host["tmp"] / "recreated").exists()
    assert not any("StartedAt" in x or " image inspect" in x or "Health" in x for x in _calls(host))
    assert subprocess.run(["git", "rev-parse", "HEAD"], cwd=host["api_v3"], capture_output=True, text=True).stdout == head_before


def test_dry_run_still_refuses_on_the_wrong_context(host):
    (host["tmp"] / "colima-test.sh").write_text('#!/usr/bin/env bash\necho "export DOCKER_CONTEXT=colima"\n')
    r = _run(host, "--dry-run")
    assert r.returncode != 0 and "Nothing was built" in r.stdout


def test_an_unknown_argument_is_refused(host):
    r = _run(host, "--build-here")
    assert r.returncode == 2
    assert _calls(host) == []
