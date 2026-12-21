"""OPEN-1734: nh-insert-task.py, the one-off task runner of the NH insert tool. No network, no database: S3 is a stand-in
that serves tarballs built here, and the tool is a recorder in a temporary folder."""
import importlib.util
import io
import os
import tarfile

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("nh_task", os.path.join(HERE, "nh-insert-task.py"))
task = importlib.util.module_from_spec(spec)
spec.loader.exec_module(task)

PAGE = "page_bill-status-legacy-bs2016-bill-docket-aspx-lsr-%s-sy-2026-sortoption-txtsessionyear-2026.html"
INNER = "_probe/nh/bill-pages/"


def make_tgz(path, members):
    with tarfile.open(path, "w:gz") as tar:
        for name, data in members.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))


class Memory:
    def __init__(self, tmp, folders):
        self.folders, self.tmp, self.asked = folders, tmp, []

    def fetch(self, key, dest):
        self.asked.append(key)
        folder = key.rsplit("/", 1)[0]
        if folder not in self.folders:
            return "absent"
        make_tgz(dest, self.folders[folder])
        return "found"

    def store(self, path, key):  # the runner's preflight marker; Store below records it
        pass


def test_pages_of_every_folder_land_flat_in_one_directory_and_nothing_else_is_extracted(tmp_path):
    mem = Memory(tmp_path, {
        "a": {INNER + PAGE % "0001": b"x", INNER + PAGE % "0010": b"y", "bill_0f.json": b"{}",
              INNER + "other.html": b"z", INNER + "page_notes.txt": b"t",
              INNER + "page_dir/" + PAGE % "0011": b"s"},
        "b": {INNER + PAGE % "0020": b"w"}})
    dest = tmp_path / "pages"
    dest.mkdir()
    assert task.fetch_pages(mem, ["a", "b"], str(dest)) == 3  # not: a page in a sub-folder, the json, other .html
    assert sorted(os.listdir(dest)) == sorted([PAGE % n for n in ("0001", "0010", "0020")])
    assert mem.asked == ["a/sample.tar.gz", "b/sample.tar.gz"]


def test_a_page_name_in_two_folders_is_refused(tmp_path):
    mem = Memory(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}, "b": {INNER + PAGE % "0001": b"y"}})
    with pytest.raises(RuntimeError, match="in two folders"):
        task.fetch_pages(mem, ["a", "b"], str(tmp_path))


def test_a_folder_that_is_not_found_is_refused_naming_it(tmp_path):
    with pytest.raises(RuntimeError, match="nope/sample.tar.gz: absent"):
        task.fetch_pages(Memory(tmp_path, {}), ["nope"], str(tmp_path))


def test_main_sets_the_connection_before_the_tool_loads_passes_the_arguments_and_never_prints_the_url(
        tmp_path, monkeypatch, capsys):
    (tmp_path / "insert-nh-docket-versions.py").write_text(
        "import os\nDATABASE_URL = os.getenv('DATABASE_URL')\n"
        "def main(argv):\n    print('TOOL', DATABASE_URL is not None, argv)\n    raise SystemExit(3)\n")
    mem = Memory(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: mem)
    for k, v in dict(MEMORY_BUCKET="b", RDS_USERNAME="u", RDS_PASSWORD="SECRETPW", RDS_HOST="h", RDS_PORT="5432",
                     RDS_DBNAME="d").items():
        monkeypatch.setenv(k, v)
    monkeypatch.delenv("DATABASE_URL", raising=False)
    code = task.main(["a", "--state", "NH", "--session", "2026"])
    out = capsys.readouterr()
    assert code == 3  # the tool's own exit status
    assert "saved pages found: 1" in out.out
    assert "TOOL True ['--state', 'NH', '--session', '2026', '--pages'" in out.out
    assert "'--scrapers', '/opt/openstates-scrapers']" in out.out
    assert "SECRETPW" not in out.out + out.err and "postgresql://" not in out.out + out.err


