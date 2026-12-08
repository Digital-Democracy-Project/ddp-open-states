"""OPEN-611: relink-blank-voters.py's write path. The list of what a commit changed must never claim a change that
did not happen, and must never be lost when the database may have changed. No database: the plan and the connection
are stand-ins; the plan itself is checked by the script's dry run on the replica (OPEN-611 ticket)."""
import importlib.util
import os
from unittest import mock

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("relink_blank_voters", os.path.join(HERE, "relink-blank-voters.py"))
rbv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rbv)

ROW = dict(
    pv_id=1, state="wa", session="2025-2026", vote_event="ocd-vote/x", bill="HB 1", date="2025-01-24",
    motion="final passage", option="no", voter_name="Hunt", person_id="ocd-person/y", person_name="Victoria Hunt",
)


class _Cursor:
    rowcount = 1

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def execute(self, *args):
        pass


class _Conn:
    def __init__(self, commit_error=None):
        self.commit_error = commit_error
        self.autocommit = False
        self.committed = False

    def cursor(self):
        return _Cursor()

    def commit(self):
        if self.commit_error:
            raise self.commit_error
        self.committed = True

    def rollback(self):
        pass

    def close(self):
        pass


def _run(tmp_path, *argv, conn=None, replace_error=None):
    conn = conn or _Conn()
    replace = mock.Mock(side_effect=replace_error) if replace_error else os.replace
    with mock.patch.object(rbv, "plan_case", return_value=([ROW], [])), mock.patch.object(
        rbv.psycopg2, "connect", return_value=conn
    ), mock.patch.object(rbv, "CASES", [("wa", "lower", "Hunt")]), mock.patch.object(rbv.os, "replace", replace):
        try:
            rbv.main(list(argv))
            code = 0
        except SystemExit as e:
            code = e.code
    return code, sorted(os.listdir(tmp_path)), conn


def test_a_commit_writes_the_list_under_its_name(tmp_path):
    code, files, conn = _run(tmp_path, "--commit", "--list", str(tmp_path / "l.csv"))
    assert (code, files, conn.committed) == (0, ["l.csv"], True)
    assert "Victoria Hunt" in (tmp_path / "l.csv").read_text()


def test_a_failed_commit_keeps_the_list_and_says_the_outcome_is_unknown(tmp_path):
    code, files, _ = _run(tmp_path, "--commit", "--list", str(tmp_path / "l.csv"), conn=_Conn(RuntimeError("lost")))
    assert files == ["l.csv.partial"]
    assert "outcome is unknown" in code


def test_after_a_failed_commit_the_suggested_dry_run_runs_and_keeps_the_list(tmp_path):
    code, _, _ = _run(tmp_path, "--commit", "--list", str(tmp_path / "l.csv"), conn=_Conn(RuntimeError("lost")))
    assert "without --commit and without --list" in code
    code, files, conn = _run(tmp_path)  # the suggested command: a dry run, no list
    assert (code, files, conn.committed) == (0, ["l.csv.partial"], False)


def test_a_failed_rename_after_the_commit_says_it_committed(tmp_path):
    code, files, conn = _run(tmp_path, "--commit", "--list", str(tmp_path / "l.csv"), replace_error=OSError("full"))
    assert conn.committed and files == ["l.csv.partial"]
    assert code.startswith("COMMITTED") and "Do not run again" in code


def test_a_dry_run_writes_the_list_and_commits_nothing(tmp_path):
    code, files, conn = _run(tmp_path, "--list", str(tmp_path / "l.csv"))
    assert (code, files, conn.committed) == (0, ["l.csv"], False)


@pytest.mark.parametrize("existing", ["l.csv", "l.csv.partial"])
def test_an_earlier_list_is_never_overwritten(tmp_path, existing):
    (tmp_path / existing).write_text("earlier record")
    with pytest.raises(SystemExit):
        rbv.main(["--commit", "--list", str(tmp_path / "l.csv")])
    assert (tmp_path / existing).read_text() == "earlier record"


def test_a_commit_needs_a_list():
    with pytest.raises(SystemExit):
        rbv.main(["--commit"])


# --- The rules that choose who gets a vote (PM review of #407, comment 21119): plan_case itself. ---------------------


