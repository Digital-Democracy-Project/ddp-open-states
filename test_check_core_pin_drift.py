"""
Tests for check-core-pin-drift.py (OPEN-579, OPEN-586): the scrapers image's openstates-core and the core installed in
each api-v3 container must be one commit. api-v3 is built at the image's core (DDP_CORE_SHA); there is no pin file.

Same discipline as test_check_jurisdiction_drift.py: a world in which everything agrees, then one planted
disagreement per source, each of which must fail and name both commits. Docker is replaced by a stub (no daemon, no
network); refresh-api-v3.sh is run for real against temp directories with stub docker / docker-compose on PATH.
"""

import importlib.util
import io
import json
import os
import re
import shutil
import stat
import subprocess

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("check_core_pin_drift", os.path.join(HERE, "check-core-pin-drift.py"))
drift = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(drift)

A = "96445eb26d7d4c59c592dadc0261c47d985e6d46"
B = "eec94082" + "0" * 32
S = "a121b5dd62ded5975ca16f4b588691327d0dc074"  # an openstates-scrapers commit (SYNC-188)
URL = "https://github.com/Digital-Democracy-Project/openstates-core/archive/{}.tar.gz"
def _direct_url(sha):
    return json.dumps({"archive_info": {}, "url": URL.format(sha)})


@pytest.fixture
def docker(monkeypatch):
    """Stub for drift._run: `docker run ... cat <record>` and `docker exec <container> python -c ...`."""
    state = {"image": {"img:v61": A}, "installed": {"ddp-openstates-api-1": _direct_url(A)},
             "loader": {"ddp-sync": A}, "loader_scrapers": {"ddp-sync": S}, "calls": []}

    def fake_run(cmd):
        state["calls"].append(cmd)
        assert cmd[0] == "docker"
        if cmd[1] == "run":
            image = cmd[5]
            if image not in state["image"]:
                raise drift.SourceError(f"`{' '.join(cmd)}` exited 1: cat: {drift.IMAGE_RECORD}: No such file")
            return state["image"][image] + "\n"
        if cmd[1] == "exec" and cmd[3] == "cat":
            container = cmd[2]
            assert cmd[4] in (drift.IMAGE_RECORD, drift.SCRAPERS_RECORD), cmd
            records = state["loader"] if cmd[4] == drift.IMAGE_RECORD else state["loader_scrapers"]
            if container not in records:
                raise drift.SourceError(f"`{' '.join(cmd)}` exited 1: cat: {cmd[4]}: No such file")
            return records[container] + "\n"
        if cmd[1] == "exec":
            container = cmd[2]
            if container not in state["installed"]:
                raise drift.SourceError(f"`{' '.join(cmd)}` exited 1: No such container: {container}")
            return state["installed"][container] + "\n"
        raise AssertionError(cmd)

    monkeypatch.setattr(drift, "_run", fake_run)
    return state


def _check(image="img:v61", image_core=None, containers=("ddp-openstates-api-1",), sync_containers=()):
    out = io.StringIO()
    rc = drift.run(image, image_core, list(containers), out, list(sync_containers))
    return rc, out.getvalue()


# --- all agree ---------------------------------------------------------------------------------

def test_passes_when_image_and_container_agree(docker):
    rc, out = _check()
    assert rc == 0, out
    assert f"OK: the scrapers image and 1 api-v3 container(s) all run core {A}" in out


def test_passes_with_image_core_given_and_two_containers(docker):
    docker["installed"]["api-ec2"] = _direct_url(A)
    rc, out = _check(image=None, image_core=A, containers=("ddp-openstates-api-1", "api-ec2"))
    assert rc == 0, out


# --- one planted mismatch per source: exit 1, both commits named -------------------------------------

def test_image_mismatch_fails_naming_both_commits(docker):
    docker["image"]["img:v61"] = B
    rc, out = _check()
    assert rc == 1, out
    drift_lines = [l for l in out.splitlines() if l.startswith("DRIFT")]
    assert len(drift_lines) == 1 and A in drift_lines[0] and B in drift_lines[0], out


def test_image_core_mismatch_fails_naming_both_commits(docker):
    rc, out = _check(image=None, image_core=B)
    assert rc == 1 and re.search(rf"DRIFT .*{A}.*{B}", out), out