@pytest.mark.parametrize("argv", [[], ["a"], ["--state", "NH"], ["a", "--pages", "x"], ["a", "--scrapers", "x"]])
def test_bad_usage_exits_2_and_runs_nothing(argv, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    assert task.main(argv) == 2


def test_no_bucket_exits_2(monkeypatch):
    monkeypatch.delenv("MEMORY_BUCKET", raising=False)
    assert task.main(["a", "--state", "NH"]) == 2


def test_both_files_are_copied_into_the_image_and_the_runner_has_no_dependency_the_image_lacks():
    text = open(os.path.join(HERE, "Dockerfile")).read()
    copies = [ln.split() for ln in text.splitlines() if ln.startswith("COPY ")]
    for name in ("insert-nh-docket-versions.py", "insert-nh-widen-links.py", "relabel-nh-amend-links.py", "fix-sponsor-words.py", "rematch-sponsor-chamber.py", "nh-insert-task.py"):
        assert any(name in c for c in copies), name
    reqs = open(os.path.join(HERE, "requirements-openstates.txt")).read()
    assert "psycopg2-binary==" in reqs and "feedparser==" in reqs and "boto3" in reqs


def test_the_same_page_twice_in_one_folder_is_refused(tmp_path):
    tgz = tmp_path / "t.tgz"
    with tarfile.open(tgz, "w:gz") as tar:
        for data in (b"first", b"second"):
            info = tarfile.TarInfo(INNER + PAGE % "0001")
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))

    class Mem:
        def fetch(self, key, dest):
            os.replace(tgz, dest)
            return "found"
    with pytest.raises(RuntimeError, match="in two folders"):
        task.fetch_pages(Mem(), ["a"], str(tmp_path))


# OPEN-1734: the real run's way-back folder is uploaded before the task's disk is thrown away.
class Store(Memory):
    def __init__(self, tmp, folders, fail=False, fail_preflight=False):
        super().__init__(tmp, folders)
        self.stored, self.fail, self.fail_preflight, self.preflight = {}, fail, fail_preflight, {}

    def store(self, path, key):
        preflight = key.endswith("/preflight.ok")  # the marker is kept apart from the way-back files
        if self.fail_preflight if preflight else self.fail:
            raise OSError("denied")
        if preflight:
            self.preflight[key] = open(path).read()
            open(os.path.join(self.tmp, "preflight_seen"), "w").write("1")
            return
        self.stored[key] = open(path, "rb").read()


def run_main(tmp_path, monkeypatch, tool_src, argv, store, run_id="run1"):
    (tmp_path / "insert-nh-docket-versions.py").write_text(tool_src)
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: store)
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    monkeypatch.setenv("RUN_ID", run_id)
    monkeypatch.setenv("DATABASE_URL", "x")
    return task.main(argv)


WRITES = ("import os, sys\n"
          "def main(argv):\n"
          "    d = argv[argv.index('--list') + 1]\n"
          "    os.makedirs(d)\n"
          "    open(os.path.join(d, 'undo.sql'), 'w').write('DELETE;')\n"
          "    open(os.path.join(d, 'versions.csv'), 'w').write('id\\n1\\n')\n"
          "    print('INSERTED', argv)\n")


def test_a_commit_run_uploads_the_way_back_folder_under_a_dated_run_key(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    wb = str(tmp_path / "wb")
    code = run_main(tmp_path, monkeypatch, WRITES, ["a", "--state", "NH", "--commit", "--list", wb], store)
    out = capsys.readouterr().out
    day = task.datetime.datetime.utcnow().strftime("%Y%m%d")
    assert code == 0 and set(store.stored) == {f"nh-insert-wayback/{day}/run1/undo.sql",
                                               f"nh-insert-wayback/{day}/run1/versions.csv"}
    assert f"way-back uploaded: 2 files, 12 bytes, key prefix nh-insert-wayback/{day}/run1" in out


def test_a_commit_run_without_list_gets_one_chosen_by_the_runner(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    code = run_main(tmp_path, monkeypatch, WRITES, ["a", "--state", "NH", "--commit"], store, run_id="r2")
    assert code == 0 and "/tmp/nh-wayback-r2" in capsys.readouterr().out and len(store.stored) == 2
    shutil_rm = __import__("shutil").rmtree
    shutil_rm("/tmp/nh-wayback-r2")


def test_a_failing_upload_fails_the_task_loudly_even_after_a_successful_commit(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}}, fail=True)
    code = run_main(tmp_path, monkeypatch, WRITES, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    err = capsys.readouterr().err
    assert code == 3 and "WAY-BACK NOT SAVED" in err and "rows ARE written" in err and "printed per-bill lines" in err


def test_the_way_back_is_uploaded_when_the_tool_fails_after_writing_and_its_exit_code_is_kept(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = WRITES + "    raise SystemExit('UNKNOWN outcome')\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 1 and len(store.stored) == 2


def test_the_way_back_is_uploaded_even_when_the_tool_raises_an_error(tmp_path, monkeypatch):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = WRITES + "    raise RuntimeError('boom')\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 2 and len(store.stored) == 2  # the runner's own error path (exit 2); the list was uploaded first


def test_a_dry_run_uploads_nothing_and_adds_no_list(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = "def main(argv):\n    print('ARGS', argv)\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH"], store)
    out = capsys.readouterr().out
    assert code == 0 and store.stored == {} and "--list" not in out and "way-back uploaded" not in out


def test_a_commit_that_aborted_before_writing_has_nothing_to_upload_and_is_not_a_failure_of_the_upload(
        tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}}, fail=True)  # would fail if anything were uploaded
    src = "def main(argv):\n    raise SystemExit('aborted, nothing written: count differs')\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 1 and store.stored == {} and "NOT SAVED" not in capsys.readouterr().err