class _PlanCursor:
    """Answers plan_case's three queries from the test's own data: the blank rows, the people the (real) date-anchored
    query would return for each date, and who already voted on each roll call."""

    def __init__(self, blank_rows, candidates_by_day, voters_by_event):
        self.blank_rows, self.candidates_by_day, self.voters_by_event = blank_rows, candidates_by_day, voters_by_event
        self._result = []

    def execute(self, sql, params):
        if sql is rbv.FETCH_BLANK_ROWS_SQL:
            self._result = list(self.blank_rows)
        elif sql is rbv.CANDIDATES_ON_DATE_SQL:
            self._result = list(self.candidates_by_day.get(params["day"], []))
        elif sql is rbv.DUPLICATE_CHECK_SQL:
            event, person = params
            self._result = [(1,)] if person in self.voters_by_event.get(event, ()) else []
        else:
            raise AssertionError(f"unexpected query: {sql[:60]}")

    def fetchall(self):
        return self._result

    def fetchone(self):
        return self._result[0] if self._result else None


HUNT = ("ocd-person/hunt", "Victoria Hunt")
OTHER_HUNT = ("ocd-person/other", "Sam Hunt")


def _blank(pv_id, event, day):
    return (pv_id, event, day, "final passage", "HB 1", "2025-2026", "yes")


def test_plan_fills_only_a_row_with_exactly_one_person_on_that_date():
    cur = _PlanCursor(
        [_blank(1, "e1", "2025-02-01"), _blank(2, "e2", "2025-03-01"), _blank(3, "e3", "2025-04-01")],
        {"2025-02-01": [HUNT], "2025-03-01": [HUNT, OTHER_HUNT], "2025-04-01": []},
        {},
    )
    fill, left = rbv.plan_case(cur, "wa", "lower", "Hunt")
    assert [(r["pv_id"], r["person_id"]) for r in fill] == [(1, HUNT[0])]
    assert sorted(left) == [
        (2, "2 people of that name held a seat on 2025-03-01"),
        (3, "0 people of that name held a seat on 2025-04-01"),
    ]


def test_plan_never_fills_a_person_already_on_that_roll_call():
    cur = _PlanCursor(
        [_blank(1, "e1", "2025-02-01"), _blank(2, "e2", "2025-02-01")],
        {"2025-02-01": [HUNT]},
        {"e2": {HUNT[0]}},
    )
    fill, left = rbv.plan_case(cur, "wa", "lower", "Hunt")
    assert [r["pv_id"] for r in fill] == [1]
    assert left == [(2, "Victoria Hunt is already a voter on that roll call")]


def test_plan_asks_for_the_people_on_each_vote_s_own_date_in_that_state_and_chamber():
    cur = _PlanCursor([_blank(1, "e1", "2025-02-01")], {"2025-02-01": [HUNT]}, {})
    asked = []
    real = cur.execute

    def spy(sql, params):
        if sql is rbv.CANDIDATES_ON_DATE_SQL:
            asked.append(params)
        real(sql, params)

    cur.execute = spy
    rbv.plan_case(cur, "wa", "lower", "Hunt")
    assert asked == [
        dict(name="Hunt", chamber="lower", jid="ocd-jurisdiction/country:us/state:wa/government", day="2025-02-01")
    ]


# --- The date-anchored query itself, on a real Postgres (set RELINK_TEST_DATABASE_URL to a throwaway database). -----

SCHEMA = """
CREATE TABLE opencivicdata_person (id text PRIMARY KEY, name text, family_name text);
CREATE TABLE opencivicdata_personname (id serial PRIMARY KEY, person_id text, name text);
CREATE TABLE opencivicdata_organization (id text PRIMARY KEY, classification text, jurisdiction_id text);
CREATE TABLE opencivicdata_membership (id serial PRIMARY KEY, person_id text, organization_id text,
    start_date text DEFAULT '', end_date text DEFAULT '');
CREATE TABLE opencivicdata_legislativesession (id text PRIMARY KEY, identifier text, jurisdiction_id text);
CREATE TABLE opencivicdata_bill (id text PRIMARY KEY, identifier text);
CREATE TABLE opencivicdata_voteevent (id text PRIMARY KEY, organization_id text, legislative_session_id text,
    bill_id text, start_date text, motion_text text);
CREATE TABLE opencivicdata_personvote (id serial PRIMARY KEY, vote_event_id text, voter_id text, voter_name text,
    option text);
"""


