"""OPEN-1588: quality_check's jurisdiction match accepts state:<code> and district:<code> only, and the bill-name
normaliser pairs govbot's D.C. names (B26-0001) with ours (B 26-0001)."""
import re

import pytest

from quality_check import (
    _jurisdiction_like_patterns,
    _normalize_bill_identifier,
    fetch_all_local_identifiers,
    sample_local_bills_for_session,
    sample_bills,
    sample_people,
    count_shared_date_signature,
)


def _like_matches(patterns, ocd_id):
    """Evaluate a Postgres LIKE ANY(patterns) in Python (% = any run; no _ in our patterns)."""
    return any(re.fullmatch(".*".join(re.escape(x) for x in p.split("%")), ocd_id) for p in patterns)


DC = "ocd-jurisdiction/country:us/district:dc/government"
STATE = "ocd-jurisdiction/country:us/state:ut/government"


def test_state_id_matches_its_own_code_only():
    assert _like_matches(_jurisdiction_like_patterns("ut"), STATE)
    assert not _like_matches(_jurisdiction_like_patterns("va"), STATE)


def test_dc_district_id_matches():
    assert _like_matches(_jurisdiction_like_patterns("dc"), DC)


@pytest.mark.parametrize("ocd_id", [
    "ocd-division/country:us/state:ut/place:dc/government",
    "ocd-jurisdiction/country:us/state:ut/place:dc/government",
    "ocd-jurisdiction/country:us/school_district:dc/government",
    "ocd-jurisdiction/country:us/county:dc/government",
])
def test_other_id_kinds_with_the_same_code_do_not_match(ocd_id):
    assert not _like_matches(_jurisdiction_like_patterns("dc"), ocd_id)


class _Cur:
    def __init__(self):
        self.calls = []

    def execute(self, sql, params=()):
        self.calls.append((sql, params))

    def fetchall(self):
        return []


class _Conn:
    def __init__(self):
        self.c = _Cur()

    def cursor(self):
        return self.c


@pytest.mark.parametrize("call", [
    lambda conn: sample_bills(conn, "dc", 5),
    lambda conn: fetch_all_local_identifiers(conn, "dc", "26"),
    lambda conn: sample_local_bills_for_session(conn, "dc", "26"),
    lambda conn: sample_people(conn, "dc", 5),
])
def test_queries_pass_both_patterns(call):
    conn = _Conn()
    call(conn)
    sql, params = conn.c.calls[-1]
    assert "LIKE ANY(%s)" in sql
    assert params[0] == ["%/state:dc/%", "%/district:dc/%"]


@pytest.mark.parametrize("govbot,ours", [
    ("B26-0001", "B 26-0001"),
    ("PR26-0844", "PR 26-0844"),
    ("CER26-0001", "CER 26-0001"),
    ("B 26-0001", "B 26-0001"),
    ("B26-0899", "B 26-0899"),
])
def test_dc_names_pair(govbot, ours):
    assert _normalize_bill_identifier(govbot) == ours


@pytest.mark.parametrize("name,expected", [
    ("SB 0001", "SB 1"), ("HB1", "HB 1"), ("LB1001A", "LB 1001A"), ("HCR 0009", "HCR 9"),
    ("Weird/Name", "Weird/Name"),
])
def test_existing_shapes_unchanged(name, expected):
    assert _normalize_bill_identifier(name) == expected


def test_shared_date_signature_passes_both_patterns():
    conn = _Conn()
    conn.c.fetchone = lambda: (0,)
    count_shared_date_signature(conn, "dc", "26", "2025-01-07", [("A", "yes")], "B 26-0001")
    sql, params = conn.c.calls[-1]
    assert "LIKE ANY(%s)" in sql
    assert params[0] == ["%/state:dc/%", "%/district:dc/%"]