def test_a_partial_folder_left_by_an_unknown_commit_outcome_is_uploaded_too(tmp_path, monkeypatch):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = ("import os\n"
           "def main(argv):\n"
           "    d = argv[argv.index('--list') + 1] + '.partial'\n"
           "    os.makedirs(d)\n"
           "    open(os.path.join(d, 'undo.sql'), 'w').write('DELETE;')\n"
           "    raise SystemExit('the outcome is UNKNOWN')\n")
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 1 and [k.rsplit("/", 1)[1] for k in store.stored] == ["undo.sql"] and "/partial/" in list(store.stored)[0]


def test_a_run_that_reports_success_but_left_no_undo_file_fails_the_task(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = "def main(argv):\n    print('INSERTED')\n"  # claims success, writes no way-back folder
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 3 and "WAY-BACK NOT SAVED" in capsys.readouterr().err


def test_a_normal_file_and_a_partial_file_of_the_same_name_do_not_share_a_key(tmp_path, monkeypatch):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = ("import os\n"
           "def main(argv):\n"
           "    d = argv[argv.index('--list') + 1]\n"
           "    for folder in (d, d + '.partial'):\n"
           "        os.makedirs(folder)\n"
           "        open(os.path.join(folder, 'undo.sql'), 'w').write(folder)\n")
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 0 and len(store.stored) == 2


def test_a_link_in_the_way_back_folder_is_not_followed(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = WRITES + "    os.symlink('/etc/hosts', os.path.join(d, 'evil.csv'))\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store)
    assert code == 3 and "evil.csv" not in "".join(store.stored)


def test_an_unsafe_run_id_is_replaced_not_used_in_a_path_or_key(tmp_path, monkeypatch, capsys):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    code = run_main(tmp_path, monkeypatch, WRITES, ["a", "--state", "NH", "--commit", "--list", str(tmp_path / "wb")], store,
                    run_id="../../x")
    assert code == 0 and not any(".." in k for k in store.stored)


# OPEN-1734: preflight write-proof, before the tool runs, on every run.
SEES = ("import os\n"
        "def main(argv):\n"
        "    print('TOOL saw preflight', os.path.exists(os.environ['SEEN']))\n")


@pytest.mark.parametrize("extra", [[], ["--commit", "--list", "WB"]])
def test_the_preflight_marker_is_written_before_the_tool_on_a_dry_run_and_a_commit_run(tmp_path, monkeypatch, capsys, extra):
    monkeypatch.setenv("SEEN", str(tmp_path / "preflight_seen"))
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}})
    src = SEES if not extra else (SEES + "    d = argv[argv.index('--list') + 1]\n    os.makedirs(d)\n"
                                  "    open(os.path.join(d, 'undo.sql'), 'w').write('D')\n")
    argv = ["a", "--state", "NH", *[str(tmp_path / "wb") if x == "WB" else x for x in extra]]
    code = run_main(tmp_path, monkeypatch, src, argv, store)
    out = capsys.readouterr().out
    day = task.datetime.datetime.utcnow().strftime("%Y%m%d")
    mode = "commit" if extra else "dry"
    assert code == 0 and "TOOL saw preflight True" in out
    assert list(store.preflight) == [f"nh-insert-wayback/{day}/run1/preflight.ok"]
    assert store.preflight[f"nh-insert-wayback/{day}/run1/preflight.ok"] == f"run run1 {day[:4]}-{day[4:6]}-{day[6:]} {mode}\n"
    assert f"way-back preflight ok: nh-insert-wayback/{day}/run1" in out


@pytest.mark.parametrize("extra", [[], ["--commit"]])
def test_a_failing_preflight_write_exits_3_and_the_tool_is_never_called(tmp_path, monkeypatch, capsys, extra):
    store = Store(tmp_path, {"a": {INNER + PAGE % "0001": b"x"}}, fail_preflight=True)
    src = "def main(argv):\n    print('TOOL RAN')\n"
    code = run_main(tmp_path, monkeypatch, src, ["a", "--state", "NH", *extra], store)
    out = capsys.readouterr()
    assert code == 3 and "TOOL RAN" not in out.out and "preflight write FAILED" in out.err
    assert "nh-insert-wayback/" in out.err and "denied" not in out.err