@pytest.fixture
def db():
    url = os.environ.get("RELINK_TEST_DATABASE_URL")
    if not url:
        pytest.skip("RELINK_TEST_DATABASE_URL not set (a throwaway Postgres)")
    conn = rbv.psycopg2.connect(url)
    with conn.cursor() as cur:
        cur.execute("DROP SCHEMA IF EXISTS relink_test CASCADE; CREATE SCHEMA relink_test")
        cur.execute("SET search_path TO relink_test")
        cur.execute(SCHEMA)
    yield conn
    conn.rollback()
    with conn.cursor() as cur:
        cur.execute("DROP SCHEMA IF EXISTS relink_test CASCADE")
    conn.commit()
    conn.close()


def _seed_washington(cur):
    """Washington's real shape (production replica, 2026-11-17): Victoria Hunt in the House from 2025-01-13 to
    2025-06-03 (other name "Hunt"), two earlier House Hunts, and a Senate Hunt."""
    wa = "ocd-jurisdiction/country:us/state:wa/government"
    cur.execute(
        "INSERT INTO opencivicdata_organization VALUES ('house', 'lower', %s), ('senate', 'upper', %s)", (wa, wa)
    )
    cur.execute(
        "INSERT INTO opencivicdata_person VALUES ('victoria', 'Victoria Hunt', 'Hunt'), ('sam', 'Sam Hunt', 'Hunt'),"
        " ('graham', 'Graham Hunt', 'Hunt'), ('sen', 'Senator Hunt', 'Hunt')"
    )
    cur.execute("INSERT INTO opencivicdata_personname (person_id, name) VALUES ('victoria', 'Hunt')")
    cur.execute(
        "INSERT INTO opencivicdata_membership (person_id, organization_id, start_date, end_date) VALUES"
        " ('victoria', 'house', '2025-01-13', '2025-06-03'), ('sam', 'house', '2011-01-01', '2018-12-31'),"
        " ('graham', 'house', '2013-01-01', '2016-12-31'), ('sen', 'senate', '2020-01-01', '')"
    )
    cur.execute("INSERT INTO opencivicdata_legislativesession VALUES ('s', '2025-2026', %s)", (wa,))
    cur.execute("INSERT INTO opencivicdata_bill VALUES ('b', 'HB 1')")
    for event, day in (("e1", "2025-02-01"), ("e2", "2025-09-01"), ("e3", "2025-02-02")):
        cur.execute("INSERT INTO opencivicdata_voteevent VALUES (%s, 'house', 's', 'b', %s, 'passage')", (event, day))
    cur.execute(
        "INSERT INTO opencivicdata_personvote (vote_event_id, voter_id, voter_name, option) VALUES"
        " ('e1', NULL, 'Hunt', 'yes'),"  # 2025-02-01: only Victoria Hunt held a House seat -> filled
        " ('e2', NULL, 'Hunt', 'no'),"  # 2025-09-01: she had left the House; no Hunt held one -> blank
        " ('e3', NULL, 'Hunt', 'yes'), ('e3', 'victoria', 'Victoria Hunt', 'yes')"  # already on that roll call -> blank
    )


def test_the_real_query_fills_by_the_vote_s_date_and_never_twice(db):
    with db.cursor() as cur:
        _seed_washington(cur)
        fill, left = rbv.plan_case(cur, "wa", "lower", "Hunt")
    assert [(r["vote_event"], r["person_id"]) for r in fill] == [("e1", "victoria")]
    assert sorted(why for _, why in left) == [
        "0 people of that name held a seat on 2025-09-01",
        "Victoria Hunt is already a voter on that roll call",
    ]


# --- OPEN-1345: Alaska "Rauscher" and "Tilton" (House until 2025-11-29, then Senate) --------------------------------