def test_installed_mismatch_fails_naming_both_commits(docker):
    """api-v3 rebuilt after a core merge without a new scrapers image (OPEN-586's one real risk)."""
    docker["installed"]["ddp-openstates-api-1"] = _direct_url(B)
    rc, out = _check()
    assert rc == 1 and re.search(rf"DRIFT installed in ddp-openstates-api-1 is {B}, but image img:v61 is {A}", out), out
    assert "rebuild both api-v3 copies at the live image's core" in out and "the image, then any stored recompute, then api-v3" in out, out


def test_two_containers_agreeing_with_each_other_but_not_the_image_both_drift(docker):
    """Both api-v3 copies rebuilt from a newer main than the image: each is compared with the image, not each other."""
    docker["installed"]["ddp-openstates-api-1"] = _direct_url(B)
    docker["installed"]["api-ec2"] = _direct_url(B)
    rc, out = _check(containers=("ddp-openstates-api-1", "api-ec2"))
    assert rc == 1, out
    drift_lines = [l for l in out.splitlines() if l.startswith("DRIFT")]
    assert len(drift_lines) == 2 and all(A in l and B in l for l in drift_lines), out


def test_one_of_two_containers_drifting_fails(docker):
    docker["installed"]["api-ec2"] = _direct_url(B)
    rc, out = _check(containers=("ddp-openstates-api-1", "api-ec2"))
    assert rc == 1 and "DRIFT installed in api-ec2" in out and "ddp-openstates-api-1 is" not in out, out


def test_pypi_openstates_in_the_container_is_drift(docker):
    """PyPI's openstates says 6.26.5 too; no direct_url.json means it is not the fork at a commit."""
    docker["installed"]["ddp-openstates-api-1"] = ""
    rc, out = _check()
    assert rc == 1 and "not an archive install of the fork" in out, out


def test_a_non_fork_archive_url_is_drift(docker):
    docker["installed"]["ddp-openstates-api-1"] = json.dumps(
        {"url": f"https://github.com/openstates/openstates-core/archive/{A}.tar.gz"})
    rc, out = _check()
    assert rc == 1, out


@pytest.mark.parametrize("url", [
    f"https://example.invalid/?next=https://github.com/Digital-Democracy-Project/openstates-core/archive/{A}.tar.gz",
    URL.format(A) + ".evil",
    URL.format(A).replace("https://", "http://"),
    None, 123, ["x"],
])
def test_an_installed_url_that_is_not_exactly_the_fork_archive_is_drift(docker, url):
    docker["installed"]["ddp-openstates-api-1"] = json.dumps({"url": url})
    rc, out = _check()
    assert rc == 1 and "not an archive install of the fork" in out, out


@pytest.mark.parametrize("payload", ["[]", "null", '"text"', "not json"])
def test_installed_metadata_of_the_wrong_shape_is_an_error_not_a_crash(docker, payload):
    docker["installed"]["ddp-openstates-api-1"] = payload
    rc, out = _check()
    assert rc == 2 and "ERROR installed:" in out, out


# --- unreadable sources: exit 2, never a pass -------------------------------------------------------

def test_image_without_a_record_is_an_error_not_a_pass(docker):
    rc, out = _check(image="img:v60")
    assert rc == 2 and "has no readable /opt/openstates-core/DDP_CORE_COMMIT" in out and "--image-core" in out, out


def test_image_record_that_is_not_a_full_sha_is_an_error(docker):
    docker["image"]["img:v61"] = A[:9]
    rc, out = _check()
    assert rc == 2, out


@pytest.mark.parametrize("image,image_core", [(None, None), ("img:v61", A), (None, A[:9])])
def test_image_source_must_be_exactly_one_full_commit(docker, image, image_core):
    rc, out = _check(image=image, image_core=image_core)
    assert rc == 2, out


@pytest.mark.parametrize("image,image_core", [("img:v61", None), (None, A)])
def test_an_image_with_no_container_to_compare_is_an_error_not_a_pass(docker, image, image_core):
    rc, out = _check(image=image, image_core=image_core, containers=())
    assert rc == 2 and "no api-v3 container given" in out, out


