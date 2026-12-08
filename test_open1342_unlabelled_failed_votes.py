"""
OPEN-1342: an ADVISORY list of failed whole-chamber votes with no passage label, grouped by wording.

Texts are real Alaska 34 vote texts (replica, 2026-12-06). Each piece of the rule has a test a wrong
implementation fails. The advisory never changes an exit code or a gate status. Trial counts are not
verified gaps and the 10-named-voter cutoff is a heuristic.
"""
import importlib.machinery
import importlib.util
import os

import pytest

import qa_primitives as qp
import quality_check as qc
from quality_check import Report, FAIL, PASS, run_structural_gates

_HERE = os.path.dirname(os.path.abspath(__file__))
_LOADER = importlib.machinery.SourceFileLoader("verify_jurisdiction_1342", os.path.join(_HERE, "verify-jurisdiction"))
_SPEC = importlib.util.spec_from_loader("verify_jurisdiction_1342", _LOADER)
vj = importlib.util.module_from_spec(_SPEC)
_LOADER.exec_module(vj)

FAILED_PASSAGE_S = "(S) FAILED PASSAGE Y9 N11 #2837"
FAILED_PASSAGE_H = "(H) FAILED PASSAGE Y21 N19 #1179"
FAILED_AMENDMENT = "(H) AM NO 2 FAILED Y19 N21 #\n                                                    1599"
FAILED_CONCUR = "(H) FAILED CONCUR (S) AM Y17 N23 #2135"


def cand(text, voters=40):
    return qp.is_unlabelled_failed_passage_candidate(text, voters)


# ── the rule ────────────────────────────────────────────────────────────────────────────

def test_real_failed_passage_lines_are_candidates():
    assert cand(FAILED_PASSAGE_S, 20)
    assert cand(FAILED_PASSAGE_H, 40)


def test_failed_amendment_has_no_passage_word():
    assert not cand(FAILED_AMENDMENT)


def test_failed_vote_with_five_named_voters_is_left_out():
    assert not cand(FAILED_PASSAGE_S, 5)


def test_cutoff_is_a_named_constant_and_is_inclusive():
    assert qp.WHOLE_CHAMBER_MIN_NAMED_VOTERS == 10
    assert cand(FAILED_PASSAGE_S, 10)
    assert not cand(FAILED_PASSAGE_S, 9)
    assert qp.is_unlabelled_failed_passage_candidate(FAILED_PASSAGE_S, 5, min_named_voters=5)


@pytest.mark.parametrize("word", ["pass", "adopt", "concur", "third reading", "final", "reject", "defeat", "not agree"])
def test_each_passage_word_alone_qualifies(word):
    assert cand(f"(H) {word.upper()} Y1 N2")


@pytest.mark.parametrize("word", ["amendment", "rule", "committee", "tabling", "reconsideration", "recommit"])
def test_each_exclusion_word_removes_an_otherwise_passing_text(word):
    assert cand("(H) FAILED PASSAGE Y9 N11")
    assert not cand(f"(H) FAILED PASSAGE {word.upper()} Y9 N11")


def test_a_text_with_no_listed_word_is_left_out():
    assert not cand("(H) RECEDE FROM POSITION Y9 N11")


# ── wording patterns ────────────────────────────────────────────────────────────────────

def test_same_wording_on_other_bills_chambers_and_tallies_is_one_pattern():
    a = qp.vote_wording_pattern(FAILED_PASSAGE_S)
    b = qp.vote_wording_pattern("(H) FAILED PASSAGE Y25 N12 E3 #662")
    c = qp.vote_wording_pattern("(H) FAILED PASSAGE Y12 N7 A1 #\n   2060")
    assert a == b == c == "FAILED PASSAGE"


def test_other_digits_in_the_wording_are_taken_out():
    assert (qp.vote_wording_pattern("Second Reading Motion 9 To Concur")
            == qp.vote_wording_pattern("Second Reading Motion 12 To Concur") == "Second Reading Motion To Concur")


def test_different_wording_is_a_different_pattern():
    assert qp.vote_wording_pattern("(H) FAILED TO ADOPT FIN HCS Y16 N23 A1 #2929") != qp.vote_wording_pattern(FAILED_PASSAGE_S)


# ── the query's own conditions (failed, whole chamber, empty label) ────────────────────