def _seed_alaska(cur, house_end):
    """Alaska's real shape: both men held a House seat, then a Senate seat from 2025-11-29. Before the people load the
    House roles end 2023-01-16 (house_end); after it they run to 2025-11-29. Three roll calls of session 34 each."""
    ak = "ocd-jurisdiction/country:us/state:ak/government"
    cur.execute("INSERT INTO opencivicdata_organization VALUES ('house', 'lower', %s), ('senate', 'upper', %s)", (ak, ak))
    cur.execute(
        "INSERT INTO opencivicdata_person VALUES ('rauscher', 'George Rauscher', 'Rauscher'),"
        " ('tilton', 'Cathy Tilton', 'Tilton')"
    )
    for who in ("rauscher", "tilton"):
        cur.execute(
            "INSERT INTO opencivicdata_membership (person_id, organization_id, start_date, end_date) VALUES"
            " (%s, 'house', '2021-01-19', %s), (%s, 'senate', '2025-11-29', '')",
            (who, house_end, who),
        )
    cur.execute("INSERT INTO opencivicdata_legislativesession VALUES ('s', '34', %s)", (ak,))
    cur.execute("INSERT INTO opencivicdata_bill VALUES ('b', 'HB 1')")
    for event, day in (("e1", "2025-01-21"), ("e2", "2025-05-01"), ("e3", "2025-08-02")):
        cur.execute("INSERT INTO opencivicdata_voteevent VALUES (%s, 'house', 's', 'b', %s, 'passage')", (event, day))
        cur.execute(
            "INSERT INTO opencivicdata_personvote (vote_event_id, voter_id, voter_name, option) VALUES"
            " (%s, NULL, 'Rauscher', 'yes'), (%s, NULL, 'Tilton', 'no')",
            (event, event),
        )


def _run_ak_cases(cur, cases):
    return {name: rbv.plan_case(cur, state, chamber, name) for state, chamber, name in cases}


def _ak_cases():
    return [c for c in rbv.CASES if c[0] == "ak"]


def test_alaska_registers_exactly_rauscher_and_tilton_in_the_house():
    assert _ak_cases() == [("ak", "lower", "Rauscher"), ("ak", "lower", "Tilton")]


def test_alaska_fills_both_names_once_the_house_roles_cover_2025(db):
    with db.cursor() as cur:
        _seed_alaska(cur, house_end="2025-11-29")
        plans = _run_ak_cases(cur, _ak_cases())
    for name, person in (("Rauscher", "rauscher"), ("Tilton", "tilton")):
        fill, left = plans[name]
        assert sorted(r["vote_event"] for r in fill) == ["e1", "e2", "e3"]
        assert {r["person_id"] for r in fill} == {person} and left == []


def test_alaska_fills_nothing_before_the_people_load(db):
    with db.cursor() as cur:
        _seed_alaska(cur, house_end="2023-01-16")
        plans = _run_ak_cases(cur, _ak_cases())
    for name in ("Rauscher", "Tilton"):
        fill, left = plans[name]
        assert fill == [] and len(left) == 3 and all("0 people of that name" in why for _, why in left)


@pytest.mark.parametrize("wrong", [("ak", "upper", "Rauscher"), ("ak", "lower", "Rausher"), ("ak", "upper", "Tilton")])
def test_alaska_wrong_chamber_or_name_fills_nothing(db, wrong):
    with db.cursor() as cur:
        _seed_alaska(cur, house_end="2025-11-29")
        fill, left = rbv.plan_case(cur, *wrong)
    assert fill == []


# --- OPEN-1405: Florida cases (people #144 aliases, #145 legacy duplicate roles) ------------------------------------


def test_florida_registers_the_seven_cases_and_not_the_accepted_unmatched_names():
    fl = [c for c in rbv.CASES if c[0] == "fl"]
    assert fl == [
        ("fl", "lower", "Garcia"),
        ("fl", "lower", "Campbell, Daryl"),
        ("fl", "lower", "Rayner-Goolsby"),
        ("fl", "lower", "Altman"),
        ("fl", "lower", "Bell"),
        ("fl", "lower", "Fine"),
        ("fl", "lower", "Beltran"),
        ("fl", "upper", "Powell"),
    ]


# --- OPEN-1183: the journal events mode ("Finn *", "Moran M.", "Mr. Speaker") -------------------------------------

@pytest.mark.parametrize(
    "raw, speaker, expected",
    [
        ("Finn *", None, "Finn"),
        ("--Gómez--", None, "Gómez"),
        ("Moran M.", None, "Moran, M."),
        ("Moran, M.", None, "Moran, M."),
        ("Mr. Speaker", "Ronald Someone", "Ronald Someone"),
        ("Mr. Speaker", None, "Mr. Speaker"),
        ("Howard", None, "Howard"),
    ],
)
def test_journal_house_name_respells_the_roll_sheet_names(raw, speaker, expected):
    assert rbv.journal_house_name(raw, speaker) == expected


