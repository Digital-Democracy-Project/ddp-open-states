"""OPEN-1774: insert-nh-widen-links.py. The new billText link goes FIRST on the latest version of a New Hampshire 2026 bill, the
old pdf.aspx link kept, version link rows only. No database and no network: the connection is an in-memory stand-in that keeps a
version's links in physical order and records every statement, the docket pages are the five real saved pages of
test_fixtures/nh_open1774 (served by a stand-in for the tool's one network function). The scraper checkout comes from
NH_SCRAPERS_DIR, else the nested openstates-scrapers (tests skip when neither has #703 and #706)."""
import copy
import importlib.util
import os

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRAPERS = os.environ.get("NH_SCRAPERS_DIR", os.path.join(HERE, "openstates-scrapers"))
_bills = os.path.join(SCRAPERS, "scrapers", "nh", "bills.py")
if not os.path.exists(_bills) or "def latest_billtext_pdf_url" not in open(_bills).read():
    pytest.skip("needs an openstates-scrapers checkout with #703 and #706 (NH_SCRAPERS_DIR)", allow_module_level=True)
pytest.importorskip("openstates.scrape")
pytest.importorskip("openstates.utils.version_ordering")

_spec = importlib.util.spec_from_file_location("widen", os.path.join(HERE, "insert-nh-widen-links.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

FIX = os.path.join(HERE, "test_fixtures", "nh_open1774")
NH = "ocd-jurisdiction/country:us/state:nh/government"  # literal on purpose: not read back from the tool
BT = "https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx"
PDFASPX = "https://gc.nh.gov/bill_Status/pdf.aspx?id={}&q=billVersion"
OTHER = {"vote events": 403, "person votes": 124922, "bills": 1500, "actions": 9000, "documents": 3374}


def docket(lsr, sy="2026"):
    return f"https://gc.nh.gov/bill_status/legacy/bs2016/bill_docket.aspx?lsr={lsr}&sy={sy}&sortoption=&txtsessionyear={sy}"


def fixture(name):
    return open(os.path.join(FIX, name), "rb").read()


# identifier, lsr, [version notes], docket fixture (None: no request expected)
BILLS = [
    ("HB 1000", "2910", ["Introduced", "As Amended by the House"], "docket_HB1000_lsr2910.html"),
    ("HB 1003", "2285", ["Introduced", "Version adopted by both bodies", "CHAPTERED FINAL VERSION"], "docket_HB1003_lsr2285.html"),
    ("HB 1010", "2305", ["Introduced", "As Amended by the House", "As Amended by the Senate"], "docket_HB1010_lsr2305.html"),
    ("HB 1013", "2323", ["Introduced"], None),
    ("HB 111", "0070", ["Introduced", "As Amended by the House"], "docket_HB111_lsr0070.html"),
    ("HB 71", "0071", ["Introduced"], None),  # leading zero in the LSR, Introduced: no request
    ("SB 123", "0123", ["Introduced"], None),  # Senate: v=SI
    ("CACR 5", "0005", ["Introduced"], None),  # not H/S: the stored from_organization says upper -> v=SI
]
CHAMBERS = {"CACR 5": "upper"}


class FakeDb:
    """Version links in physical order per version; a write is staged until commit and dropped by rollback."""

    def __init__(self, bills=BILLS, session="2026", docket_only=(), no_source=()):
        self.bills = {}
        self.versions = []
        self.links = {}
        n = 0
        for ident, lsr, notes, _ in bills:
            bid = f"ocd-bill/{ident.replace(' ', '')}"
            self.bills[bid] = dict(identifier=ident, url=None if ident in no_source else docket(lsr, session))
            for note in notes:
                n += 1
                vid = f"v{n}"
                self.versions.append(dict(id=vid, bill_id=bid, note=note, date=""))
                self.links[vid] = [] if ident in docket_only else [("l%d" % n, "application/pdf", PDFASPX.format(20000 + n))]
        for ident in docket_only:  # a docket-fallback bill: html + pdf billText links, no dropdown link
            bid = f"ocd-bill/{ident.replace(' ', '')}"
            self.bills[bid] = dict(identifier=ident, url=docket("0999", session))
            vid = f"d-{ident}"
            self.versions.append(dict(id=vid, bill_id=bid, note="Introduced", date=""))
            self.links[vid] = [("dh", "text/html", BT + "?sy=2026&v=HI&id=9992026&txtFormat=html"),
                               ("dp", "application/pdf", BT + "?sy=2026&v=HI&id=9992026&txtFormat=pdf")]
        self.other = dict(OTHER)
        self.statements = []
        self.committed = 0
        self.referenced = 0
        self.drift_on_insert = None  # a callable run on the first insert (a stray write elsewhere)
        self.early = {}  # url -> how many of its inserts land BEFORE the row ahead of it (a free-space page picked earlier)
        self.tids = 0
        self.inserted = []
        self._work = None

    def connect(self, *a, **kw):
        return FakeConn(self)

    def state(self):
        return self._work if self._work is not None else self.links


class FakeConn:
    def __init__(self, db):
        self.db = db
        self.autocommit = False

    def get_dsn_parameters(self):
        return {"host": "h", "dbname": "openstates"}

    def set_session(self, readonly=False, isolation_level=None):
        pass

    def cursor(self, cursor_factory=None):
        return FakeCursor(self.db)

    def commit(self):
        db = self.db
        if db._work is not None:
            db.links = db._work
            db._work = None
        db.committed += 1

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

    def _all_links(self):
        return [ln for v in self.db.state().values() for ln in v]

    def execute(self, sql, params=None):
        db, t = self.db, tool
        db.statements.append((sql, params))
        if sql == t.BILLS_SQL:
            assert params[0] == NH, "only New Hampshire may be read"
            self.rows = [dict(id=i, identifier=b["identifier"], docket_url=b["url"], chamber=CHAMBERS.get(b["identifier"])) for i, b in db.bills.items()]
        elif sql == t.VERSIONS_SQL:
            self.rows = [dict(v) for v in db.versions]
        elif sql == t.LINKS_SQL:
            self.rows = [dict(version_id=vid, id=i, media_type=m, url=u) for vid, ls in db.state().items() for i, m, u in ls]
        elif sql == t.LINK_KINDS_SQL:
            ls = self._all_links()
            self.rows = [(sum(1 for _, m, u in ls if "pdf.aspx" in u), sum(1 for _, m, u in ls if "billText.aspx" in u and m == "application/pdf"))]
        elif sql in t.COUNT_SQL.values():
            name = next(k for k, v in t.COUNT_SQL.items() if v == sql)
            if name == "links":
                self.rows = [(len(self._all_links()),)]
            elif name == "versions":
                self.rows = [(len(db.versions),)]
            else:
                self.rows = [(db.other[name],)]
        elif sql == t.LOCK_SQL:
            self.rows = [(i,) for i in params[0]]
        elif sql in (t.CURRENT_LINKS_SQL, t.LOCK_LINKS_SQL, t.UNORDERED_LINKS_SQL):
            self.rows = [(vid, i, m, u) for vid in params[0] for i, m, u in db.state().get(vid, [])]
        elif sql == t.REFERENCED_SQL:
            self.rows = [(db.referenced,)]
        elif sql == t.DELETE_LINK_SQL:
            if db._work is None:
                db._work = copy.deepcopy(db.links)
            gone = set(params[0])
            self.rowcount = 0
            for vid, ls in db._work.items():
                keep = [x for x in ls if x[0] not in gone]
                self.rowcount += len(ls) - len(keep)
                db._work[vid] = keep
        elif sql == t.INSERT_LINK_SQL:
            lid, media, url, vid = params
            if db._work is None:
                db._work = copy.deepcopy(db.links)
            if db.drift_on_insert:
                db.drift_on_insert(db)
                db.drift_on_insert = None
            db._work[vid].append((lid, media, url))
            db.tids += 1
            db.inserted.append(url)
            early = db.early.get(url, 0) > 0
            if early:
                db.early[url] -= 1
            self.rows = [(f"(0,{db.tids})" if not early else "(0,0)",)]
            self.rowcount = 1
        else:
            raise AssertionError(f"unexpected statement: {sql}")


class Site:
    """The stand-in for the tool's one network function: docket pages by LSR, every address recorded."""

    def __init__(self, pages=None, status=None):
        self.pages = pages if pages is not None else {lsr: fixture(f) for _, lsr, _, f in BILLS if f}
        self.status = status or {}
        self.asked = []

    def __call__(self, url, **kwargs):
        self.asked.append(url)
        lsr = url.split("lsr=")[1].split("&")[0]
        code = self.status.get(lsr, 200)
        body = self.pages.get(lsr, b"<html><head><title>x</title></head><body></body></html>")
        return type("Resp", (), {"status_code": code, "content": body,
                                 "raise_for_status": lambda self_: (_ for _ in ()).throw(RuntimeError(f"HTTP {code}")) if code >= 400 else None})()


def run(db, site, *extra, monkeypatch, commit=False, capsys=None):
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    monkeypatch.setattr(tool, "http_get", site)
    argv = ["--state", "NH", "--scrapers", SCRAPERS, "--pace", "0", *extra]
    if commit:
        argv.append("--commit")
    tool.main(argv)
    return capsys.readouterr().out


def commit_args(tmp_path, n, cap=99, name="wayback"):
    return ["--max-bills", str(cap), "--expect-bills", str(n), "--expect-links", str(n), "--confirm-db", "openstates",
            "--list", str(tmp_path / name)]


def first_pdf(db, ident, note):
    bid = f"ocd-bill/{ident.replace(' ', '')}"
    vid = next(v["id"] for v in db.versions if v["bill_id"] == bid and v["note"] == note)
    return next(u for _, m, u in db.links[vid] if m == "application/pdf")


def links_of(db, ident, note):
    bid = f"ocd-bill/{ident.replace(' ', '')}"
    vid = next(v["id"] for v in db.versions if v["bill_id"] == bid and v["note"] == note)
    return [(m, u) for _, m, u in db.links[vid]]


EXPECT = {  # bill, latest note -> the address the scraper's rule gives (literals, not read from the tool)
    ("HB 1000", "As Amended by the House"): BT + "?sy=2026&v=SP&id=29102026&txtFormat=pdf",  # last code on the docket
    ("HB 1003", "CHAPTERED FINAL VERSION"): BT + "?sy=2026&v=SP&id=22852026&txtFormat=pdf",  # chaptered: the last code
    ("HB 1010", "As Amended by the Senate"): BT + "?sy=2026&v=SA&id=23052026&txtFormat=pdf",
    ("HB 1013", "Introduced"): BT + "?sy=2026&v=HI&id=23232026&txtFormat=pdf",  # House Introduced: HI, no request
    ("HB 111", "As Amended by the House"): BT + "?sy=2026&v=HA&id=702026&txtFormat=pdf",  # LSR 0070 -> id 702026
    ("HB 71", "Introduced"): BT + "?sy=2026&v=HI&id=712026&txtFormat=pdf",
    ("SB 123", "Introduced"): BT + "?sy=2026&v=SI&id=1232026&txtFormat=pdf",  # Senate Introduced: SI
    ("CACR 5", "Introduced"): BT + "?sy=2026&v=SI&id=52026&txtFormat=pdf",
}


def test_trial_prints_the_counts_and_writes_nothing(monkeypatch, capsys):
    db = FakeDb()
    before = (copy.deepcopy(db.links), db.committed)
    site = Site()
    out = run(db, site, monkeypatch=monkeypatch, capsys=capsys)
    assert "would add 8 links (4 Introduced + 4 from the docket)" in out
    assert "bills examined 8" in out and "Trial: nothing written." in out
    assert (db.links, db.committed) == before
    assert not any(s.startswith(("DELETE", "INSERT")) for s, _ in db.statements)


def test_every_new_link_is_the_scrapers_address_and_first_with_the_old_ones_kept(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    old = {k: links_of(db, *k) for k in EXPECT}
    out = run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted 8 links" in out
    for (ident, note), url in EXPECT.items():
        assert first_pdf(db, ident, note) == url, (ident, note)
        now = links_of(db, ident, note)
        assert now[0] == ("application/pdf", url)
        assert now[1:] == old[(ident, note)], "the old links keep their address, media type and order"
    assert "pdf.aspx links 14 -> 14" in out


def test_an_introduced_bill_never_fetches_a_docket_and_other_bills_fetch_one_each(monkeypatch, capsys):
    db, site = FakeDb(), Site()
    run(db, site, monkeypatch=monkeypatch, capsys=capsys)
    assert sorted(site.asked) == sorted(docket(l) for l in ("2910", "2285", "2305", "0070"))
    assert len(site.asked) == 4  # HB 1013, HB 71, SB 123, CACR 5 are Introduced: none


def test_a_leading_zero_lsr_loses_its_zeros_in_the_id(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "&id=702026&" in first_pdf(db, "HB 111", "As Amended by the House")
    assert "id=0070" not in first_pdf(db, "HB 111", "As Amended by the House")


def test_a_second_run_adds_nothing(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    snapshot = copy.deepcopy(db.links)
    out = run(db, Site(), monkeypatch=monkeypatch, capsys=capsys)
    assert "would add 0 links" in out and "already_has 8" in out
    assert db.links == snapshot


def test_only_version_link_rows_are_written_and_every_other_count_is_equal(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    writes = {s for s, _ in db.statements if s.lstrip().upper().startswith(("DELETE", "INSERT", "UPDATE"))}
    assert writes == {tool.DELETE_LINK_SQL, tool.INSERT_LINK_SQL}
    assert db.other == OTHER and len(db.versions) == 14  # untouched stand-in tables; the version rows are not written


def test_a_row_that_lands_before_the_one_ahead_of_it_is_inserted_again_in_order(tmp_path, monkeypatch, capsys):
    # OPEN-1774 follow-up: Postgres can put a later row on an earlier page (free room left by earlier runs); the old link of
    # HB 1000's latest version lands "before" the new link once: the version is re-inserted and reads back new first
    db = FakeDb()
    old_url = PDFASPX.format(20002)
    db.early = {old_url: 1}
    old = links_of(db, "HB 1000", "As Amended by the House")
    out = run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert "inserted 8 links" in out
    assert db.inserted.count(old_url) == 2 and len(db.inserted) == 16 + 2  # one version inserted twice: new link + old link again
    now = links_of(db, "HB 1000", "As Amended by the House")
    assert now[0] == ("application/pdf", EXPECT[("HB 1000", "As Amended by the House")]) and now[1:] == old
    assert len(now) == 2, "the first, misplaced attempt left no row behind"


def test_a_version_that_never_lands_in_order_aborts_with_nothing_written(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    db.early = {PDFASPX.format(20002): 10 ** 6}
    with pytest.raises(SystemExit, match=r"nothing written: HB 1000's version: the link rows would not land in order in 50 tries"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and not (tmp_path / "wayback").exists()
    assert all(len(ls) == 1 for ls in db.links.values())


def test_a_changed_vote_count_aborts_and_rolls_back(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    db.drift_on_insert = lambda d: d.other.update({"vote events": 402})
    with pytest.raises(SystemExit, match="vote events: 403 -> 402"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and len(db._work or {}) == 0
    assert all(len(ls) == 1 for ls in db.links.values())


def test_a_changed_document_count_aborts(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    db.drift_on_insert = lambda d: d.other.update({"documents": 3375})
    with pytest.raises(SystemExit, match="documents: 3374 -> 3375"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_a_403_stops_the_run_with_nothing_written(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    site = Site(status={"2285": 403})
    with pytest.raises(SystemExit, match="STOPPED, nothing written: 403"):
        run(db, site, *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and not any(s.lstrip().startswith(("DELETE", "INSERT")) for s, _ in db.statements)
    assert docket("0070") not in site.asked  # no request after the block (the bills are read in identifier order)


def test_a_429_also_stops(monkeypatch, capsys):
    with pytest.raises(SystemExit, match="429"):
        run(FakeDb(), Site(status={"2910": 429}), monkeypatch=monkeypatch, capsys=capsys)


def test_a_docket_without_codes_or_that_fails_is_skipped_with_a_warning(monkeypatch, capsys):
    db = FakeDb()
    site = Site(pages={}, status={"2285": 500})  # 2910, 2305, 0070: a page with no billText link; 2285: HTTP 500
    out = run(db, site, monkeypatch=monkeypatch, capsys=capsys)
    assert "would add 4 links (4 Introduced + 0 from the docket)" in out
    assert out.count("WARNING skipped:") == 4 and "docket_failed_or_no_code 4" in out
    assert "HB 1003 (LSR 2285)" in out


def test_a_bill_with_only_docket_links_is_skipped_and_counted(monkeypatch, capsys):
    db = FakeDb(bills=BILLS[:4], docket_only=("HB 999",))
    out = run(db, Site(), monkeypatch=monkeypatch, capsys=capsys)
    assert "docket_only 1" in out and "bills examined 4" in out


def test_a_bill_without_a_docket_source_is_skipped(monkeypatch, capsys):
    out = run(FakeDb(no_source=("HB 1013",)), Site(), monkeypatch=monkeypatch, capsys=capsys)
    assert "no_docket_source 1" in out and "bills examined 7" in out


def test_commit_needs_the_cap_the_counts_the_database_name_and_a_new_way_back_directory(tmp_path, monkeypatch, capsys):
    with pytest.raises(SystemExit):
        run(FakeDb(), Site(), "--expect-bills", "8", "--expect-links", "8", "--confirm-db", "openstates",
            "--list", str(tmp_path / "w"), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    (tmp_path / "taken").mkdir()
    with pytest.raises(SystemExit):
        run(FakeDb(), Site(), *commit_args(tmp_path, 7, name="taken"), monkeypatch=monkeypatch, commit=True, capsys=capsys)


def test_a_count_that_differs_from_the_expected_aborts(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    with pytest.raises(SystemExit, match="aborted, nothing written: 8 links to add"):
        run(db, Site(), *commit_args(tmp_path, 9), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_the_way_back_puts_the_original_rows_back(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    original = copy.deepcopy(db.links)
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    wb = tmp_path / "wayback"
    assert sorted(os.listdir(wb)) == ["links_added.csv", "links_before.csv", "undo.sql"]
    undo = (wb / "undo.sql").read_text()
    touched = {vid for vid, ls in db.links.items() if any(u.startswith(BT) for _, _, u in ls)}
    assert len(touched) == 8
    for vid in touched:
        for lid, media, url in original[vid]:
            assert f"('{lid}', '{media}', '{url}', '{vid}')" in undo


def test_a_link_changed_since_the_plan_aborts(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    real = tool.plan

    def planned(*a, **kw):
        p = real(*a, **kw)
        db.links[p["chosen"][0]["version"]["id"]].append(("late", "text/html", "https://x/late"))
        return p

    monkeypatch.setattr(tool, "plan", planned)
    with pytest.raises(SystemExit, match="changed since the plan"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_a_link_row_that_something_references_aborts(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    db.referenced = 1
    with pytest.raises(SystemExit, match="referenced by opencivicdata_searchablebill"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_the_cap_limits_the_bills_examined(monkeypatch, capsys):
    out = run(FakeDb(), Site(), "--max-bills", "2", monkeypatch=monkeypatch, capsys=capsys)
    assert "bills examined 2" in out


def test_a_version_that_does_not_read_back_new_link_first_is_refused(tmp_path, monkeypatch, capsys):
    """The read-back guard: a new row that is not the first pdf when read back in physical order aborts the run."""
    db = FakeDb()
    real = FakeCursor.execute
    held = []

    def execute(self, sql, params=None):
        if sql == tool.INSERT_LINK_SQL and params[2].startswith(BT):  # the new row is held back ...
            held.append(params)
            self.rowcount = 1
            self.rows = [("(0,0)",)]  # reported as placed first; the read-back is what is under test
            return None
        if sql == tool.CURRENT_LINKS_SQL and held and len(held) == 8:  # ... and lands behind the old ones
            for lid, media, url, vid in held:
                self.db._work[vid].append((lid, media, url))
            held.clear()
        return real(self, sql, params)

    monkeypatch.setattr(FakeCursor, "execute", execute)
    with pytest.raises(SystemExit, match="did not read back as new link first"):
        run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_undo_sql_round_trips_to_the_original_rows_and_ids(tmp_path, monkeypatch, capsys):
    """Apply the way-back to a copy of the written table (sqlite runs the same plain DELETE/INSERT) and compare with the original."""
    import sqlite3

    db = FakeDb()
    original = copy.deepcopy(db.links)
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    con = sqlite3.connect(":memory:")
    con.execute("create table opencivicdata_billversionlink (id text primary key, media_type text, url text, version_id text)")
    con.executemany("insert into opencivicdata_billversionlink values (?, ?, ?, ?)",
                    [(i, m, u, vid) for vid, ls in db.links.items() for i, m, u in ls])
    con.executescript((tmp_path / "wayback" / "undo.sql").read_text())
    back = {}
    for lid, media, url, vid in con.execute("select id, media_type, url, version_id from opencivicdata_billversionlink order by rowid"):
        back.setdefault(vid, set()).add((lid, media, url))
    assert back == {vid: set(ls) for vid, ls in original.items()}


def test_the_commit_time_read_locks_the_link_rows(tmp_path, monkeypatch, capsys):
    db = FakeDb()
    run(db, Site(), *commit_args(tmp_path, 8), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert tool.LOCK_LINKS_SQL.endswith("FOR UPDATE") and any(s == tool.LOCK_LINKS_SQL for s, _ in db.statements)