def test_container_not_running_is_an_error(docker):
    rc, out = _check(containers=("ddp-openstates-api-1", "gone"))
    assert rc == 2 and "No such container: gone" in out, out


# --- ddp-sync's cloud loader (SYNC-180) -------------------------------------------------------------
# cloud_loader.py imports each cloud scrape into RDS inside ddp-sync's container, with ddp-sync's own copy of core
# (found 2026-11-18 at v62's 44c3b8dc while v65 was live). Its build records the commit like the image does.

def test_passes_when_the_ddp_sync_loader_agrees(docker):
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 0, out
    assert f"{A}  ddp-sync loader in ddp-sync" in out
    assert "1 api-v3 container(s) and 1 ddp-sync container(s) all run core" in out, out


def test_a_ddp_sync_loader_on_another_core_fails_naming_both_commits(docker):
    """The 11-18 case: the image moved on, ddp-sync was not rebuilt."""
    docker["loader"]["ddp-sync"] = B
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 1, out
    assert re.search(rf"DRIFT ddp-sync loader in ddp-sync is {B}, but image \(--image-core\) is {A}", out), out
    assert "rebuild ddp-sync on EC2 with DDP_CORE_SHA" in out, out


def test_a_ddp_sync_loader_matching_api_v3_but_not_the_image_still_drifts(docker):
    docker["loader"]["ddp-sync"] = B
    docker["installed"]["ddp-openstates-api-1"] = _direct_url(B)
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 1 and len([l for l in out.splitlines() if l.startswith("DRIFT")]) == 2, out


def test_a_ddp_sync_built_before_the_record_is_an_error_not_a_pass(docker):
    del docker["loader"]["ddp-sync"]
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 2 and "built before SYNC-180" in out and "OK:" not in out, out


@pytest.mark.parametrize("record", ["", "44c3b8dc", "main", A.upper()])
def test_a_ddp_sync_record_that_is_not_a_full_commit_is_an_error(docker, record):
    docker["loader"]["ddp-sync"] = record
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 2 and "is not a full commit" in out, out


# --- ddp-sync's scrapers commit (SYNC-188): reported, not compared ----------------------------------------
# ddp-sync's build fetches scrapers at DDP_SCRAPERS_SHA and records it; the scrapers image keeps no such record, so the
# check prints it for the release to read and errors when it is missing, but never compares it with a core commit.

def test_the_ddp_sync_scrapers_commit_is_reported(docker):
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 0, out
    assert f"{S}  ddp-sync scrapers in ddp-sync (openstates-scrapers, reported only)" in out, out
    assert "DRIFT" not in out, out


def test_a_ddp_sync_built_before_the_scrapers_record_is_an_error_not_a_pass(docker):
    del docker["loader_scrapers"]["ddp-sync"]
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 2 and "built before SYNC-188" in out and "OK:" not in out, out
    assert f"{A}  ddp-sync loader in ddp-sync" in out, out  # the core is still read and shown


@pytest.mark.parametrize("record", ["", "a121b5dd", "main", S.upper()])
def test_a_ddp_sync_scrapers_record_that_is_not_a_full_commit_is_an_error(docker, record):
    docker["loader_scrapers"]["ddp-sync"] = record
    rc, out = _check(image=None, image_core=A, sync_containers=("ddp-sync",))
    assert rc == 2 and drift.SCRAPERS_RECORD in out and "is not a full commit" in out, out


def test_no_ddp_sync_container_is_read_unless_one_is_named(docker):
    """The Mac runs ddp-sync natively (no container), so refresh-api-v3.sh's check must not look for one."""
    rc, out = _check()
    assert rc == 0, out
    assert not [c for c in docker["calls"] if c[1] == "exec" and c[3] == "cat"], docker["calls"]


def test_sync_container_option_reaches_the_check(docker):
    docker["loader"]["ddp-sync"] = B
    out = io.StringIO()
    rc = drift.main(["check-core-pin-drift.py", "--image-core", A, "--sync-container", "ddp-sync"], out=out)
    assert rc == 1 and B in out.getvalue(), out.getvalue()


# --- the real files ---------------------------------------------------------------------------------