def test_widen_links_runs_the_widen_tool_with_no_pages_and_the_same_preflight_and_way_back(tmp_path, monkeypatch, capsys):
    """OPEN-1774: `widen-links` fetches no tarball, passes only --scrapers (never --pages), and keeps the way-back upload."""
    store = Store(tmp_path, {})
    (tmp_path / "insert-nh-widen-links.py").write_text(WRITES)
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: store)
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("DATABASE_URL", "x")
    code = task.main(["widen-links", "--state", "NH", "--commit", "--max-bills", "5", "--list", str(tmp_path / "wb")])
    cap = capsys.readouterr()
    out = cap.out
    assert code == 0 and store.asked == [], cap.err  # no tarball was asked for
    assert "'--scrapers', '/opt/openstates-scrapers'" in out and "--pages" not in out
    assert any(k.endswith("/undo.sql") for k in store.stored) and any(k.endswith("/preflight.ok") for k in store.preflight)


def test_relabel_amend_runs_the_relabel_tool_with_no_pages_no_scrapers_and_the_same_preflight_and_way_back(tmp_path, monkeypatch, capsys):
    """OPEN-1790: `relabel-amend` is database only: no tarball, neither --pages nor --scrapers; preflight and way-back as before."""
    store = Store(tmp_path, {})
    (tmp_path / "relabel-nh-amend-links.py").write_text(WRITES)
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: store)
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("DATABASE_URL", "x")
    code = task.main(["relabel-amend", "--state", "NH", "--commit", "--max-rows", "5", "--list", str(tmp_path / "wb")])
    cap = capsys.readouterr()
    out = cap.out
    assert code == 0 and store.asked == [], cap.err
    assert "--scrapers" not in out and "--pages" not in out and "'--max-rows', '5'" in out
    assert any(k.endswith("/undo.sql") for k in store.stored) and any(k.endswith("/preflight.ok") for k in store.preflight)


def test_sponsor_words_runs_the_sponsor_tool_with_no_pages_and_no_scrapers_and_the_same_preflight_and_way_back(
        tmp_path, monkeypatch, capsys):
    """OPEN-1791: `sponsor-words` fetches no tarball, passes neither --pages nor --scrapers, and keeps the way-back upload."""
    store = Store(tmp_path, {})
    (tmp_path / "fix-sponsor-words.py").write_text(WRITES)
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: store)
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("DATABASE_URL", "x")
    code = task.main(["sponsor-words", "--states", "CA,IN,CO,NV", "--commit", "--max-rows", "5", "--list", str(tmp_path / "wb")])
    cap = capsys.readouterr()
    assert code == 0 and store.asked == [], cap.err
    assert "--scrapers" not in cap.out and "--pages" not in cap.out and "'--states', 'CA,IN,CO,NV'" in cap.out
    assert any(k.endswith("/undo.sql") for k in store.stored) and any(k.endswith("/preflight.ok") for k in store.preflight)


def test_sponsor_chamber_runs_the_rematch_tool_with_no_pages_and_no_scrapers_and_the_same_preflight_and_way_back(
        tmp_path, monkeypatch, capsys):
    """OPEN-1792: `sponsor-chamber` fetches no tarball, passes neither --pages nor --scrapers, and keeps the way-back upload."""
    store = Store(tmp_path, {})
    (tmp_path / "rematch-sponsor-chamber.py").write_text(WRITES)
    monkeypatch.setattr(task, "HERE", str(tmp_path))
    monkeypatch.setattr(task.boto3, "client", lambda *a, **k: object())
    monkeypatch.setattr("cloud_collector.S3Memory", lambda *a, **k: store)
    monkeypatch.setenv("MEMORY_BUCKET", "b")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("DATABASE_URL", "x")
    code = task.main(["sponsor-chamber", "--state", "NC", "--commit", "--max-rows", "5", "--list", str(tmp_path / "wb")])
    cap = capsys.readouterr()
    assert code == 0 and store.asked == [], cap.err
    assert "--scrapers" not in cap.out and "--pages" not in cap.out and "'--state', 'NC'" in cap.out
    assert any(k.endswith("/undo.sql") for k in store.stored) and any(k.endswith("/preflight.ok") for k in store.preflight)
