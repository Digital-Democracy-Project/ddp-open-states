"""OPEN-1734: insert-nh-docket-versions.py. Version rows for New Hampshire 2026 bills with none, from saved docket pages,
read with the scraper's own parser. No database and no network: the connection is an in-memory stand-in that records every
statement; the pages are the five real saved docket pages of openstates-scrapers #644 (test_fixtures/nh_docket). The
scraper checkout comes from NH_SCRAPERS_DIR, else the nested openstates-scrapers (tests skip when neither has the fix)."""
import csv
import importlib.util
import json
import os
import shutil
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRAPERS = os.environ.get("NH_SCRAPERS_DIR", os.path.join(HERE, "openstates-scrapers"))
_bills = os.path.join(SCRAPERS, "scrapers", "nh", "bills.py")
if not os.path.exists(_bills) or "docket-table" not in open(_bills).read():
    pytest.skip("needs an openstates-scrapers checkout with #644 (NH_SCRAPERS_DIR)", allow_module_level=True)
pytest.importorskip("openstates.scrape")

_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

FIX = os.path.join(HERE, "test_fixtures", "nh_docket")
NH = "ocd-jurisdiction/country:us/state:nh/government"  # literal on purpose: not read back from the tool
# file, LSR, identifier
PAGES = [
    ("live_HB561_lsr0001.html", "0001", "HB 561"),
    ("live_HB54_lsr0010.html", "0010", "HB 54"),
    ("live_SB134_lsr1122.html", "1122", "SB 134"),
    ("live_HB1592_lsr2925.html", "2925", "HB 1592"),
]


def docket(lsr, sy="2026"):
    return f"https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr={lsr}&sy={sy}&sortoption=&txtsessionyear={sy}"


class FakeDb:
    """Tables as dicts; a write is held until commit and dropped by rollback."""

    def __init__(self, bills, versions=()):
        self.bills = bills  # id -> dict(identifier, lsr, session, updated_at)
        self.versions = {v[0]: v for v in versions}  # id -> (id, note, bill_id)
        self.links = {}
        self.statements = []
        self.committed = 0
        self.insert_rowcount = 1
        self.fail_on_insert = None  # an exception raised by the first version insert (a database error)
        self.before_lock = None  # a callable run just before the lock statement (a concurrent writer)
        self._v, self._l, self._ts = {}, {}, {}

    def connect(self, *a, **kw):
        self.conn = FakeConn(self)
        return self.conn


class FakeConn:
    def __init__(self, db):
        self.db = db

    def get_dsn_parameters(self):
        return {"host": "h", "dbname": "openstates"}

    def set_session(self, readonly=False, isolation_level=None):
        self.readonly, self.isolation = readonly, isolation_level

    def cursor(self, cursor_factory=None):
        return FakeCursor(self.db)

    def commit(self):
        db = self.db
        db.versions.update(db._v)
        db.links.update(db._l)
        for i, ts in db._ts.items():
            db.bills[i]["updated_at"] = ts
        db.committed += 1
        db._v, db._l, db._ts = {}, {}, {}

    def rollback(self):
        self.db._v, self.db._l, self.db._ts = {}, {}, {}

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

    def _count(self, bill_id):
        return sum(1 for v in {**self.db.versions, **self.db._v}.values() if v[2] == bill_id)

    def execute(self, sql, params=()):
        db = self.db
        db.statements.append((sql, params))
        t = tool
        if sql == t.BILLS_SQL:
            jur, session = params
            assert jur == NH, "only New Hampshire may be read"
            self.rows = [dict(id=i, identifier=b["identifier"], lsr=b["lsr"], versions=self._count(i))
                         for i, b in db.bills.items() if b["session"] == session]
        elif sql == t.LOCK_SQL:
            if db.before_lock:
                db.before_lock()
            self.rows = [(i,) for i in params[0]]  # the lock returns every bill, whatever its versions
        elif sql == t.RECHECK_SQL:
            self.rows = [(i,) for i in params[0] if self._count(i) == 0]
        elif sql == t.OLD_TS_SQL:
            self.rows = [(i, db.bills[i]["updated_at"]) for i in params[0]]
        elif sql == t.INSERT_VERSION_SQL:
            vid, note, bill_id = params
            if db.fail_on_insert:
                raise db.fail_on_insert
            self.rowcount = db.insert_rowcount
            if self.rowcount:
                db._v[vid] = (vid, note, bill_id)
        elif sql == t.INSERT_LINK_SQL:
            lid, media, url, vid = params
            self.rowcount = db.insert_rowcount
            if self.rowcount:
                db._l[lid] = (lid, media, url, vid)
        elif sql == t.COUNT_SQL:
            self.rows = [(sum(self._count(i) for i in params[0]),)]
        elif sql == t.BUMP_SQL:
            self.rowcount = len(params[0])
            db._ts.update({i: "BUMPED" for i in params[0]})
        else:
            raise AssertionError(f"unexpected statement: {sql}")