def test_the_dockerfile_records_the_core_commit_where_the_checker_and_deploy_script_read_it():
    dockerfile = open(os.path.join(HERE, "Dockerfile")).read()
    write = dockerfile.index(f"git -C /opt/openstates-core rev-parse HEAD > {drift.IMAGE_RECORD}")
    assert write < dockerfile.index("rm -rf /opt/openstates-core/.git"), "the record must be written before .git is deleted"
    assert drift.IMAGE_RECORD in open(os.path.join(HERE, "deploy-scrapers-image.sh")).read()


def test_the_api_v3_build_installs_core_at_the_given_commit_the_checker_can_read():
    """deploy/Dockerfile.ddp (the build both api-v3 copies use) installs the fork archive at DDP_CORE_SHA, the scrapers
    image's core (OPEN-586 follow-up), whose URL is what pip records in direct_url.json. It no longer asks GitHub for
    main (an unauthenticated lookup that hit GitHub's hourly limit on 2026-11-17), and the compose file passes the
    commit in. An install of `archive/main.tar.gz` would record no commit."""
    dockerfile = open(os.path.join(HERE, "deploy", "Dockerfile.ddp")).read()
    assert "api.github.com" not in dockerfile and "heads/main" not in dockerfile
    arg = re.search(r"^ARG DDP_CORE_SHA$", dockerfile, re.M)
    m = re.search(r'"openstates @ (https://\S+/archive/)\$\{DDP_CORE_SHA\}(\.tar\.gz)"', dockerfile)
    assert arg and m and arg.start() < m.start(), "the archive must be installed at the commit passed in"
    assert drift._fork_sha(m.group(1) + A + m.group(2)) == A
    assert "--no-deps --ignore-requires-python" in dockerfile
    assert "ddp-openstates-core.txt" not in dockerfile
    compose = open(os.path.join(HERE, "deploy", "docker-compose.ddp.yml")).read()
    assert re.search(r"^ +args:\n(?: +#.*\n)* +DDP_CORE_SHA: \$\{DDP_CORE_SHA:-\}$", compose, re.M), compose


def test_every_compose_file_that_builds_the_api_v3_image_passes_the_core_commit():
    """EC2 builds with docker-compose.rds.yml, the Mac with docker-compose.ddp.yml (review of #402): a compose file that
    builds Dockerfile.ddp without passing DDP_CORE_SHA hands the build an empty value and the build stops."""
    import glob
    builders = [p for p in sorted(glob.glob(os.path.join(HERE, "deploy", "docker-compose*.yml")))
                if "Dockerfile.ddp" in open(p).read()]
    assert {os.path.basename(p) for p in builders} >= {"docker-compose.ddp.yml", "docker-compose.rds.yml"}, builders
    for p in builders:
        text = open(p).read()
        assert re.search(r"^ +dockerfile: \.\./deploy/Dockerfile\.ddp\n +args:\n(?: +#.*\n)* +DDP_CORE_SHA: \$\{DDP_CORE_SHA:-\}$",
                         text, re.M), os.path.basename(p)


def test_the_api_v3_build_imports_the_app_after_everything_it_runs_on_is_in_place():
    """OPEN-616: an image that cannot start fails at build time. The import runs after the app is copied in and after
    core (at DDP_CORE_SHA) and psycopg2 are installed, so it imports exactly what the container will run; the database
    address it is given is a placeholder (importing the app opens no connection)."""
    dockerfile = open(os.path.join(HERE, "deploy", "Dockerfile.ddp")).read()
    m = re.search(r'^RUN DATABASE_URL=(\S+) python -c "import api\.main"$', dockerfile, re.M)
    assert m, "the build must import api.main"
    for earlier in ("COPY . /app", "openstates @ https://", "psycopg2-binary=="):
        assert dockerfile.rindex(earlier) < m.start(), f"the import must come after every {earlier!r}"
    assert m.group(1).startswith("postgresql://build-check:unused@localhost:1/")


def _dockerfile_core_check(value):
    """Run the Dockerfile's own DDP_CORE_SHA check (the part of its RUN before the install) in a shell."""
    dockerfile = open(os.path.join(HERE, "deploy", "Dockerfile.ddp")).read()
    run = re.search(r"^ARG DDP_CORE_SHA\nRUN (.*?)\n +&& echo \"DDP openstates-core", dockerfile, re.M | re.S).group(1)
    return subprocess.run(["sh", "-c", run.rstrip(" \\")], env=dict(os.environ, DDP_CORE_SHA=value),
                          capture_output=True, text=True)