def test_query_asks_for_failed_upper_or_lower_votes_with_an_empty_label_and_writes_nothing():
    sql = qp._UNLABELLED_FAILED_CHAMBER_VOTES
    assert "ve.result = 'fail'" in sql
    assert "o.classification IN ('upper', 'lower')" in sql
    assert "coalesce(array_length(ve.motion_classification, 1), 0) = 0" in sql
    assert "count(*) FROM opencivicdata_personvote" in sql
    assert "coalesce(pv.voter_name, '') <> ''" in sql  # named voters only
    assert not any(w in sql.upper() for w in ("INSERT", "UPDATE", "DELETE", "DROP"))


class _Cur:
    def __init__(self, rows, boom=False):
        self.rows, self.boom, self.sql, self.params = rows, boom, None, None

    def execute(self, sql, params=None):
        if self.boom:
            raise RuntimeError("no such table")
        self.sql, self.params = sql, params

    def fetchall(self):
        return self.rows


class _Conn:
    def __init__(self, rows, boom=False):
        self.cur, self.rolled_back = _Cur(rows, boom), False

    def cursor(self):
        return self.cur

    def rollback(self):
        self.rolled_back = True


# (bill, session, date, text, named voters): what the query returns (already failed, chamber, unlabelled)
ROWS = [
    ("SCR 15", "34", "2026-03-25", "(S) FAILED PASSAGE Y12 N7 A1 #2060", 20),
    ("HCR 7", "34", "2025-05-13", FAILED_PASSAGE_H, 40),
    ("HB 110", "34", "2026-05-20", FAILED_PASSAGE_S, 20),
    ("SB 174", "34", "2026-05-19", "(H) FAILED TO ADOPT FIN HCS Y16 N23 A1 #2929", 40),
    ("HB 214", "34", "2026-05-13", FAILED_AMENDMENT, 40),
    ("HB 99", "34", "2026-05-13", "(H) FAILED PASSAGE Y2 N1", 5),
    ("HB 98", "34", "2026-05-13", "(S) RULE FAILED PASSAGE Y9 N11", 20),
]


def test_summary_groups_by_wording_with_a_count_and_the_earliest_sample():
    conn = _Conn(ROWS)
    s = qp.unlabelled_failed_votes_summary(conn, "ak")
    assert conn.cur.params == (qp.ocd_jurisdiction_id("ak"),)
    assert s["events"] == 4
    assert [p["pattern"] for p in s["patterns"]] == ["FAILED PASSAGE", "FAILED TO ADOPT FIN HCS"]
    top = s["patterns"][0]
    assert top["count"] == 3
    assert (top["bill"], top["date"]) == ("SCR 15", "2026-03-25")
    assert top["text"] == "(S) FAILED PASSAGE Y12 N7 A1 #2060"


def test_amendment_five_voter_and_rule_rows_do_not_appear():
    texts = " ".join(qp.unlabelled_failed_votes_lines(qp.unlabelled_failed_votes_summary(_Conn(ROWS), "ak")))
    assert "AM NO 2" not in texts and "HB 99" not in texts and "HB 98" not in texts


def test_a_state_with_no_such_votes_prints_one_none_line():
    s = qp.unlabelled_failed_votes_summary(_Conn([]), "wy")
    assert s == {"events": 0, "patterns": []}
    assert qp.unlabelled_failed_votes_lines(s) == ["none"]


def test_lines_say_it_is_unverified_and_the_cutoff_is_a_heuristic():
    head = qp.unlabelled_failed_votes_lines(qp.unlabelled_failed_votes_summary(_Conn(ROWS), "ak"))[0]
    assert "Not verified" in head and "heuristic" in head and "10-named-voter" in head


# ── quality_check.py --structural: a warning section, the exit contract unchanged ──────────────────

