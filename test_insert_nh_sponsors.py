"""OPEN-1030: insert-nh-docket-versions.py --mode sponsors. Sponsorship rows missing from New Hampshire 2026 bills, from saved
legacy status pages (test_fixtures/nh_sponsors: the real pages of HCR 12, HB 1036, HB 232, HB 221, saved 2026-12-17), read with
the scraper's own `name_sponsors_from_status_page`. No database and no network: the connection is an in-memory stand-in that
records every statement. The scraper checkout comes from NH_SCRAPERS_DIR, else the nested openstates-scrapers."""
import csv
import importlib.util
import json
import os
import shutil

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRAPERS = os.environ.get("NH_SCRAPERS_DIR", os.path.join(HERE, "openstates-scrapers"))
_bills = os.path.join(SCRAPERS, "scrapers", "nh", "bills.py")
if not os.path.exists(_bills) or "def name_sponsors_from_status_page" not in open(_bills).read():
    pytest.skip("needs an openstates-scrapers checkout with OPEN-1030 (NH_SCRAPERS_DIR)", allow_module_level=True)
pytest.importorskip("openstates.scrape")

_spec = importlib.util.spec_from_file_location("insert_nh", os.path.join(HERE, "insert-nh-docket-versions.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

FIX = os.path.join(HERE, "test_fixtures", "nh_sponsors")
NH = "ocd-jurisdiction/country:us/state:nh/government"
# file, LSR, identifier, the page's names (first is prime)
PAGES = {
    "HCR12.html": ("0123", "HCR 12", ["Jessica LaMontagne", "Heath Howard", "Lucy Weber", "Janet Lucas", "Tim Hartnett",
                                      "Christal Lloyd", "Thomas Oppel", "Rosemarie Rung", "Paige Beauchemin"]),
    "HB1036.html": ("0456", "HB 1036", ["Michael Vose", "Debra DeSimone", "Jim Kofalt", "Katelyn Kuttab", "Bob Lynn"]),
    "HB232.html": ("0789", "HB 232", ["Mark Pearson", "Debra DeSimone", "Glenn Cordelli", "JD Bernardy", "Jess Edwards",
                                      "Katy Peternel", "Paul Terry", "Maureen Mooney", "Bill Gannon", "Victoria Sullivan"]),
    "HB221.html": ("0321", "HB 221", ["Michael Harrington", "JD Bernardy", "Jeanine Notter", "James Summers",
                                      "Douglas Thomas", "Michael Vose"]),
}


def pid(name):
    return "ocd-person/" + name.lower().replace(" ", "-")


def status_url(lsr, ident, sy="2026", host="gc.nh.gov", page="bill_status.aspx"):
    return (f"https://{host}/bill_status/legacy/bs2016/{page}?lsr={lsr}&sy={sy}&sortoption=&txtsessionyear={sy}"
            f"&txtbillnumber={ident.replace(' ', '%20')}")


class FakeDb:
    """Bills, sponsorship rows and a roster as dicts; a write is held until commit and dropped by rollback."""

    def __init__(self, bills, sponsors, roster):
        self.bills = bills  # id -> dict(identifier, lsr, session, updated_at)
        self.sponsors = {r["id"]: r for r in sponsors}
        self.roster = roster  # lower-case name -> [(person id, has current role)]
        self.statements, self.committed = [], 0
        self.insert_rowcount = 1
        self.before_lock = None
        self.delete_on_insert = None  # a row id a (buggy) insert statement also deletes
        self.fail_commit = None
        self._s, self._ts, self._gone = {}, {}, set()

    def connect(self, *a, **kw):
        self.conn = FakeConn(self)
        return self.conn

    def stored(self):
        return {i: r for i, r in {**self.sponsors, **self._s}.items() if i not in self._gone}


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
        if db.fail_commit:
            raise db.fail_commit
        for i in db._gone:
            db.sponsors.pop(i, None)
        db.sponsors.update(db._s)
        for i, ts in db._ts.items():
            db.bills[i]["updated_at"] = ts
        db.committed += 1
        db._s, db._ts, db._gone = {}, {}, set()

    def rollback(self):
        self.db._s, self.db._ts, self.db._gone = {}, {}, set()

    def close(self):
        pass


class FakeCursor:
    def __init__(self, db):
        self.db, self.rows, self.rowcount = db, [], 0

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def fetchall(self):
        return self.rows

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def execute(self, sql, params=()):
        db, t = self.db, tool
        db.statements.append((sql, params))
        if sql == t.BILLS_SQL:
            jur, session = params
            assert jur == NH, "only New Hampshire may be read"
            self.rows = [dict(id=i, identifier=b["identifier"], lsr=b["lsr"], versions=1)
                         for i, b in db.bills.items() if b["session"] == session]
        elif sql == t.SESSION_SQL:
            self.rows = [("2026-01-01", "2026-12-31")]
        elif sql == t.STORED_SPONSORS_SQL:
            self.rows = [dict(r) for r in db.stored().values() if r["bill_id"] in params[0]]
        elif sql == t.ROSTER_SQL:
            assert params["jur"] == NH
            self.rows = db.roster.get(params["name"].lower(), [])
        elif sql == t.LOCK_SQL:
            if db.before_lock:
                db.before_lock()
            self.rows = [(i,) for i in params[0]]
        elif sql == t.SPONSOR_IDS_SQL:
            self.rows = [(i, r["bill_id"]) for i, r in db.stored().items() if r["bill_id"] in params[0]]
        elif sql == t.OLD_TS_SQL:
            self.rows = [(i, db.bills[i]["updated_at"]) for i in params[0]]
        elif sql == t.INSERT_SPONSOR_SQL:
            sid, name, person, bill_id, classification, primary = params
            self.rowcount = db.insert_rowcount
            if self.rowcount:
                db._s[sid] = dict(id=sid, bill_id=bill_id, name=name, person_id=person, classification=classification,
                                  primary=primary)
            if db.delete_on_insert:
                db._gone.add(db.delete_on_insert)
        elif sql == t.BUMP_SQL:
            self.rowcount = len(params[0])
            db._ts.update({i: "BUMPED" for i in params[0]})
        else:
            raise AssertionError(f"unexpected statement: {sql}")


def stored_rows(bill_id, names, prime=None, start=0):
    return [dict(id=f"{bill_id}/s{start + n}", bill_id=bill_id, name=name, person_id=pid(name),
                 classification="primary" if name == prime else "cosponsor", primary=name == prime)
            for n, name in enumerate(names)]


def make_db(files=tuple(PAGES), drop=None, roster_extra=(), no_roster=(), prime_ok=True):
    """Every page's bill, with the page's own people stored except those in drop ({file: [names]}); a roster of every
    name on the pages (plus roster_extra) except no_roster."""
    bills, sponsors, names = {}, [], set(roster_extra)
    for i, f in enumerate(files):
        lsr, ident, page_names = PAGES[f]
        bid = f"ocd-bill/{i}"
        bills[bid] = dict(identifier=ident, lsr=lsr, session="2026", updated_at="2026-12-10")
        keep = [n for n in page_names if n not in (drop or {}).get(f, [])]
        sponsors += stored_rows(bid, keep, prime=page_names[0] if prime_ok else None)
        names.update(page_names)
    roster = {n.lower(): [(pid(n), True)] for n in names if n not in no_roster}
    return FakeDb(bills, sponsors, roster)


def make_pages(tmp_path, files=tuple(PAGES), extra=(), name="pages"):
    d = tmp_path / name
    d.mkdir()
    entries = []
    for f in files:
        lsr, ident, _ = PAGES[f]
        (d / f).write_bytes(open(os.path.join(FIX, f), "rb").read())
        entries.append({"file": f, "url": status_url(lsr, ident), "status": 200})
    entries.extend(extra)
    (d / "summary.json").write_text(json.dumps({"pages": entries}))
    return str(d)


def run(db, pages, *extra, monkeypatch, commit=False, capsys=None):
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    argv = ["--state", "NH", "--mode", "sponsors", "--pages", pages, "--scrapers", SCRAPERS, *extra]
    if commit:
        argv.append("--commit")
    tool.main(argv)
    return capsys.readouterr().out


def commit_args(tmp_path, bills, rows, cap=99, name="wayback"):
    return ["--max-bills", str(cap), "--expect-bills", str(bills), "--expect-rows", str(rows), "--confirm-db",
            "openstates", "--list", str(tmp_path / name)]


# The usual case: HCR 12 lacks Hartnett and Oppel, HB 1036 has no primary (Vose), HB 232 and HB 221 are complete.
USUAL = dict(drop={"HCR12.html": ["Tim Hartnett", "Thomas Oppel"], "HB1036.html": ["Michael Vose"]})


def test_parser_reads_the_real_saved_pages_with_the_scrapers_own_rule():
    cls = tool.load_scraper(SCRAPERS, "sponsors")
    for f, (lsr, ident, names) in PAGES.items():
        got = tool.parse_sponsors(cls, lsr, "2026", ident, open(os.path.join(FIX, f), "rb").read())
        assert [n for n, _ in got] == names
        assert [n for n, prime in got if prime] == [names[0]]


def test_dry_run_plans_the_missing_rows_prints_them_and_writes_nothing(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    out = run(db, make_pages(tmp_path), monkeypatch=monkeypatch, capsys=capsys)
    assert "NH 2026 HCR 12 (LSR 0123): would insert 2 rows" in out
    assert "    cosponsor Tim Hartnett -> ocd-person/tim-hartnett" in out
    assert "    cosponsor Thomas Oppel -> ocd-person/thomas-oppel" in out
    assert "NH 2026 HB 1036 (LSR 0456): would insert 1 rows" in out
    assert "    primary Michael Vose -> ocd-person/michael-vose" in out
    assert ("would insert 3 sponsor rows for 2 bills (Michael Vose 1, Thomas Oppel 1, Tim Hartnett 1); 0 names not matched "
            "to a person (skipped); 0 prime-sponsor conflicts (not changed); 2 bills complete; 0 pages not read") in out
    assert "Dry run: nothing written." in out
    assert db.committed == 0 and db.conn.readonly is True
    assert all(s.lstrip().upper().startswith("SELECT") for s, _ in db.statements)


def test_a_bill_that_already_has_the_pages_full_list_gets_no_write(tmp_path, monkeypatch, capsys):
    db = make_db()
    out = run(db, make_pages(tmp_path), monkeypatch=monkeypatch, capsys=capsys)
    assert "would insert 0 sponsor rows for 0 bills" in out and "4 bills complete" in out


def test_a_missing_prime_sponsor_is_one_primary_row(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HB1036.html"], drop={"HB1036.html": ["Michael Vose"]}, prime_ok=False)
    p = make_pages(tmp_path, files=["HB1036.html"])
    run(db, p, *commit_args(tmp_path, 1, 1), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    added = [r for r in db.sponsors.values() if r["name"] == "Michael Vose"]
    assert len(added) == 1 and added[0]["primary"] is True and added[0]["classification"] == "primary"
    assert added[0]["person_id"] == "ocd-person/michael-vose"


def test_a_name_that_matches_no_roster_person_is_reported_and_skipped_never_inserted_bare(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett", "Thomas Oppel"]}, no_roster=["Thomas Oppel"])
    out = run(db, make_pages(tmp_path, files=["HCR12.html"]), *commit_args(tmp_path, 1, 1), monkeypatch=monkeypatch,
              commit=True, capsys=capsys)
    assert "HCR 12 (LSR 0123): 'Thomas Oppel' matches no single person: skipped, not inserted" in out
    assert not [r for r in db.sponsors.values() if r["name"] == "Thomas Oppel"]
    assert [r["name"] for r in db.sponsors.values() if r["person_id"] is None] == []
    assert "inserted 1 sponsor rows for 1 bills (Tim Hartnett 1); 1 names not matched" in out


def test_two_people_for_one_name_resolve_to_the_one_with_a_current_role_else_nobody(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett", "Thomas Oppel"]})
    db.roster["tim hartnett"] = [("ocd-person/old", False), ("ocd-person/new", True)]
    db.roster["thomas oppel"] = [("ocd-person/a", False), ("ocd-person/b", False)]
    out = run(db, make_pages(tmp_path, files=["HCR12.html"]), monkeypatch=monkeypatch, capsys=capsys)
    assert "cosponsor Tim Hartnett -> ocd-person/new" in out
    assert "'Thomas Oppel' matches no single person" in out


def test_a_name_printed_twice_on_the_page_is_inserted_once(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett", "Thomas Oppel"]})
    p = make_pages(tmp_path, files=["HCR12.html"])
    html = open(os.path.join(p, "HCR12.html"), "rb").read().decode()
    li = html[html.index('<li class="sponsor sponsor--house">', html.index("Tim Hartnett") - 200):]
    li = li[:li.index("</li>") + 5]
    assert "Tim Hartnett" in li
    open(os.path.join(p, "HCR12.html"), "w").write(html.replace(li, li + li, 1))
    out = run(db, p, monkeypatch=monkeypatch, capsys=capsys)
    assert out.count("cosponsor Tim Hartnett") == 1 and "would insert 2 sponsor rows" in out


def test_a_member_stored_by_name_without_a_person_is_not_inserted_again(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett", "Thomas Oppel"]})
    db.sponsors.update({r["id"]: r for r in [dict(id="x", bill_id="ocd-bill/0", name="Tim D. Hartnett", person_id=None,
                                                  classification="cosponsor", primary=False)]})
    out = run(db, make_pages(tmp_path, files=["HCR12.html"]), monkeypatch=monkeypatch, capsys=capsys)
    assert "would insert 1 sponsor rows" in out and "Hartnett ->" not in out


def test_a_prime_who_is_stored_as_a_cosponsor_or_next_to_another_primary_is_reported_not_changed(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HB1036.html"])
    for r in db.sponsors.values():  # Vose stored as a cosponsor, and a different primary stored
        if r["name"] == "Michael Vose":
            r.update(primary=False, classification="cosponsor")
    out = run(db, make_pages(tmp_path, files=["HB1036.html"]), monkeypatch=monkeypatch, capsys=capsys)
    assert "would insert 0 sponsor rows" in out and "1 prime-sponsor conflicts (not changed)" in out
    db2 = make_db(files=["HB1036.html"], drop={"HB1036.html": ["Michael Vose"]}, prime_ok=False)
    db2.sponsors["p"] = dict(id="p", bill_id="ocd-bill/0", name="Someone Else", person_id=pid("Someone Else"),
                             classification="primary", primary=True)
    out = run(db2, make_pages(tmp_path, files=["HB1036.html"], name="p2"), monkeypatch=monkeypatch, capsys=capsys)
    assert "would insert 0 sponsor rows" in out and "already stores another primary: not changed" in out


def test_commit_inserts_only_the_planned_rows_and_never_updates_or_deletes(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    before = {i: dict(r) for i, r in db.sponsors.items()}
    out = run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 1 and len(db.sponsors) == len(before) + 3
    assert all(db.sponsors[i] == r for i, r in before.items())
    assert "inserted 3 sponsor rows for 2 bills" in out and out.count("inserted 2 rows") == 1
    kinds = {s.split()[0].upper() for s, _ in db.statements}
    assert kinds == {"SELECT", "INSERT"}
    assert db.conn.isolation == "READ COMMITTED"
    assert db.bills["ocd-bill/0"]["updated_at"] == "2026-12-10"  # not bumped without the flag


def test_a_second_run_inserts_nothing(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    p = make_pages(tmp_path)
    run(db, p, *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    out = run(db, p, monkeypatch=monkeypatch, capsys=capsys)
    assert "would insert 0 sponsor rows for 0 bills" in out and "4 bills complete" in out
    with pytest.raises(SystemExit, match="nothing to insert"):
        run(db, p, *commit_args(tmp_path, 0, 0, name="w2"), monkeypatch=monkeypatch, commit=True, capsys=capsys)


def test_bump_flag_moves_only_updated_at_and_undo_puts_it_back(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), "--bump-updated-at", monkeypatch=monkeypatch, commit=True,
        capsys=capsys)
    assert [s for s, _ in db.statements if s.startswith("UPDATE")] == [tool.BUMP_SQL]
    undo = open(tmp_path / "wayback" / "undo.sql").read()
    assert undo.count("UPDATE opencivicdata_bill SET updated_at = '2026-12-10'") == 2


def test_way_back_files_list_every_inserted_id_and_take_their_name_only_after_the_commit(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    new = {i for i in db.sponsors if "/s" not in i}
    rows = list(csv.DictReader(open(tmp_path / "wayback" / "sponsorships.csv")))
    assert {r["id"] for r in rows} == new and len(new) == 3
    undo = open(tmp_path / "wayback" / "undo.sql").read()
    assert undo.startswith("DELETE FROM opencivicdata_billsponsorship WHERE id IN (") and all(i in undo for i in new)
    assert "UPDATE" not in undo and not os.path.exists(f"{tmp_path / 'wayback'}.partial")


def test_commit_needs_the_cap_the_counts_the_database_name_and_a_new_way_back_directory(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    p = make_pages(tmp_path)
    monkeypatch.setattr(tool.psycopg2, "connect", db.connect)
    base = ["--state", "NH", "--mode", "sponsors", "--pages", p, "--scrapers", SCRAPERS, "--commit"]
    with pytest.raises(SystemExit):
        tool.main(base)
    err = capsys.readouterr().err.split("error:")[-1]
    for flag in ("--max-bills", "--expect-bills", "--expect-rows", "--confirm-db", "--list"):
        assert flag in err
    assert "--expect-versions" not in err
    (tmp_path / "exists").mkdir()
    with pytest.raises(SystemExit):
        tool.main(base + ["--max-bills", "9", "--expect-bills", "2", "--expect-rows", "3", "--confirm-db", "openstates",
                          "--list", str(tmp_path / "exists")])
    assert db.committed == 0


@pytest.mark.parametrize("bills,rows,word", [(1, 3, "bills"), (2, 4, "rows")])
def test_a_count_that_differs_from_the_expected_aborts_with_nothing_written(tmp_path, monkeypatch, capsys, bills, rows, word):
    db = make_db(**USUAL)
    with pytest.raises(SystemExit, match=f"nothing written: .* {word}, --expect-{word}"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, bills, rows), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and not [r for r in db.sponsors.values() if r["name"] == "Tim Hartnett"]


def test_the_cap_limits_how_many_bills_are_written_first_by_lsr(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    out = run(db, make_pages(tmp_path), *commit_args(tmp_path, 1, 2, cap=1), monkeypatch=monkeypatch, commit=True,
              capsys=capsys)
    assert "inserted 2 rows" in out and "inserted 1 rows" not in out and "inserted 2 sponsor rows for 1 bills" in out
    assert not [r for r in db.sponsors.values() if r["name"] == "Michael Vose" and r["bill_id"] == "ocd-bill/1"]


def test_wrong_database_name_aborts(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    args = commit_args(tmp_path, 2, 3)
    args[args.index("openstates")] = "openstates_rds_repl"
    with pytest.raises(SystemExit, match="not the database this run reached"):
        run(db, make_pages(tmp_path), *args, monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_a_page_that_is_not_this_bills_is_refused_by_the_ownership_checks(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett"]})
    cases = [
        ("another bill's number", status_url("0123", "HB 99")),
        ("another LSR (no bill has it)", status_url("9999", "HCR 12")),
        ("another session", status_url("0123", "HCR 12", sy="2025")),
        ("another host", status_url("0123", "HCR 12", host="example.org")),
        ("a docket page", status_url("0123", "HCR 12", page="bill_docket.aspx")),
    ]
    for n, (label, url) in enumerate(cases):
        d = make_pages(tmp_path, files=[], extra=[{"file": "HCR12.html", "url": url, "status": 200}], name=f"p{n}")
        (tmp_path / f"p{n}" / "HCR12.html").write_bytes(open(os.path.join(FIX, "HCR12.html"), "rb").read())
        out = run(db, d, monkeypatch=monkeypatch, capsys=capsys)
        assert "would insert 0 sponsor rows for 0 bills" in out and "not read" in out, label
        assert "1 pages not read" in out, label


def test_a_non_200_page_the_empty_shell_and_a_page_without_a_sponsor_list_are_not_read(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"], drop={"HCR12.html": ["Tim Hartnett"]})
    p = make_pages(tmp_path, files=[])
    d = tmp_path / "pages"
    (d / "a.html").write_text("<html><head></head><body>Request Rejected</body></html>")
    (d / "b.html").write_text("<html><head><title>x</title></head><body>no list</body></html>")
    (d / "c.html").write_bytes(open(os.path.join(FIX, "HCR12.html"), "rb").read())
    u = status_url("0123", "HCR 12")
    (d / "summary.json").write_text(json.dumps({"pages": [
        {"file": "a.html", "url": u, "status": 200}, {"file": "b.html", "url": u + "&x=1", "status": 200},
        {"file": "c.html", "url": u + "&x=2", "status": 429}]}))
    out = run(db, p, monkeypatch=monkeypatch, capsys=capsys)
    assert "empty shell" in out and "no sponsor list" in out and "status 429" in out and "3 pages not read" in out


def test_the_parser_stand_in_refuses_any_address_but_the_bills_own():
    cls = tool.load_scraper(SCRAPERS, "sponsors")
    html = open(os.path.join(FIX, "HCR12.html"), "rb").read()
    assert [n for n, _ in tool.parse_sponsors(cls, "0123", "2026", "HCR 12", html)][0] == "Jessica LaMontagne"
    # a scraper that asked for any other address than this bill's own (here: the stand-in expects another LSR) raises
    # instead of fetching
    real = cls.name_sponsors_from_status_page

    def other_address(self, bill, lsr, session, row_count, unnamed):
        return real(self, bill, "7777", session, row_count, unnamed)

    cls.name_sponsors_from_status_page = other_address
    try:
        with pytest.raises(RuntimeError, match="refusing to fetch"):
            tool.parse_sponsors(cls, "0123", "2026", "HCR 12", html)
    finally:
        cls.name_sponsors_from_status_page = real


def test_two_bills_with_one_lsr_in_the_session_abort(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HCR12.html"])
    db.bills["ocd-bill/dup"] = dict(identifier="HCR 13", lsr="0123", session="2026", updated_at="x")
    with pytest.raises(SystemExit, match="more than one 2026 bill for LSR"):
        run(db, make_pages(tmp_path, files=["HCR12.html"]), monkeypatch=monkeypatch, capsys=capsys)


def test_a_bill_whose_sponsors_changed_after_the_plan_aborts_the_whole_run(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)

    def add_one():
        db.sponsors["late"] = dict(id="late", bill_id="ocd-bill/0", name="Late Person", person_id="p", classification="cosponsor",
                                   primary=False)

    db.before_lock = add_one
    with pytest.raises(SystemExit, match="sponsors changed since the plan"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and not [r for r in db.sponsors.values() if r["name"] == "Tim Hartnett"]


def test_the_insert_only_guard_aborts_when_anything_but_the_new_rows_changed(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    db.delete_on_insert = next(iter(db.sponsors))  # a buggy statement that also removes a stored row
    victim = db.delete_on_insert
    with pytest.raises(SystemExit, match="not exactly the old ones plus the new ones"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0 and victim in db.sponsors


def test_a_row_count_that_differs_from_the_plan_rolls_everything_back(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    db.insert_rowcount = 0
    with pytest.raises(SystemExit, match="planned 3 sponsor rows, inserted 0"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)
    assert db.committed == 0


def test_a_failure_during_commit_says_the_outcome_is_unknown(tmp_path, monkeypatch, capsys):
    db = make_db(**USUAL)
    db.fail_commit = tool.psycopg2.OperationalError("connection lost")
    with pytest.raises(SystemExit, match="outcome is UNKNOWN"):
        run(db, make_pages(tmp_path), *commit_args(tmp_path, 2, 3), monkeypatch=monkeypatch, commit=True, capsys=capsys)


def test_a_scrapers_checkout_without_the_status_page_reader_is_refused(tmp_path):
    (tmp_path / "scrapers" / "nh").mkdir(parents=True)
    (tmp_path / "scrapers" / "nh" / "bills.py").write_text("docket-table")
    with pytest.raises(SystemExit, match="no status-page sponsor reader"):
        tool.load_scraper(str(tmp_path), "sponsors")


def test_two_primes_on_one_page_plan_one_primary_and_report_the_other(tmp_path, monkeypatch, capsys):
    db = make_db(files=["HB1036.html"], drop={"HB1036.html": ["Michael Vose", "Bob Lynn"]}, prime_ok=False)
    p = make_pages(tmp_path, files=["HB1036.html"])
    html = open(os.path.join(p, "HB1036.html"), "rb").read().decode()
    i = html.index("Bob Lynn")
    j = html.index("</li>", i)
    open(os.path.join(p, "HB1036.html"), "w").write(html[:j] + '<strong class="prime">Prime sponsor</strong>' + html[j:])
    out = run(db, p, monkeypatch=monkeypatch, capsys=capsys)
    assert "primary Michael Vose" in out and "primary Bob Lynn" not in out
    assert "would insert 1 sponsor rows" in out and "Bob Lynn: the page names this member prime, the bill already stores" in out


# OPEN-1030: the status-page probe's tarball has no summary.json; the bill is named by the file name AND by the page itself.
def probe_status_name(lsr, ident, sy="2026"):
    kind, number = ident.split()
    return (f"page_bill-status-legacy-bs2016-bill-status-aspx-lsr-{lsr}-sy-{sy}-sortoption-txtsessionyear-{sy}"
            f"-txtbillnumber-{kind}-20{number}.html")


def make_probe_pages(tmp_path, files=tuple(PAGES), nested=True, name="extracted"):
    root = tmp_path / name
    d = root / "_probe" / "nh" / "bill-pages" if nested else root
    d.mkdir(parents=True)
    for f in files:
        lsr, ident, _ = PAGES[f]
        (d / probe_status_name(lsr, ident)).write_bytes(open(os.path.join(FIX, f), "rb").read())
    (root / "bill_0f3e.json").write_text("{}")
    return str(root if nested else d), d


@pytest.mark.parametrize("nested", [True, False])
def test_probe_named_status_pages_give_the_same_plan_as_the_summary_route(tmp_path, monkeypatch, capsys, nested):
    by_summary = run(make_db(**USUAL), make_pages(tmp_path), monkeypatch=monkeypatch, capsys=capsys)
    by_name = run(make_db(**USUAL), make_probe_pages(tmp_path, nested=nested)[0], monkeypatch=monkeypatch, capsys=capsys)
    lines = lambda out: [ln for ln in out.splitlines() if not ln.startswith("database:")]  # noqa: E731
    assert lines(by_name) == lines(by_summary) and "would insert 3 sponsor rows for 2 bills" in by_name


def test_probe_named_status_pages_commit_the_same_rows_as_the_summary_route(tmp_path, monkeypatch, capsys):
    a, b = make_db(**USUAL), make_db(**USUAL)
    run(a, make_pages(tmp_path), *commit_args(tmp_path, 2, 3, name="w1"), monkeypatch=monkeypatch, commit=True,
        capsys=capsys)
    run(b, make_probe_pages(tmp_path)[0], *commit_args(tmp_path, 2, 3, name="w2"), monkeypatch=monkeypatch, commit=True,
        capsys=capsys)
    shape = lambda db: sorted((r["name"], r["classification"], r["bill_id"]) for r in db.stored().values())  # noqa: E731
    assert shape(a) == shape(b) and len(b.stored()) == len(a.stored())


def test_a_status_page_whose_title_names_another_bill_than_its_file_name_is_refused(tmp_path, monkeypatch, capsys):
    folder, d = make_probe_pages(tmp_path, files=("HB1036.html", "HB232.html"))
    path = d / probe_status_name("0456", "HB 1036")
    path.write_bytes(path.read_bytes().replace(b"<title>HB1036 (2026)", b"<title>HB1037 (2026)"))
    out = run(make_db(("HB1036.html", "HB232.html")), folder, monkeypatch=monkeypatch, capsys=capsys)
    assert "the page is for 'HB1037', the bill with LSR 0456 is 'HB 1036'" in out and "1 pages not read" in out


def test_a_status_page_with_no_title_is_refused_not_guessed(tmp_path, monkeypatch, capsys):
    folder, d = make_probe_pages(tmp_path, files=("HB1036.html",))
    path = d / probe_status_name("0456", "HB 1036")
    path.write_bytes(path.read_bytes().replace(b"<title>", b"<tytle>").replace(b"</title>", b"</tytle>"))
    out = run(make_db(("HB1036.html",)), folder, monkeypatch=monkeypatch, capsys=capsys)
    assert "the page is for None, the bill with LSR 0456 is 'HB 1036'" in out and "would insert 0 sponsor rows" in out


def test_a_file_name_that_names_another_bill_than_the_database_holds_for_its_lsr_is_refused(tmp_path, monkeypatch, capsys):
    folder, d = make_probe_pages(tmp_path, files=("HB1036.html",))
    (d / probe_status_name("0456", "HB 1036")).rename(d / probe_status_name("0456", "HB 1037"))
    out = run(make_db(("HB1036.html",)), folder, monkeypatch=monkeypatch, capsys=capsys)
    assert "the page is for 'HB 1037', the bill with LSR 0456 is 'HB 1036'" in out


def test_other_file_names_and_other_years_are_reported_not_read_in_sponsors_mode(tmp_path, monkeypatch, capsys):
    folder, d = make_probe_pages(tmp_path, files=("HB1036.html",))
    src = os.path.join(FIX, "HB1036.html")
    shutil.copy(src, d / "page_other.html")
    shutil.copy(src, d / probe_status_name("0456", "HB 1036", "2025"))
    docket = "page_bill-status-legacy-bs2016-bill-docket-aspx-lsr-0456-sy-2026-sortoption-txtsessionyear-2026.html"
    shutil.copy(src, d / docket)
    out = run(make_db(("HB1036.html",)), folder, monkeypatch=monkeypatch, capsys=capsys)
    assert "page_other.html" in out and "expected 2026" in out and "docket-aspx" in out and "3 pages not read" in out


def test_the_title_match_is_the_whole_bill_number_and_ignores_case_and_spacing(tmp_path, monkeypatch, capsys):
    for title, ok in (("HB103", False), ("HB10360", False), ("SB1036", False), ("hb 1036", True)):
        folder, d = make_probe_pages(tmp_path, files=("HB1036.html",), name=f"x{title}")
        path = d / probe_status_name("0456", "HB 1036")
        path.write_bytes(path.read_bytes().replace(b"<title>HB1036 (2026)", f"<TITLE>{title} (2026)".encode()))
        out = run(make_db(("HB1036.html",)), folder, monkeypatch=monkeypatch, capsys=capsys)
        assert (f"the page is for '{title}'" not in out) == ok, title