def make_pages(tmp_path, files=PAGES, extra=()):
    d = tmp_path / "pages"
    d.mkdir()
    entries = []
    for name, lsr, _ in files:
        shutil.copy(os.path.join(FIX, name), d / name)
        entries.append({"file": name, "url": docket(lsr), "status": 200})
    entries.extend(extra)
    (d / "summary.json").write_text(json.dumps({"pages": entries}))
    return str(d)


def make_db(files=PAGES, session="2026", with_versions=()):
    bills = {f"ocd-bill/{i}": dict(identifier=ident, lsr=lsr, session=session, updated_at="2026-12-10")
             for i, (_, lsr, ident) in enumerate(files)}
    versions = []
    for ident in with_versions:
        bid = next(i for i, b in bills.items() if b["identifier"] == ident)
        versions.append(("old-v", "Introduced", bid))
    return FakeDb(bills, versions)


def run(db, pages, *extra, monkeypatch, commit=False, capsys=None):
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    argv = ["--state", "NH", "--pages", pages, "--scrapers", SCRAPERS, *extra]
    if commit:
        argv.append("--commit")
    tool.main(argv)
    return capsys.readouterr().out


def commit_args(tmp_path, bills, versions, links, cap=99, name="wayback"):
    return ["--max-bills", str(cap), "--expect-bills", str(bills), "--expect-versions", str(versions),
            "--expect-links", str(links), "--confirm-db", "openstates", "--list", str(tmp_path / name)]


# HB 561: Introduced (2 links). HB 54: Introduced + Ought to Pass (4). SB 134: Introduced, Amendment, Ought to Pass with
# Amendment (the 4 links join one version), Amendment: 8 links. HB 1592: Introduced (2). 8 versions, 16 links in all.
def parsed(name, lsr):
    cls = tool.load_scraper(SCRAPERS)
    return tool.parse_versions(cls, lsr, "2026", open(os.path.join(FIX, name), "rb").read())


def test_parser_reads_the_real_saved_pages_with_the_scrapers_own_rule():
    hb54 = parsed("live_HB54_lsr0010.html", "0010")
    assert [n for n, _ in hb54] == ["Introduced", "Ought to Pass"]
    assert [m for _, links in hb54 for _, m in links] == ["text/html", "application/pdf"] * 2
    sb134 = parsed("live_SB134_lsr1122.html", "1122")
    assert [n for n, _ in sb134] == ["Introduced", "Amendment: # 2025-0401s", "Ought to Pass with Amendment",
                                     "Amendment: # 2025-3093h"]
    assert len(sb134[2][1]) == 4 and len(sb134[1][1]) == 1
    assert len(parsed("live_HB561_lsr0001.html", "0001")) == 1


def test_dry_run_prints_a_line_per_bill_and_the_total_and_writes_nothing(tmp_path, monkeypatch, capsys):
    db = make_db()
    out = run(db, make_pages(tmp_path), monkeypatch=monkeypatch, capsys=capsys)
    assert "NH 2026 HB 54 (LSR 0010): would insert 2 versions with 4 links" in out
    assert "NH 2026 HB 561 (LSR 0001): would insert 1 versions with 2 links" in out
    assert ("would insert 8 versions with 16 links for 4 bills; 0 bills with no link; 0 pages not read; "
            "0 bills skipped (already have versions)") in out
    assert "read-back: SELECT count(*)" in out
    assert db.versions == {} and db.committed == 0
    assert all(s.lstrip().upper().startswith("SELECT") for s, _ in db.statements)


