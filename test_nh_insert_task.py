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
    for name in ("insert-nh-docket-versions.py", "nh-insert-task.py"):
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
