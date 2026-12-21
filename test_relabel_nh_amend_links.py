"""OPEN-1790: relabel-nh-amend-links.py. New Hampshire 2026 amendment links stored as application/pdf (the address answers a web page)
are set to text/html, nothing else written. No database and no network: the connection is an in-memory stand-in that records every
statement. What a stand-in cannot see (the WHERE itself, uuid[] casts) is proven on a real PostgreSQL by
test_relabel_nh_amend_links_postgres.py (opt-in: OPEN1790_TEST_DB)."""
import copy
import importlib.util
import os
import re

import pytest

pytest.importorskip("psycopg2")
pytest.importorskip("openstates.scrape")

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("relabel", os.path.join(HERE, "relabel-nh-amend-links.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

NH = "ocd-jurisdiction/country:us/state:nh/government"  # literal on purpose: not read back from the tool
AMEND = "https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?sy=2026&txtFormat=amend&id=2026-{}h"
OTHER = {"bills": 1500, "versions": 3000, "actions": 9000, "sponsorships": 8999, "vote events": 403, "person votes": 124922,
         "documents": 3374}


def row(n, media="application/pdf", url=None, session="2026", jur=NH, other_links=0):
    return dict(id=f"l{n}", version_id=f"v{n}", media_type=media, url=url or AMEND.format(f"{n:04d}"), identifier=f"HB {n}",
                other_links=other_links, has_document=False, session=session, jur=jur)


class FakeDb:
    """Link rows; a write is staged until commit and dropped by rollback."""

    def __init__(self, rows, other=None):
        self.rows = rows
        self.other = dict(other or OTHER)
        self.statements = []
        self.committed = 0
        self._work = None
        self.drift = None  # a callable run on the UPDATE (a stray write elsewhere)
        self.update_short = 0  # rows the UPDATE silently skips

    def connect(self, *a, **kw):
        return FakeConn(self)

    def state(self):
        return self._work if self._work is not None else self.rows

    def matching(self, jur, session):
        return [r for r in self.state() if r["jur"] == jur and r["session"] == session and r["url"].startswith("https://gc.nh.gov/")
                and re.search(r"[?&]txtformat=amend(&|#|$)", r["url"].lower()) and r["media_type"] == "application/pdf"]


class FakeConn:
    def __init__(self, db):
        self.db = db

    def get_dsn_parameters(self):
        return {"host": "h", "dbname": "openstates"}

    def set_session(self, readonly=False, isolation_level=None):
        pass

    def cursor(self, cursor_factory=None):
        return FakeCursor(self.db)

    def commit(self):
        if self.db._work is not None:
            self.db.rows = self.db._work
            self.db._work = None
        self.db.committed += 1

    def rollback(self):
        self.db._work = None

    def close(self):
        pass


class FakeCursor:
    def __init__(self, db):
        self.db = db
        self.rows = []
        self.rowcount = 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def fetchall(self):
        return self.rows

    def fetchone(self):
        return self.rows[0]

    def execute(self, sql, params=None):
        db, t = self.db, tool
        db.statements.append((sql, params))
        if sql == t.PLAN_SQL:
            assert params == (NH, "2026"), "state and session must both be bound"
            self.rows = [dict(r) for r in db.matching(*params)]
        elif sql in t.COUNT_SQL.values():
            name = next(k for k, v in t.COUNT_SQL.items() if v == sql)
            self.rows = [(len(db.state()),) if name == "links" else (db.other[name],)]
        elif sql == t.TYPES_SQL:
            types = {}
            for r in db.state():
                types[r["media_type"]] = types.get(r["media_type"], 0) + 1
            self.rows = list(types.items())
        elif sql in (t.LOCK_SQL, t.LOCK_VERSIONS_SQL):
            self.rows = [(i,) for i in params[0]]
        elif sql == t.BY_IDS_SQL:
            self.rows = [(r["id"], r["version_id"], r["media_type"], r["url"]) for r in db.state() if r["id"] in params[0]]
        elif sql == t.OTHERS_SQL:
            self.rows = [(sum(1 for r in db.state() if r["version_id"] in params[0] and r["id"] not in params[1]),)]
        elif sql == t.UPDATE_SQL:
            if db._work is None:
                db._work = copy.deepcopy(db.rows)
            if db.drift:
                db.drift(db)
            todo = [r for r in db._work if r["id"] in params[0] and r["media_type"] == "application/pdf"]
            for r in todo[:len(todo) - db.update_short]:
                r["media_type"] = "text/html"
            self.rowcount = len(todo) - db.update_short
        else:
            raise AssertionError(f"unexpected statement: {sql}")


def run(db, *extra, monkeypatch, capsys):
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    monkeypatch.setattr(tool.base, "DATABASE_URL", "x")
    try:
        tool.main(["--state", "NH", *extra])
        code = 0
    except SystemExit as err:
        code = err.code if isinstance(err.code, int) else 1
        if not isinstance(err.code, int):
            print(err.code)
    out = capsys.readouterr()
    return code, out.out + out.err


def commit_args(tmp_path, n, **kw):
    a = dict(max_rows=n, expect_rows=n, confirm="openstates", list=str(tmp_path / "wb"))
    a.update(kw)
    return ["--commit", "--max-rows", str(a["max_rows"]), "--expect-rows", str(a["expect_rows"]), "--confirm-db", a["confirm"],
            "--list", a["list"]]


def fresh(n=3):
    rows = [row(i) for i in range(1, n + 1)]
    rows += [row(90, jur="ocd-jurisdiction/country:us/state:mo/government"),  # another state's amend link
             row(91, session="2025"),  # NH 2025
             row(92, media="text/html"),  # already text/html
             row(93, url="https://gc.nh.gov/bill_Status/pdf.aspx?id=1&q=billVersion"),  # a pdf.aspx link
             row(94, url="https://example.org/x?txtFormat=amend")]  # another host
    return FakeDb(rows)


def types(db):
    out = {}
    for r in db.rows:
        out[r["media_type"]] = out.get(r["media_type"], 0) + 1
    return out


def test_trial_is_the_default_prints_the_rows_and_writes_nothing(monkeypatch, capsys):
    db = fresh()
    code, out = run(db, monkeypatch=monkeypatch, capsys=capsys)
    assert code == 0 and "would relabel 3 links" in out and "Trial: nothing written" in out
    assert "versions that hold another link: 0" in out and out.count("\thttps://gc.nh.gov/") == 3
    assert all("UPDATE" not in s for s, _ in db.statements) and db.committed == 0
    assert types(db) == {"application/pdf": 7, "text/html": 1}


def test_commit_relabels_exactly_the_matching_rows_and_nothing_else(monkeypatch, capsys, tmp_path):
    db = fresh()
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code == 0 and "relabelled 3 links to text/html" in out and db.committed == 1
    for r in db.rows:
        if r["id"] in ("l1", "l2", "l3"):
            assert r["media_type"] == "text/html"
        elif r["id"] == "l92":
            assert r["media_type"] == "text/html"
        else:
            assert r["media_type"] == "application/pdf", r["id"]  # another state, NH 2025, pdf.aspx, another host: untouched
    updates = [s for s, _ in db.statements if s.lstrip().upper().startswith(("UPDATE", "DELETE", "INSERT"))]
    assert updates == [tool.UPDATE_SQL]
    assert "SET media_type = 'text/html'" in tool.UPDATE_SQL and "updated_at" not in tool.UPDATE_SQL


def test_second_run_changes_nothing(monkeypatch, capsys, tmp_path):
    db = fresh()
    run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    code, out = run(db, monkeypatch=monkeypatch, capsys=capsys)
    assert code == 0 and "would relabel 0 links" in out
    code, out = run(db, *commit_args(tmp_path, 0, list=str(tmp_path / "wb2")), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "nothing to relabel" in out and db.committed == 1


@pytest.mark.parametrize("missing", ["--max-rows", "--expect-rows", "--confirm-db", "--list"])
def test_commit_needs_every_confirmation(monkeypatch, capsys, tmp_path, missing):
    args = commit_args(tmp_path, 3)
    i = args.index(missing)
    del args[i:i + 2]
    code, out = run(fresh(), *args, monkeypatch=monkeypatch, capsys=capsys)
    assert code == 2 and missing in out


def test_wrong_expected_count_wrong_database_or_small_cap_write_nothing(monkeypatch, capsys, tmp_path):
    for kw, text in (dict(expect_rows=2), "expect-rows 2"), (dict(max_rows=2), "max-rows 2"), (dict(confirm="other"), "not the database"):
        db = fresh()
        code, out = run(db, *commit_args(tmp_path, 3, list=str(tmp_path / f"w{len(text)}"), **kw), monkeypatch=monkeypatch, capsys=capsys)
        assert code != 0 and text in out and db.committed == 0 and types(db) == {"application/pdf": 7, "text/html": 1}


def test_an_existing_way_back_directory_is_refused(monkeypatch, capsys, tmp_path):
    (tmp_path / "wb").mkdir()
    code, out = run(fresh(), *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code == 2 and "already exists" in out


def test_a_version_with_another_link_aborts_before_any_write(monkeypatch, capsys, tmp_path):
    db = fresh()
    db.rows[1]["other_links"] = 1  # the plan sees a second link on that version
    db.rows.append(dict(row(95), version_id="v2", url="https://gc.nh.gov/x.pdf"))
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "another link" in out and db.committed == 0 and types(db)["application/pdf"] == 8


def test_a_change_after_the_plan_aborts_and_rolls_back(monkeypatch, capsys, tmp_path):
    db = fresh()
    db.other["documents"] = 3374

    def drift(d):  # a stray write elsewhere inside the transaction (a document appears)
        d.other["documents"] += 1

    db.drift = drift
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "documents: 3374 -> 3375" in out and db.committed == 0 and types(db) == {"application/pdf": 7, "text/html": 1}
    assert not (tmp_path / "wb").exists() and not (tmp_path / "wb.partial").exists()


def test_a_stray_media_type_change_elsewhere_aborts_even_when_every_count_is_equal(monkeypatch, capsys, tmp_path):
    db = fresh()

    def drift(d):  # another link row (not one of ours) flips to text/html in the same transaction: no row count moves
        next(r for r in d._work if r["id"] == "l90")["media_type"] = "text/html"

    db.drift = drift
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "link media types" in out and db.committed == 0


def test_a_link_changed_after_the_plan_is_refused(monkeypatch, capsys, tmp_path):
    db = fresh()
    orig = db.connect

    def connect(*a, **k):
        conn = orig()
        real = conn.cursor

        def cursor(cursor_factory=None):
            cur = real(cursor_factory)
            run_exec = cur.execute

            def execute(sql, params=None):
                if sql == tool.LOCK_SQL:  # between the plan and the lock another writer relabelled l2 already
                    db.rows[1]["media_type"] = "text/html"
                run_exec(sql, params)

            cur.execute = execute
            return cur

        conn.cursor = cursor
        return conn

    db.connect = connect
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "changed since the plan" in out and db.committed == 0


def test_an_update_that_touches_fewer_rows_than_planned_aborts(monkeypatch, capsys, tmp_path):
    db = fresh()
    db.update_short = 1
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "updated 2 link rows, planned 3" in out and db.committed == 0


def test_the_way_back_files_and_undo_round_trip(monkeypatch, capsys, tmp_path):
    import csv
    import sqlite3

    db = fresh()
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code == 0
    wb = tmp_path / "wb"
    assert sorted(p.name for p in wb.iterdir()) == ["links_after.csv", "links_before.csv", "undo.sql"] and not (tmp_path / "wb.partial").exists()
    before = list(csv.reader(open(wb / "links_before.csv")))
    after = list(csv.reader(open(wb / "links_after.csv")))
    assert [r[:2] for r in before[1:]] == [r[:2] for r in after[1:]] and len(before) == 4
    assert {r[2] for r in before[1:]} == {"application/pdf"} and {r[2] for r in after[1:]} == {"text/html"}
    # the undo file run on a table in the committed state puts the original media types back, and only on those rows
    lite = sqlite3.connect(":memory:")
    lite.execute("CREATE TABLE opencivicdata_billversionlink (id text, media_type text, url text, version_id text)")
    for r in db.rows:
        lite.execute("INSERT INTO opencivicdata_billversionlink VALUES (?,?,?,?)", (r["id"], r["media_type"], r["url"], r["version_id"]))
    assert "AND version_id = 'v1'" in (wb / "undo.sql").read_text()
    lite.executescript((wb / "undo.sql").read_text())
    got = {i: m for i, m in lite.execute("SELECT id, media_type FROM opencivicdata_billversionlink")}
    assert got == {r["id"]: ("text/html" if r["id"] == "l92" else "application/pdf") for r in db.rows}


def test_no_network_module_is_imported_by_the_tool():
    src = open(os.path.join(HERE, "relabel-nh-amend-links.py")).read()
    assert "import requests" not in src and "urllib" not in src and "http_get" not in src


def test_a_link_that_already_has_a_stored_document_aborts_before_any_write(monkeypatch, capsys, tmp_path):
    db = fresh()
    db.rows[0]["has_document"] = True
    code, out = run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    assert code != 0 and "already have a stored document" in out and db.committed == 0


def test_the_versions_are_locked_with_the_links(monkeypatch, capsys, tmp_path):
    db = fresh()
    run(db, *commit_args(tmp_path, 3), monkeypatch=monkeypatch, capsys=capsys)
    sqls = [s for s, _ in db.statements]
    assert tool.LOCK_VERSIONS_SQL in sqls and sqls.index(tool.LOCK_VERSIONS_SQL) < sqls.index(tool.OTHERS_SQL)