@pytest.mark.parametrize("value", ["", "main", A[:9], A.upper(), A + "0", A + "\nmain"])
def test_the_api_v3_build_refuses_anything_but_a_full_commit(value):
    r = _dockerfile_core_check(value)
    assert r.returncode != 0 and "DDP_CORE_SHA must be" in r.stderr, (value, r)


def test_the_api_v3_build_accepts_a_full_commit():
    r = _dockerfile_core_check(A)
    assert r.returncode == 0, r


def test_print_image_core_prints_the_image_record(docker):
    out = io.StringIO()
    assert drift.main(["x", "--print-image-core", "--image", "img:v61"], out=out) == 0
    assert out.getvalue() == A + "\n"
    out = io.StringIO()
    assert drift.main(["x", "--print-image-core", "--image-core", B], out=out) == 0
    assert out.getvalue() == B + "\n"
    assert not [c for c in docker["calls"] if c[1] == "exec"], "printing the image's core reads no container"


@pytest.mark.parametrize("argv", [[], ["--image", "img:v61", "--image-core", A], ["--image-core", A[:9]],
                                  ["--image", "img:none"]])
def test_print_image_core_without_one_readable_full_commit_is_an_error(docker, argv):
    out = io.StringIO()
    assert drift.main(["x", "--print-image-core", *argv], out=out) == 2
    assert out.getvalue().startswith("ERROR "), out.getvalue()


def test_the_pin_option_is_gone():
    with pytest.raises(SystemExit):
        drift.main(["check-core-pin-drift.py", "--pin", "x", "--image-core", A], out=io.StringIO())


def test_commits_sharing_a_short_prefix_still_differ(docker):
    """The whole SHA is compared, not the 9-character form the ops notes use."""
    near = A[:-1] + ("0" if A[-1] != "0" else "1")
    docker["image"]["img:v61"] = near
    rc, out = _check()
    assert rc == 1 and near in out and A in out, out


# --- refresh-api-v3.sh ends with the check ----------------------------------------------------------

STUB_DOCKER = """#!/usr/bin/env bash
case "$*" in
  "context show") echo "${DOCKER_CONTEXT:-default}"; exit 0;;
  "context inspect "*) c="$3"; echo "unix:///stub/${c}.sock"; exit 0;;
  "info --format {{.Name}}") echo "${DOCKER_CONTEXT:-default}"; exit 0;;
  save*) echo image-bytes; exit 0;;
  load*|*" load") cat >/dev/null; exit 0;;
  *"image inspect"*) echo sha256:abc; exit 0;;
esac
case "$1" in
  exec) [ "$STUB_INSTALLED" = none ] && echo "" || echo "{\\"url\\": \\"https://github.com/Digital-Democracy-Project/openstates-core/archive/$STUB_INSTALLED.tar.gz\\"}"; exit 0;;
  run) echo "$STUB_IMAGE"; exit 0;;
esac
case "$*" in
  *StartedAt*) echo "2026-11-03T00:00:00Z";;
  *Health.Status*) echo "healthy";;
esac
exit 0
"""


@pytest.fixture
def refresh_host(tmp_path):
    deploy = tmp_path / "deploy"
    deploy.mkdir()
    (deploy / "sync-manifest.sh").write_text("exit 0\n")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    compose = f'#!/usr/bin/env bash\necho "$* DDP_CORE_SHA=${{DDP_CORE_SHA:-unset}}" >> {tmp_path}/compose-calls\nexit 0\n'
    for name, body in (("docker", STUB_DOCKER), ("docker-compose", compose)):
        p = bin_dir / name
        p.write_text(body)
        p.chmod(p.stat().st_mode | stat.S_IEXEC)
    origin, api_v3 = tmp_path / "origin.git", tmp_path / "api-v3"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
    subprocess.run(["git", "clone", "-q", str(origin), str(api_v3)], check=True, capture_output=True)
    for cmd in (["git", "config", "user.email", "t@t"], ["git", "config", "user.name", "t"]):
        subprocess.run(cmd, cwd=api_v3, check=True)
    (api_v3 / "README.md").write_text("api-v3 (no pin file since OPEN-586)\n")
    subprocess.run(["git", "add", "."], cwd=api_v3, check=True)
    subprocess.run(["git", "commit", "-q", "-m", "init"], cwd=api_v3, check=True)
    subprocess.run(["git", "push", "-q", "origin", "main"], cwd=api_v3, check=True, capture_output=True)
    (tmp_path / "colima-test.sh").write_text('#!/usr/bin/env bash\necho "unset DOCKER_HOST"\necho "export DOCKER_CONTEXT=colima-test"\n')
    script = tmp_path / "refresh-api-v3.sh"
    shutil.copy(os.path.join(HERE, "refresh-api-v3.sh"), script)
    return dict(tmp=tmp_path, deploy=deploy, bin=bin_dir, api_v3=api_v3, script=script)