def test_commit_inserts_versions_and_links_in_the_importers_shape(tmp_path, monkeypatch, capsys):
    db = make_db()
    out = run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted 8 versions with 16 links for 4 bills" in out
    assert len(db.versions) == 8 and len(db.links) == 16
    assert {v[2] for v in db.versions.values()} == set(db.bills)
    for sql, params in db.statements:
        if sql == tool.INSERT_VERSION_SQL:
            assert "'', '', '{}'" in sql  # date '', classification '', extras {} as every stored NH version
    assert all(u.startswith("https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx") for _, _, u, _ in db.links.values())
    hb54 = next(i for i, b in db.bills.items() if b["identifier"] == "HB 54")
    notes = sorted(v[1] for v in db.versions.values() if v[2] == hb54)
    assert notes == ["Introduced", "Ought to Pass"]
    assert db.bills[hb54]["updated_at"] == "2026-12-10"  # no bump unless asked
    assert db.conn.isolation == "READ COMMITTED"


def test_commit_never_deletes_or_updates_anything(tmp_path, monkeypatch, capsys):
    db = make_db()
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    verbs = {s.lstrip().split()[0].upper() for s, _ in db.statements}
    assert verbs <= {"SELECT", "INSERT"}, verbs


def test_bump_flag_updates_only_updated_at_of_the_bills_that_got_versions(tmp_path, monkeypatch, capsys):
    db = make_db()
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), "--bump-updated-at", monkeypatch=monkeypatch,
        commit=True, capsys=capsys)
    assert {b["updated_at"] for b in db.bills.values()} == {"BUMPED"}
    assert [s for s, _ in db.statements if s.lstrip().upper().startswith("UPDATE")] == [tool.BUMP_SQL]