class _EventsCursor:
    """Answers the SQL plan_events sends: the event check, the blank rows, the candidates by looked-up name."""

    def __init__(self, blank_rows, people, events=("ocd-vote/e1",), already_voters=()):
        self.blank_rows, self.people, self.events, self.already = blank_rows, people, events, set(already_voters)
        self.looked_up, self._out = [], []

    def execute(self, sql, params=None):
        if sql is rbv.CHECK_EVENTS_SQL:
            self._out = [(e,) for e in self.events]
        elif sql is rbv.FETCH_EVENT_BLANK_ROWS_SQL:
            self._out = self.blank_rows
        elif sql is rbv.CANDIDATES_ON_DATE_SQL:
            self.looked_up.append(params["name"])
            self._out = self.people.get(params["name"], [])
        elif sql is rbv.DUPLICATE_CHECK_SQL:
            self._out = [(1,)] if params in self.already else []

    def fetchall(self):
        return self._out

    def fetchone(self):
        return self._out[0] if self._out else None


def _jblank(n, name, event="ocd-vote/e1"):
    return (n, event, "2025-07-16", "H. 1 On adoption of amendment #8", "H 1", "194th", "yes", name)


def test_events_mode_fills_only_a_name_with_exactly_one_person(monkeypatch):
    monkeypatch.setattr(rbv, "speakers_by_session", lambda state: {"194th": "Ronald Someone"})
    cur = _EventsCursor(
        [_jblank(1, "Finn *"), _jblank(2, "Moran M."), _jblank(3, "Mr. Speaker"), _jblank(4, "Two"), _jblank(5, "Nobody")],
        {
            "Finn": [("ocd-person/f", "Mike Finn")],
            "Moran, M.": [("ocd-person/m", "Mike Moran")],
            "Ronald Someone": [("ocd-person/s", "Ron Someone")],
            "Two": [("a", "A"), ("b", "B")],
        },
    )
    fill, left = rbv.plan_events(cur, "ma", ["ocd-vote/e1"])
    assert [(r["pv_id"], r["person_id"], r["voter_name"]) for r in fill] == [
        (1, "ocd-person/f", "Finn *"), (2, "ocd-person/m", "Moran M."), (3, "ocd-person/s", "Mr. Speaker"),
    ]
    assert [pv for pv, _ in left] == [4, 5]
    assert cur.looked_up == ["Finn", "Moran, M.", "Ronald Someone", "Two", "Nobody"]


def test_events_mode_never_fills_a_person_twice_on_one_roll_call(monkeypatch):
    monkeypatch.setattr(rbv, "speakers_by_session", lambda state: {})
    cur = _EventsCursor([_jblank(1, "Finn *")], {"Finn": [("ocd-person/f", "Mike Finn")]},
                        already_voters=[("ocd-vote/e1", "ocd-person/f")])
    fill, left = rbv.plan_events(cur, "ma", ["ocd-vote/e1"])
    assert fill == [] and "already a voter" in left[0][1]


def test_events_mode_refuses_an_id_that_is_not_a_house_event_of_the_state(monkeypatch):
    monkeypatch.setattr(rbv, "speakers_by_session", lambda state: {})
    cur = _EventsCursor([], {}, events=("ocd-vote/e1",))
    with pytest.raises(SystemExit) as e:
        rbv.plan_events(cur, "ma", ["ocd-vote/e1", "ocd-vote/senate-or-other-state"])
    assert "senate-or-other-state" in str(e.value)


def test_events_mode_needs_state_ma_and_reads_the_manifest_speaker():
    with pytest.raises(SystemExit):
        rbv.main(["--events", "x.txt", "--state", "wa"])
    assert rbv.speakers_by_session("ma").get("194th")  # the manifest names the 194th Speaker; no name in this script


def test_read_event_ids_skips_comments_and_blanks(tmp_path):
    f = tmp_path / "ids.txt"
    f.write_text("# eight House journal events\nocd-vote/a\n\nocd-vote/b  # H 4271\nocd-vote/a\n")
    assert rbv.read_event_ids(str(f)) == ["ocd-vote/a", "ocd-vote/b"]