def _refresh(h, **env):
    e = dict(os.environ, PATH=f"{h['bin']}:{os.environ['PATH']}", COMPOSE_DIR=str(h["deploy"]),
             LOG=str(h["tmp"] / "os-api.log"), API_V3_DIR=str(h["api_v3"]), REPO_DIR=HERE,
             STUB_INSTALLED=A, STUB_IMAGE=A, DDP_COLIMA_TEST_SH=str(h["tmp"] / "colima-test.sh"))
    e.pop("SCRAPERS_IMAGE", None)
    e.pop("SCRAPERS_IMAGE_CORE", None)
    e.update(env)
    return subprocess.run(["bash", str(h["script"])], env=e, capture_output=True, text=True, timeout=60)


def test_refresh_passes_when_all_agree(refresh_host):
    r = _refresh(refresh_host, SCRAPERS_IMAGE="img:v61")
    assert r.returncode == 0, r.stdout + r.stderr
    assert f"all run core {A}" in r.stdout


def test_refresh_fails_on_a_planted_image_mismatch(refresh_host):
    r = _refresh(refresh_host, SCRAPERS_IMAGE_CORE=B)
    assert r.returncode == 1, r.stdout + r.stderr
    assert A in r.stdout and B in r.stdout and "FATAL: core pin drift check exited 1" in r.stdout


def test_refresh_fails_on_a_planted_container_mismatch(refresh_host):
    r = _refresh(refresh_host, SCRAPERS_IMAGE="img:v61", STUB_INSTALLED=B)
    assert r.returncode == 1, r.stdout + r.stderr


def test_refresh_without_an_image_fails_rather_than_passing_unchecked(refresh_host):
    r = _refresh(refresh_host)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "no scrapers image given" in r.stdout


def _compose_calls(h):
    p = h["tmp"] / "compose-calls"
    return p.read_text().splitlines() if p.exists() else []


def test_refresh_builds_api_v3_at_the_images_core(refresh_host):
    """OPEN-586 follow-up: the build gets the image's recorded core, read before anything is built."""
    r = _refresh(refresh_host, SCRAPERS_IMAGE="img:v61")
    assert r.returncode == 0, r.stdout + r.stderr
    builds = [c for c in _compose_calls(refresh_host) if " build api" in c]
    assert builds == [f"-f docker-compose.ddp.yml build api DDP_CORE_SHA={A}"], _compose_calls(refresh_host)


def test_refresh_builds_at_an_image_core_given_by_sha(refresh_host):
    r = _refresh(refresh_host, SCRAPERS_IMAGE_CORE=B, STUB_INSTALLED=B)
    assert r.returncode == 0, r.stdout + r.stderr
    assert f"build api DDP_CORE_SHA={B}" in "\n".join(_compose_calls(refresh_host))


@pytest.mark.parametrize("env", [{}, {"SCRAPERS_IMAGE_CORE": "main"}, {"SCRAPERS_IMAGE": "img:v61", "SCRAPERS_IMAGE_CORE": A}])
def test_refresh_without_one_readable_image_core_builds_nothing(refresh_host, env):
    """No image, a bad sha or both given: stop before the build, the running container untouched."""
    r = _refresh(refresh_host, **env)
    assert r.returncode == 2, r.stdout + r.stderr
    assert "nothing was built" in r.stdout
    assert _compose_calls(refresh_host) == [], _compose_calls(refresh_host)