def test_a_bill_that_already_has_versions_is_skipped_and_a_second_run_inserts_nothing(tmp_path, monkeypatch, capsys):
    db = make_db(with_versions=("HB 54",))
    pages = make_pages(tmp_path)
    out = run(db, pages, *commit_args(tmp_path, 3, 6, 12), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "HB 54 (LSR 0010): skipped, already has versions" in out
    assert "1 bills skipped (already have versions)" in out
    before = dict(db.versions)
    assert "old-v" in db.versions and db.versions["old-v"] == ("old-v", "Introduced", db.versions["old-v"][2])
    # second run: every bill now has versions
    with pytest.raises(SystemExit, match="nothing to insert"):
        run(db, pages, *commit_args(tmp_path, 0, 0, 0, name="second"), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.versions == before


def test_only_the_named_session_is_read_nine_lsrs_are_shared_with_other_sessions(tmp_path, monkeypatch, capsys):
    db = make_db()
    other = {f"other-{i}": dict(identifier="HB 999", lsr=lsr, session="2025", updated_at="x")
             for i, (_, lsr, _) in enumerate(PAGES)}
    db.bills.update(other)
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert not any(v[2].startswith("other-") for v in db.versions.values())


def test_two_bills_with_one_lsr_in_the_session_abort(tmp_path, monkeypatch, capsys):
    db = make_db()
    db.bills["dup"] = dict(identifier="SB 9", lsr="0010", session="2026", updated_at="x")
    with pytest.raises(SystemExit, match="more than one 2026 bill for LSR"):
        run(db, make_pages(tmp_path), monkeypatch=monkeypatch, capsys=capsys)


def test_state_must_be_nh():
    with pytest.raises(SystemExit):
        tool.main(["--state", "UT", "--pages", "x"])


def test_commit_needs_the_cap_the_counts_the_database_name_and_a_new_way_back_directory(tmp_path, monkeypatch, capsys):
    db = make_db()
    pages = make_pages(tmp_path)
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    with pytest.raises(SystemExit):  # no cap
        tool.main(["--state", "NH", "--pages", pages, "--scrapers", SCRAPERS, "--commit", "--expect-bills", "4",
                   "--expect-versions", "8", "--expect-links", "16", "--confirm-db", "openstates",
                   "--list", str(tmp_path / "w")])
    assert db.committed == 0 and db.statements == []


def test_the_cap_limits_how_many_bills_are_written_first_by_lsr(tmp_path, monkeypatch, capsys):
    db = make_db()
    out = run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3, 6, cap=2), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted 3 versions with 6 links for 2 bills" in out
    written = {db.bills[v[2]]["lsr"] for v in db.versions.values()}
    assert written == {"0001", "0010"}


def test_a_count_that_differs_from_the_expected_aborts_with_nothing_written(tmp_path, monkeypatch, capsys):
    for n, args in enumerate(((5, 8, 16), (4, 9, 16), (4, 8, 17))):
        db = make_db()
        sub = tmp_path / f"case{n}"
        sub.mkdir()
        with pytest.raises(SystemExit, match="aborted, nothing written"):
            run(db, make_pages(sub), *commit_args(sub, *args), monkeypatch=monkeypatch, commit=True, capsys=capsys)
        assert db.versions == {} and db.committed == 0


def test_wrong_database_name_aborts(tmp_path, monkeypatch, capsys):
    db = make_db()
    args = commit_args(tmp_path, 4, 8, 16)
    args[args.index("openstates")] = "somethingelse"
    with pytest.raises(SystemExit, match="--confirm-db"):
        run(db, make_pages(tmp_path), *args, monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_a_bill_that_gains_a_version_after_the_plan_aborts_the_whole_run(tmp_path, monkeypatch, capsys):
    db = make_db()
    first = next(iter(db.bills))
    db.before_lock = lambda: db.versions.update({"racer": ("racer", "Introduced", first)})
    with pytest.raises(SystemExit, match="gained a version since the plan"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert set(db.versions) == {"racer"} and db.links == {} and db.committed == 0


def test_a_row_count_that_differs_from_the_plan_rolls_everything_back(tmp_path, monkeypatch, capsys):
    db = make_db()
    db.insert_rowcount = 0
    with pytest.raises(SystemExit, match="inserted 0 and 0"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.versions == {} and db.committed == 0


def test_way_back_files_list_every_inserted_id_and_take_their_name_only_after_the_commit(tmp_path, monkeypatch, capsys):
    db = make_db()
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), "--bump-updated-at", monkeypatch=monkeypatch,
        commit=True, capsys=capsys)
    wb = tmp_path / "wayback"
    assert not (tmp_path / "wayback.partial").exists()
    ids = {r["id"] for r in csv.DictReader(open(wb / "versions.csv"))}
    assert ids == set(db.versions)
    assert {r["id"] for r in csv.DictReader(open(wb / "links.csv"))} == set(db.links)
    assert {r["updated_at"] for r in csv.DictReader(open(wb / "bill_updated_at.csv"))} == {"2026-12-10"}
    sql = (wb / "undo.sql").read_text()
    assert sql.index("billversionlink") < sql.index("DELETE FROM opencivicdata_billversion WHERE")
    with pytest.raises(SystemExit):  # an existing way-back directory is never reused
        tool.main(["--state", "NH", "--pages", "x", "--list", str(wb)])


def test_refused_pages_are_reported_not_skipped_silently(tmp_path, monkeypatch, capsys):
    d = make_pages(tmp_path)
    shutil.copy(os.path.join(FIX, "live_HB54_lsr0010.html"), os.path.join(d, "dup.html"))
    (tmp_path / "pages" / "shell.html").write_text("<html><head></head></html>")
    (tmp_path / "pages" / "other.html").write_text("<html><head><title>x</title></head><body>search form</body></html>")
    summary = json.loads((tmp_path / "pages" / "summary.json").read_text())
    summary["pages"] += [
        {"file": "dup.html", "url": docket("0010"), "status": 200},  # same address twice
        {"file": "shell.html", "url": docket("0002"), "status": 200},
        {"file": "other.html", "url": docket("0003"), "status": 200},
        {"file": "dup.html", "url": docket("0004"), "status": 403},
        {"file": "dup.html", "url": docket("0005", "2025"), "status": 200},  # wrong year
        {"file": "dup.html", "url": docket("0006"), "status": 200, "redirected_to": docket("0007")},
        {"file": "../summary.json", "url": docket("0008"), "status": 200},
        {"file": "dup.html", "url": docket("7777"), "status": 200},  # an LSR no 2026 bill has
    ]
    (tmp_path / "pages" / "summary.json").write_text(json.dumps(summary))
    out = run(make_db(), d, monkeypatch=monkeypatch, capsys=capsys)
    for reason in ("the same address listed twice", "empty shell", "not a docket page (no docket table)", "status 403",
                   "expected 2026", "redirected to", "outside the pages directory", "no 2026 bill has LSR 7777"):
        assert reason in out, reason
    assert "7 pages not read" in out or "8 pages not read" in out


def test_a_page_with_no_text_link_is_listed_as_no_link(tmp_path, monkeypatch, capsys):
    d = make_pages(tmp_path)
    html = '<html><head><title>x</title></head><body><table class="docket-table"><tr><td>no links</td></tr></table></body></html>'
    (tmp_path / "pages" / "live_HB561_lsr0001.html").write_text(html)
    out = run(make_db(), d, monkeypatch=monkeypatch, capsys=capsys)
    assert "HB 561 (LSR 0001): no version link on the page" in out
    assert "1 bills with no link" in out


def test_the_parser_stand_in_refuses_any_address_but_the_pages_own():
    class Greedy:
        def docket_url(self, lsr, session):
            return docket(lsr, session)

        def scrape_versions_from_docket(self, bill, lsr, session):
            self.get("https://gc.nh.gov/somewhere/else.aspx")

    with pytest.raises(RuntimeError, match="saved pages only"):
        tool.parse_versions(Greedy, "0001", "2026", b"<html></html>")


def test_implausible_rows_stop_the_run_before_any_write():
    ok = [("Introduced", [("https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?sy=2026&v=HI&id=1", "text/html")])]
    tool.check_plausible("0001", ok, "2026")
    cases = [
        [("x" * 301, ok[0][1])],
        [("n", [("https://example.com/billText.aspx?sy=2026", "text/html")])],
        [("n", [("https://gc.nh.gov/a?sy=2026&" + "x" * 2000, "text/html")])],
        [("n", [("https://gc.nh.gov/a?sy=2026", "application/msword")])],
        [("n", [("https://gc.nh.gov/a?sy=2019", "text/html")])],
        [("n", ok[0][1])] * 21,
    ]
    for versions in cases:
        with pytest.raises(tool.Refused):
            tool.check_plausible("0001", versions, "2026")
    tool.check_plausible("0001", [("n", [("https://gc.nh.gov/a?sy=2025", "text/html")])], "2026")  # a carry-over's year


def test_a_scrapers_checkout_without_the_live_layout_fix_is_refused(tmp_path):
    old = tmp_path / "scrapers" / "nh"
    old.mkdir(parents=True)
    (old / "bills.py").write_text("xpath = \"//table[@id='Table1']\"")
    with pytest.raises(SystemExit, match="live docket layout"):
        tool.load_scraper(str(tmp_path))


def test_the_lock_and_the_no_version_re_check_are_two_statements_in_that_order(tmp_path, monkeypatch, capsys):
    # one statement ("... NOT EXISTS ... FOR UPDATE") does not re-check after a lock wait when only a child row was added
    assert "NOT EXISTS" not in tool.LOCK_SQL and "FOR UPDATE" in tool.LOCK_SQL
    assert "NOT EXISTS" in tool.RECHECK_SQL and "FOR UPDATE" not in tool.RECHECK_SQL
    db = make_db()
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    sqls = [s for s, _ in db.statements]
    assert sqls[sqls.index(tool.LOCK_SQL) + 1] == tool.RECHECK_SQL


def test_undo_sql_puts_updated_at_back_only_when_it_was_bumped(tmp_path, monkeypatch, capsys):
    db = make_db()
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), "--bump-updated-at", monkeypatch=monkeypatch,
        commit=True, capsys=capsys)
    sql = (tmp_path / "wayback" / "undo.sql").read_text()
    for bill_id in db.bills:
        assert f"UPDATE opencivicdata_bill SET updated_at = '2026-12-10' WHERE id = '{bill_id}';" in sql
    assert sql.index("DELETE FROM opencivicdata_billversion WHERE") < sql.index("UPDATE opencivicdata_bill")
    db2 = make_db()
    sub = tmp_path / "plain"
    sub.mkdir()
    run(db2, make_pages(sub), *commit_args(sub, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "UPDATE" not in (sub / "wayback" / "undo.sql").read_text()


def test_inserted_lines_print_only_after_the_expect_checks_and_the_commit_pass(tmp_path, monkeypatch, capsys):
    db = make_db()
    with pytest.raises(SystemExit, match="aborted, nothing written"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 9, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted" not in capsys.readouterr().out
    sub = tmp_path / "race"
    sub.mkdir()
    db = make_db()
    first = next(iter(db.bills))
    db.before_lock = lambda: db.versions.update({"racer": ("racer", "Introduced", first)})
    with pytest.raises(SystemExit, match="gained a version"):
        run(db, make_pages(sub), *commit_args(sub, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted" not in capsys.readouterr().out


def test_a_database_error_is_one_clear_line_and_nothing_is_written(tmp_path, monkeypatch, capsys):
    db = make_db()
    db.fail_on_insert = tool.psycopg2.errors.CheckViolation("new row violates check constraint")
    with pytest.raises(SystemExit) as exc:
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert str(exc.value.code) == "database error: new row violates check constraint; rolled back, nothing written"
    assert db.versions == {} and db.committed == 0 and not (tmp_path / "wayback").exists()


def test_a_failure_during_commit_says_the_outcome_is_unknown_not_nothing_written(tmp_path, monkeypatch, capsys):
    db = make_db()
    monkeypatch.setattr(FakeConn, "commit", lambda self: (_ for _ in ()).throw(tool.psycopg2.OperationalError("server closed")))
    with pytest.raises(SystemExit) as exc:
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    msg = str(exc.value.code)
    assert "outcome is UNKNOWN" in msg and "before any retry" in msg and "nothing written" not in msg
    assert (tmp_path / "wayback.partial").exists()


# OPEN-1734: the probe's tarballs hold no summary.json; the pages are told apart by their file names.
def probe_name(lsr, sy="2026"):
    return f"page_bill-status-legacy-bs2016-bill-docket-aspx-lsr-{lsr}-sy-{sy}-sortoption-txtsessionyear-{sy}.html"


def make_probe_pages(tmp_path, files=PAGES, nested=True, name="extracted"):
    root = tmp_path / name
    d = root / "_probe" / "nh" / "bill-pages" if nested else root
    d.mkdir(parents=True)
    for fixture, lsr, _ in files:
        shutil.copy(os.path.join(FIX, fixture), d / probe_name(lsr))
    (root / "bill_0f3e.json").write_text("{}")  # the tarball's own bill object: never read as a page
    return str(root if nested else d)


@pytest.mark.parametrize("nested", [True, False])
def test_probe_named_pages_work_without_a_summary_in_the_extracted_folder_or_the_bill_pages_folder(
        tmp_path, monkeypatch, capsys, nested):
    db = make_db()
    out = run(db, make_probe_pages(tmp_path, nested=nested), monkeypatch=monkeypatch, capsys=capsys)
    assert "NH 2026 HB 54 (LSR 0010): would insert 2 versions with 4 links" in out
    assert ("would insert 8 versions with 16 links for 4 bills; 0 bills with no link; 0 pages not read; "
            "0 bills skipped (already have versions)") in out
    assert db.versions == {} and db.committed == 0


def test_probe_named_pages_commit_the_same_rows_as_the_summary_route(tmp_path, monkeypatch, capsys):
    by_summary, by_name = make_db(), make_db()
    run(by_summary, make_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16, name="wb1"), monkeypatch=monkeypatch,
        commit=True, capsys=capsys)
    run(by_name, make_probe_pages(tmp_path), *commit_args(tmp_path, 4, 8, 16, name="wb2"), monkeypatch=monkeypatch,
        commit=True, capsys=capsys)
    shape = lambda db: sorted((v[1], db.bills[v[2]]["identifier"]) for v in db.versions.values())  # noqa: E731
    assert shape(by_name) == shape(by_summary) and len(by_name.links) == len(by_summary.links) == 16
    urls = lambda db: {ln[2] for ln in db.links.values()}  # noqa: E731
    assert urls(by_name) == urls(by_summary)  # the rebuilt address changes no link


def test_a_probe_named_page_that_names_another_bill_than_the_lsr_is_refused_not_guessed(tmp_path, monkeypatch, capsys):
    db = make_db()
    # the file says LSR 0010, the page says HB54
    next(b for b in db.bills.values() if b["lsr"] == "0010")["identifier"] = "HB 99"
    out = run(db, make_probe_pages(tmp_path), *commit_args(tmp_path, 3, 6, 12), monkeypatch=monkeypatch, commit=True,
              capsys=capsys)
    assert "the page is for 'HB54', the bill with LSR 0010 is 'HB 99'" in out and "1 pages not read" in out
    assert not any(v[2] == next(i for i, b in db.bills.items() if b["lsr"] == "0010") for v in db.versions.values())


def test_a_probe_named_page_that_does_not_say_which_bill_it_is_for_is_refused(tmp_path, monkeypatch, capsys):
    d = make_probe_pages(tmp_path, files=PAGES[:2])
    path = os.path.join(d, "_probe", "nh", "bill-pages", probe_name("0001"))
    text = open(path, encoding="utf-8").read()
    open(path, "w", encoding="utf-8").write(text.replace("Official Docket of", "Docket of"))
    out = run(make_db(PAGES[:2]), d, monkeypatch=monkeypatch, capsys=capsys)
    assert "the page is for None, the bill with LSR 0001 is 'HB 561'" in out
    assert "would insert 2 versions with 4 links for 1 bills" in out


def test_probe_folder_files_that_are_not_the_probes_docket_pages_are_reported_not_read(tmp_path, monkeypatch, capsys):
    d = make_probe_pages(tmp_path, files=PAGES[:2])
    folder = os.path.join(d, "_probe", "nh", "bill-pages")
    src = os.path.join(FIX, "live_HB54_lsr0010.html")
    shutil.copy(src, os.path.join(folder, "page_other.html"))  # a name that is not the probe's
    shutil.copy(src, os.path.join(folder, probe_name("0010", "2025")))  # last year's
    out = run(make_db(PAGES[:2]), d, monkeypatch=monkeypatch, capsys=capsys)
    assert "page_other.html" in out and "expected 2026" in out and "2 pages not read" in out
    assert "would insert 3 versions with 6 links for 2 bills" in out


def test_sponsors_mode_still_needs_a_summary_because_the_status_address_names_the_bill(tmp_path):
    with pytest.raises(SystemExit, match="sponsors mode needs a summary.json"):
        tool.read_pages(make_probe_pages(tmp_path, nested=False), "2026", "sponsors")


def _forget_the_nh_modules(monkeypatch):
    for name in ("nh", "nh.bills", "nh.events", "nh.legacyBills", "nh.actions"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    monkeypatch.setattr(sys, "path", list(sys.path))


def test_without_feedparser_the_parser_still_loads_and_anything_that_uses_feedparser_fails_loudly(monkeypatch):
    _forget_the_nh_modules(monkeypatch)
    monkeypatch.setitem(sys.modules, "feedparser", None)  # "not installed"
    cls = tool.load_scraper(SCRAPERS)
    html = open(os.path.join(FIX, "live_HB54_lsr0010.html"), "rb").read()
    assert [n for n, _ in tool.parse_versions(cls, "0010", "2026", html)] == ["Introduced", "Ought to Pass"]
    with pytest.raises(ImportError, match="feedparser is not installed"):
        sys.modules["feedparser"].parse(b"")


def test_another_missing_module_is_named_in_the_refusal(monkeypatch):
    _forget_the_nh_modules(monkeypatch)
    monkeypatch.setitem(sys.modules, "pytz", None)
    with pytest.raises(SystemExit, match="needs the Python module 'pytz'"):
        tool.load_scraper(SCRAPERS)


def test_a_checkout_whose_scraper_class_lacks_the_docket_parser_is_refused_after_the_import(tmp_path, monkeypatch):
    nh = tmp_path / "scrapers" / "nh"
    nh.mkdir(parents=True)
    (nh / "__init__.py").write_text("")
    (nh / "bills.py").write_text("# docket-table\nclass NHBillScraper:\n    def docket_url(self, lsr, session):\n"
                                 "        return ''\n")
    _forget_the_nh_modules(monkeypatch)
    with pytest.raises(SystemExit, match="has no scrape_versions_from_docket"):
        tool.load_scraper(str(tmp_path))


def test_the_owner_match_is_on_the_whole_bill_number_not_a_prefix_and_ignores_case_and_spacing(tmp_path, monkeypatch, capsys):
    d = make_probe_pages(tmp_path, files=PAGES[1:2])  # the page says HB54
    for ident, ok in (("HB 5", False), ("HB 540", False), ("SB 54", False), ("hb 54", True)):
        db = make_db(PAGES[1:2])
        next(iter(db.bills.values()))["identifier"] = ident
        out = run(db, d, monkeypatch=monkeypatch, capsys=capsys)
        assert ("would insert 2 versions" in out) == ok, ident


def test_a_probe_named_page_whose_two_year_numbers_differ_is_refused(tmp_path, monkeypatch, capsys):
    d = make_probe_pages(tmp_path, files=PAGES[:1])
    folder = os.path.join(d, "_probe", "nh", "bill-pages")
    os.rename(os.path.join(folder, probe_name("0001")), os.path.join(folder, probe_name("0001").replace(
        "txtsessionyear-2026", "txtsessionyear-2025")))
    out = run(make_db(PAGES[:1]), d, monkeypatch=monkeypatch, capsys=capsys)
    assert "expected 2026" in out and "1 pages not read" in out