def _all_gates_pass(monkeypatch):
    monkeypatch.setattr(qc, "count_people_loaded", lambda conn, st: 50)
    monkeypatch.setattr(qc, "find_db_vote_key_collisions", lambda conn, st: ({}, 2))
    monkeypatch.setattr(qc, "count_db_votes_with_dedupe_key", lambda conn, st: (10, 10))
    monkeypatch.setattr(qc, "attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 100, "unresolved": 0}, "sponsorships": {"total": 100, "unresolved": 0}})
    monkeypatch.setattr(qc, "run_version_stage_coverage_gate", lambda report, conn, st: report.record(PASS, "v", ""))


def test_structural_prints_the_warning_list_and_records_no_check(monkeypatch, capsys):
    _all_gates_pass(monkeypatch)
    report = Report()
    run_structural_gates(report, _Conn(ROWS), "ak")
    out = capsys.readouterr().out
    assert "WARNING (advisory, OPEN-1342)" in out
    assert "3 x 'FAILED PASSAGE'" in out
    assert len(report.checks) == 5  # the four gates only (people, keys, version stage, 2 attribution lines)
    assert report.summary() is True


def test_structural_exit_result_is_the_same_with_and_without_the_list(monkeypatch):
    _all_gates_pass(monkeypatch)
    with_list, without = Report(), Report()
    run_structural_gates(with_list, _Conn(ROWS), "ak")
    run_structural_gates(without, _Conn([]), "ak")
    assert with_list.checks == without.checks
    assert with_list.summary() is True and without.summary() is True


def test_a_failing_gate_still_fails_and_a_broken_list_query_does_not_turn_a_pass_into_a_failure(monkeypatch, capsys):
    _all_gates_pass(monkeypatch)
    monkeypatch.setattr(qc, "count_people_loaded", lambda conn, st: 0)
    bad = Report()
    run_structural_gates(bad, _Conn(ROWS), "ak")
    assert bad.summary() is False  # the gate's own failure is untouched
    _all_gates_pass(monkeypatch)
    good, conn = Report(), _Conn(ROWS, boom=True)
    run_structural_gates(good, conn, "ak")
    assert "could not be listed (RuntimeError)" in capsys.readouterr().out
    assert conn.rolled_back
    assert good.summary() is True


def test_none_state_prints_none(monkeypatch, capsys):
    _all_gates_pass(monkeypatch)
    run_structural_gates(Report(), _Conn([]), "wy")
    assert "  none" in capsys.readouterr().out


# ── verify-jurisdiction: the probe report prints the same list, no gate result changes ─────────

class _GateEConn:
    """Answers gate E's motion-text sample, and the advisory's rows."""
    def __init__(self, rows):
        self.advisory = _Conn(rows)
        self.sample = [("(S) FAILED PASSAGE Y9 N11 #2837",)]

    def cursor(self):
        outer = self

        class C(_Cur):
            def execute(self, sql, params=None):
                self.rows = outer.sample if "DISTINCT ve.motion_text" in sql else ROWS
                self.params = params

            def fetchall(self):
                return self.rows
        return C(None)

    def rollback(self):
        pass


def _gate_e(tmp_path, conn, has_block):
    cfg = tmp_path / "config"
    cfg.mkdir(exist_ok=True)
    (cfg / "motion_classification.yaml").write_text("jurisdictions:\n  ak: {}\n" if has_block else "jurisdictions: {}\n")
    return vj.run_gate_e(conn, "ak", str(tmp_path))


def test_probe_gate_e_details_carry_the_same_lines_and_the_status_is_unchanged(tmp_path):
    expected = qp.unlabelled_failed_votes_lines(qp.unlabelled_failed_votes_summary(_Conn(ROWS), "ak"))
    with_block = _gate_e(tmp_path, _GateEConn(ROWS), True)
    no_block = _gate_e(tmp_path, _GateEConn(ROWS), False)
    assert (with_block.status, no_block.status) == ("pass", "warn")  # the block check alone decides
    for r in (with_block, no_block):
        assert not r.blocking
        assert [d for d in r.details if d.startswith("  ")] == [f"  {l}" for l in expected]
        assert any("WARNING (advisory, OPEN-1342)" in d for d in r.details)
    classified = vj.classify_probe([with_block])
    assert classified == vj.classify_probe([_gate_e(tmp_path, _GateEConn([]), True)])  # same verdict with or without a list


def test_probe_gate_e_survives_a_broken_list_query(tmp_path):
    class Broken(_GateEConn):
        def cursor(self):
            c = super().cursor()
            inner = c.execute

            def execute(sql, params=None):
                if "DISTINCT ve.motion_text" not in sql:
                    raise RuntimeError("x")
                inner(sql, params)
            c.execute = execute
            return c
    r = _gate_e(tmp_path, Broken(ROWS), True)
    assert r.status == "pass"
    assert any("could not be listed (RuntimeError)" in d for d in r.details)
