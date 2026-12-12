"""
Tests for verify-jurisdiction (OPEN-222, the onboarding probe). Covers every deterministic,
non-scraper/non-DB piece: module-name/OCD-id mapping, the WAF block-signature matcher, the
production-DB safety guard, extractor-coverage diffing, scrape-order walk-direction
classification, the broker session-code regex, and the gate -> green/yellow/red rollup.

Gates A/D/H's real-scraper/real-DB behavior is exercised live instead (see this PR's description
for the actual command + output against a real, already-onboarded state) -- there is no fake
Jurisdiction/DB fixture here standing in for what a live run already covers.

verify-jurisdiction has no .py extension (matches quality_check.py's own sibling test file's
approach to a script with a stable CLI name) -- imported via importlib from the file directly.
"""

import datetime
import importlib.machinery
import importlib.util
import os
import sys
from unittest.mock import patch

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))
_LOADER = importlib.machinery.SourceFileLoader("verify_jurisdiction", os.path.join(_HERE, "verify-jurisdiction"))
_SPEC = importlib.util.spec_from_loader("verify_jurisdiction", _LOADER)
vj = importlib.util.module_from_spec(_SPEC)
sys.modules["verify_jurisdiction"] = vj
_LOADER.exec_module(vj)


# ── scraper_module_name / ocd_jurisdiction_id ──────────────────────────────────


def test_scraper_module_name_translates_us_to_usa():
    assert vj.scraper_module_name("us") == "usa"


def test_scraper_module_name_passes_through_other_states():
    assert vj.scraper_module_name("fl") == "fl"
    assert vj.scraper_module_name("nc") == "nc"


def test_ocd_jurisdiction_id_us_has_no_state_component():
    assert vj.ocd_jurisdiction_id("us") == "ocd-jurisdiction/country:us/government"


def test_ocd_jurisdiction_id_state_shape():
    assert vj.ocd_jurisdiction_id("fl") == "ocd-jurisdiction/country:us/state:fl/government"


# ── looks_like_unreachable_site ────────────────────────────────────────────────


def test_unreachable_site_detects_waf_block_detected():
    assert vj.looks_like_unreachable_site("WAF block detected on attempt 3") is True


def test_unreachable_site_detects_neither_results_nor_bill_page():
    assert vj.looks_like_unreachable_site("neither a results page nor a usable bill page") is True


def test_unreachable_site_ignores_unrelated_text():
    assert vj.looks_like_unreachable_site("scraped 12 bills successfully") is False


def test_unreachable_site_empty_text_is_false():
    assert vj.looks_like_unreachable_site("") is False
    assert vj.looks_like_unreachable_site(None) is False


def test_unreachable_site_negated_marker_does_not_count():
    """Mirrors import-summary.sh's own negation guard -- 'no WAF block detected' must not
    trip the matcher just because it contains the phrase."""
    assert vj.looks_like_unreachable_site("no WAF block detected this run") is False


def test_unreachable_site_negation_only_suppresses_its_own_line():
    text = "no WAF block detected\nunrecognised block page encountered"
    assert vj.looks_like_unreachable_site(text) is True


def test_unreachable_site_case_insensitive():
    assert vj.looks_like_unreachable_site("CONSECUTIVE WAF BLOCKS seen") is True


# ── is_probably_production_db ──────────────────────────────────────────────────


def test_production_db_flagged_for_plain_openstates_name():
    assert vj.is_probably_production_db("postgresql://u:p@localhost:5433/openstates") is True


def test_dev_db_name_suffix_is_not_flagged():
    assert vj.is_probably_production_db("postgresql://u:p@localhost:5433/openstates_dev") is False


def test_test_db_name_suffix_is_not_flagged():
    assert vj.is_probably_production_db("postgresql://u:p@localhost:5433/openstates_test") is False


def test_name_merely_containing_test_is_flagged_as_production():
    """Round-1 PM review fold: a bare 'test' substring anywhere in the name used to be treated
    as safe -- the reviewer's own example (a real database like contest_prod) shows why that's
    wrong. Only the two suffix conventions this fleet actually uses (_dev/_test) are safe now."""
    assert vj.is_probably_production_db("postgresql://u:p@localhost:5433/v3test_eval5") is True
    assert vj.is_probably_production_db("postgresql://u:p@localhost:5433/contest_prod") is True


def test_empty_or_unparsable_url_defaults_to_production():
    assert vj.is_probably_production_db("") is True
    assert vj.is_probably_production_db("not a url") is True


# ── extract_media_types / missing_extractor_coverage ──────────────────────────


def test_extract_media_types_from_versions_and_documents():
    bill = {
        "versions": [{"links": [{"media_type": "application/pdf"}, {"media_type": "text/html"}]}],
        "documents": [{"links": [{"media_type": "application/pdf"}]}],
    }
    assert vj.extract_media_types(bill) == {"application/pdf", "text/html"}


def test_extract_media_types_handles_missing_keys():
    assert vj.extract_media_types({}) == set()
    assert vj.extract_media_types({"versions": None, "documents": None}) == set()


def test_missing_extractor_coverage_finds_gap():
    present = {"application/pdf", "text/xml"}
    conversion = {"application/pdf": object()}
    assert vj.missing_extractor_coverage(present, conversion) == {"text/xml"}


def test_missing_extractor_coverage_no_gap_when_all_covered():
    present = {"application/pdf"}
    conversion = {"application/pdf": object(), "text/html": object()}
    assert vj.missing_extractor_coverage(present, conversion) == set()


def test_missing_extractor_coverage_handles_state_with_no_registry_entry_at_all():
    assert vj.missing_extractor_coverage({"application/pdf"}, None) == {"application/pdf"}


# ── scraper_signature_has_param ────────────────────────────────────────────────


class _FakeScraperWithStart:
    def scrape(self, session=None, start=None):
        pass


class _FakeScraperWithoutStart:
    def scrape(self, session=None):
        pass


def test_signature_has_param_true_when_present():
    assert vj.scraper_signature_has_param(_FakeScraperWithStart, "start") is True


def test_signature_has_param_false_when_absent():
    assert vj.scraper_signature_has_param(_FakeScraperWithoutStart, "start") is False


def test_signature_has_param_handles_non_introspectable_object():
    assert vj.scraper_signature_has_param(object(), "start") is False


# ── find_env_var_references ────────────────────────────────────────────────────


def test_find_env_var_references_all_three_call_shapes(tmp_path):
    (tmp_path / "bills.py").write_text(
        "import os\n"
        "a = os.environ['VA_API_KEY']\n"
        "b = os.environ.get('OPTIONAL_KEY')\n"
        "c = os.getenv('THIRD_KEY')\n"
        "d = 'not_a_call'\n"
    )
    assert vj.find_env_var_references(str(tmp_path)) == {"VA_API_KEY", "OPTIONAL_KEY", "THIRD_KEY"}


def test_find_env_var_references_empty_dir_returns_empty_set(tmp_path):
    assert vj.find_env_var_references(str(tmp_path)) == set()


def test_find_env_var_references_ignores_lowercase_names(tmp_path):
    (tmp_path / "x.py").write_text("os.environ.get('not_all_caps')\n")
    assert vj.find_env_var_references(str(tmp_path)) == set()


# ── classify_walk_direction ────────────────────────────────────────────────────


def test_walk_direction_forward_when_ten_plus_bills_ascend():
    bills = [["2024-01-01", "2024-01-15"] for _ in range(10)]
    assert vj.classify_walk_direction(bills) == "forward"


def test_walk_direction_backward_when_ten_plus_bills_descend():
    bills = [["2024-01-15", "2024-01-01"] for _ in range(10)]
    assert vj.classify_walk_direction(bills) == "backward"


def test_walk_direction_mixed_when_both_seen():
    bills = [["2024-01-01", "2024-01-15"] for _ in range(6)] + [["2024-01-15", "2024-01-01"] for _ in range(6)]
    assert vj.classify_walk_direction(bills) == "mixed"


def test_walk_direction_unknown_below_threshold():
    bills = [["2024-01-01", "2024-01-15"] for _ in range(9)]
    assert vj.classify_walk_direction(bills) == "unknown"


def test_walk_direction_skips_bills_with_blank_dates():
    bills = [["", ""] for _ in range(20)]
    assert vj.classify_walk_direction(bills) == "unknown"


def test_walk_direction_skips_single_version_bills():
    assert vj.classify_walk_direction([["2024-01-01"]] * 20) == "unknown"


def test_walk_direction_neither_direction_not_counted_either_way():
    # a substitute-heavy shape: dates neither strictly ascend nor descend
    bills = [["2024-01-01", "2024-01-15", "2024-01-05"] for _ in range(15)]
    assert vj.classify_walk_direction(bills) == "unknown"


# ── session_code_shape_ok ──────────────────────────────────────────────────────


def test_session_code_shape_three_digits_ok():
    assert vj.session_code_shape_ok("119") is True


def test_session_code_shape_four_digits_ok():
    assert vj.session_code_shape_ok("2026") is True


def test_session_code_shape_four_digits_plus_letters_ok():
    assert vj.session_code_shape_ok("2026D") is True


def test_session_code_shape_rejects_arizona_style_identifier():
    """Real, pre-existing finding: AZ's actual session identifiers ("57th-1st-regular") do not
    match the broker's regex -- confirmed live against the dev DB, 2026-08-30."""
    assert vj.session_code_shape_ok("57th-1st-regular") is False


def test_session_code_shape_rejects_empty_and_none():
    assert vj.session_code_shape_ok("") is False
    assert vj.session_code_shape_ok(None) is False


def test_session_code_shape_rejects_two_digits():
    assert vj.session_code_shape_ok("26") is False


# ── classify_probe ──────────────────────────────────────────────────────────


def _gate(gate, blocking, status, block_signature=False):
    return vj.GateResult(gate, blocking, status, "summary", block_signature=block_signature)


def test_exit_code_green_is_zero():
    assert vj.exit_code_for_classification("green") == 0


def test_exit_code_yellow_is_nonzero():
    """Round-1 PM review fold: yellow -- including a blocking gate failure or a refused
    --import -- used to exit 0, indistinguishable from a clean pass to a shell/CI caller."""
    assert vj.exit_code_for_classification("yellow") != 0


def test_exit_code_red_is_nonzero_and_distinct_from_yellow():
    assert vj.exit_code_for_classification("red") != 0
    assert vj.exit_code_for_classification("red") != vj.exit_code_for_classification("yellow")


def test_classify_all_pass_is_green():
    gates = [_gate(g, True, "pass") for g in "ABCDH"] + [_gate(g, False, "pass") for g in "EFG"]
    assert vj.classify_probe(gates) == "green"


def test_classify_advisory_warn_is_yellow():
    gates = [_gate(g, True, "pass") for g in "ABCDH"] + [_gate("E", False, "warn"), _gate("F", False, "skip"), _gate("G", False, "pass")]
    assert vj.classify_probe(gates) == "yellow"


# -- Round-1 PM review fold: a blocking gate that's inconclusive (warn/skip) must not be
# -- rolled up into green -- only a clean "pass" on every blocking gate earns green.


def test_classify_blocking_gate_c_warn_is_not_green():
    """Gate C warns when the dry scrape produced no document links to check coverage against --
    inconclusive, not confirmed-fine."""
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "warn"),
             _gate("D", True, "pass"), _gate("H", True, "pass")] + [_gate(g, False, "pass") for g in "EFG"]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_blocking_gate_d_skip_is_not_green():
    """Gate D skips when a real scrape lock is held -- the probe couldn't run at all, not the
    same as confirming the state scrapes cleanly."""
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "pass"),
             _gate("D", True, "skip"), _gate("H", True, "pass")] + [_gate(g, False, "pass") for g in "EFG"]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_blocking_gate_h_skip_is_not_green():
    """Gate H skips when no DATABASE_URL is configured -- the probe never actually checked
    whether BillVersionLink rows exist."""
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "pass"),
             _gate("D", True, "pass"), _gate("H", True, "skip")] + [_gate(g, False, "pass") for g in "EFG"]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_blocking_gate_h_stale_warn_is_not_green():
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "pass"),
             _gate("D", True, "pass"), _gate("H", True, "warn")] + [_gate(g, False, "pass") for g in "EFG"]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_extractor_coverage_failure_is_yellow():
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "fail"),
             _gate("D", True, "pass"), _gate("H", True, "pass")]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_zero_links_after_scrape_is_yellow_the_ut_trap():
    gates = [_gate("A", True, "pass"), _gate("B", True, "pass"), _gate("C", True, "pass"),
             _gate("D", True, "pass"), _gate("H", True, "fail")]
    assert vj.classify_probe(gates) == "yellow"


def test_classify_session_list_failure_is_red():
    gates = [_gate("A", True, "fail")]
    assert vj.classify_probe(gates) == "red"


def test_classify_block_signature_on_dry_scrape_is_red():
    gates = [_gate("A", True, "pass"), _gate("D", True, "fail", block_signature=True)]
    assert vj.classify_probe(gates) == "red"


def test_classify_zero_objects_no_block_signature_is_red():
    """Structural failure with no known shape to explain it -- treated as red (needs human
    scoping), distinct from a WAF signature which is also red but for a named reason."""
    gates = [_gate("A", True, "pass"), _gate("D", True, "fail", block_signature=False)]
    assert vj.classify_probe(gates) == "red"


def test_classify_credential_failure_is_yellow_not_red():
    gates = [_gate("A", True, "pass"), _gate("B", True, "fail")]
    assert vj.classify_probe(gates) == "yellow"


# ── render_report (format-only smoke checks) ───────────────────────────────────


def test_render_report_includes_classification_and_every_gate():
    gates = [_gate(g, True, "pass") for g in "ABCDH"] + [_gate(g, False, "pass") for g in "EFG"]
    text = vj.render_report("fl", "Florida", "green", gates, 12.3, datetime.datetime(2026, 8, 30, tzinfo=datetime.timezone.utc))
    assert "**Classification:** GREEN" in text
    for g in "ABCDEFGH":
        assert f"Gate {g}" in text
    assert "fl (Florida)" in text


# ── run_gate_d safety branches (scrape lock / missing bills scraper) ──────────


class _FakeJurisNoBills:
    scrapers = {}


class _FakeJurisWithBills:
    def __init__(self, bills_cls):
        self.scrapers = {"bills": bills_cls}


def test_gate_d_skips_when_scrape_lock_held(tmp_path, monkeypatch):
    lock_dir = tmp_path / "locks"
    lock_dir.mkdir()
    (lock_dir / "zz").mkdir()  # a held lock for jurisdiction "zz"
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(lock_dir))

    result, bill_files, report = vj.run_gate_d(_FakeJurisNoBills(), "zz", None, 5, str(tmp_path))
    assert result.status == "skip"
    assert bill_files == []
    assert report is None


def test_gate_d_fails_when_no_bills_scraper_registered(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-such-lock-dir"))
    result, bill_files, report = vj.run_gate_d(_FakeJurisNoBills(), "zz", None, 5, str(tmp_path))
    assert result.status == "fail"
    assert "no 'bills' scraper" in result.summary
    assert bill_files == []


def test_render_report_red_recommendation_mentions_human_scoping():
    gates = [_gate("A", True, "fail")]
    text = vj.render_report("zz", "Zed", "red", gates, 1.0, datetime.datetime(2026, 8, 30, tzinfo=datetime.timezone.utc))
    assert "human scoping" in text


# ── main(): the get_jurisdiction() import crash (round-1 fold) ────────────────


def test_main_reports_red_instead_of_crashing_when_module_import_fails(tmp_path, monkeypatch):
    """Confirmed live against real candidate states: GA needs `suds`, OH needs `cloudscraper`,
    neither installed in this checkout's venv -- the same class of gap OPEN-125 already found
    once for a different five states. Before this fix, that ModuleNotFoundError propagated all
    the way out of main() as a raw traceback and a Python-default exit code that happened to
    collide with "yellow" -- this state was never actually probed, and nothing said so."""
    monkeypatch.setenv("SCRAPED_DATA_DIR", str(tmp_path))

    with patch(
        "openstates.cli.update.get_jurisdiction",
        side_effect=ModuleNotFoundError("No module named 'suds'"),
    ):
        exit_code = vj.main(["ga", "--notes-dir", str(tmp_path)])

    assert exit_code == vj.exit_code_for_classification("red")

    # Round-1 review fold: locate the actual generated report rather than recomputing "today"
    # a second time -- main() computes its own run_at internally, and a test that independently
    # calls datetime.now() again would flake if the two calls straddle UTC midnight.
    reports = list(tmp_path.glob("ga-onboarding-probe-*.md"))
    assert len(reports) == 1
    report = reports[0].read_text()

    assert "RED" in report
    assert "could not import scraper module" in report
    assert "suds" in report
    assert "human scoping" in report
    # Round-1 review fold: assert the Gate A failure row explicitly, not just the surrounding
    # prose -- protects the intended one-gate report contract (exactly Gate A, marked FAIL).
    assert "| A | yes | FAIL |" in report


# ── gate H: people before the first import (OPEN-446, onboarding order rule 1) ─


class _FakeCursor:
    def __init__(self, people, sessions=("2025",)):
        self._people = people
        self._sessions = sessions
        self._row = None
        self.executed = []

    def execute(self, sql, params=None):
        self.executed.append((sql, params))
        if "FROM opencivicdata_legislativesession WHERE" in sql:
            self._rows = [(i,) for i in self._sessions]
        elif "opencivicdata_membership" in sql:
            self._row = (self._people,)
        elif "count(*)" in sql:
            self._row = (3,)
        else:
            self._row = (datetime.datetime.now(datetime.timezone.utc),)

    def fetchone(self):
        return self._row

    def fetchall(self):
        return self._rows


class _FakeConn:
    def __init__(self, people, sessions=("2025",)):
        self._people = people
        self._sessions = sessions
        self.cursors = []

    def cursor(self):
        cur = _FakeCursor(self._people, self._sessions)
        self.cursors.append(cur)
        return cur


def test_count_people_loaded_reads_the_jurisdictions_membership_count():
    conn = _FakeConn(508)
    assert vj.count_people_loaded(conn, "nc") == 508
    sql, params = conn.cursors[0].executed[0]
    assert params == ("ocd-jurisdiction/country:us/state:nc/government",)
    assert "opencivicdata_membership" in sql and "o.jurisdiction_id = %s" in sql


def test_gate_h_import_refused_when_no_people_loaded_and_nothing_is_run():
    with patch.object(vj.subprocess, "run", side_effect=AssertionError("os-update must not run")):
        result = vj.run_gate_h(_FakeConn(0), "nc", "2025", [], True, "/venv", "nc", "/data", object())
    assert result.status == "fail"
    assert result.blocking is True
    assert "os-people to-database nc" in result.summary


def test_gate_h_import_runs_when_people_are_loaded():
    done = type("Done", (), {"returncode": 0, "stderr": ""})()
    with patch.object(vj, "scrape_jurisdiction_objects"), patch.object(vj, "stage_import_dir", return_value="/root"), patch.object(vj.subprocess, "run", return_value=done) as run:
        result = vj.run_gate_h(_FakeConn(508), "nc", "2025", [], True, "/venv", "nc", "/data", object())
    assert run.called
    assert result.status == "pass"


def test_gate_h_without_import_does_not_ask_for_people():
    """The people rule is about the first import; a probe run without --import only reads."""
    result = vj.run_gate_h(_FakeConn(0), "nc", "2025", [], False, "/venv", "nc", "/data", object())
    assert result.status == "pass"


# ── gate H: session rows exist after --import (OPEN-456) ───────────────────────


_DONE = type("Done", (), {"returncode": 0, "stderr": ""})()


def test_gate_h_import_writes_the_jurisdiction_objects_before_the_bills_import():
    calls = []
    juris = object()
    with patch.object(vj, "scrape_jurisdiction_objects", side_effect=lambda j, d: calls.append(("objects", j, d))), \
            patch.object(vj, "stage_import_dir", return_value="/root"), \
            patch.object(vj.subprocess, "run", side_effect=lambda cmd, **k: calls.append(("import", cmd[-1])) or _DONE):
        vj.run_gate_h(_FakeConn(508), "nc", "2025", [], True, "/venv", "nc", "/data", juris)
    assert calls == [("objects", juris, "/data"), ("import", "/root")]


def test_stage_import_dir_puts_the_probe_files_where_os_update_reads_them(tmp_path):
    probe = tmp_path / "_probe" / "us"
    probe.mkdir(parents=True)
    (probe / "bill_1.json").write_text("{}")
    stale = tmp_path / "_probe" / "_import" / "usa"
    stale.mkdir(parents=True)
    (stale / "old.json").write_text("{}")
    root = vj.stage_import_dir(str(probe), "usa")
    # os-update reads <--datadir>/<module>: the module is usa even though the probe dir is us
    assert sorted(os.listdir(os.path.join(root, "usa"))) == ["bill_1.json"]


def test_gate_h_import_reports_the_session_rows_it_created():
    with patch.object(vj, "scrape_jurisdiction_objects"), patch.object(vj, "stage_import_dir", return_value="/root"), patch.object(vj.subprocess, "run", return_value=_DONE):
        result = vj.run_gate_h(_FakeConn(508, ("2025", "2025E1")), "nc", "2025", [], True, "/venv", "nc", "/data", object())
    assert result.status == "pass"
    assert any("2 (2025, 2025E1)" in d for d in result.details)


def test_gate_h_import_fails_when_the_probed_session_has_no_row_after_the_import():
    with patch.object(vj, "scrape_jurisdiction_objects"), patch.object(vj, "stage_import_dir", return_value="/root"), patch.object(vj.subprocess, "run", return_value=_DONE):
        result = vj.run_gate_h(_FakeConn(508, ("2024",)), "nc", "2025", [], True, "/venv", "nc", "/data", object())
    assert result.status == "fail"
    assert "2025" in result.summary and "no LegislativeSession row" in result.summary


# ── gate I: vote keys must not repeat across sessions (OPEN-456, OPEN-397) ─────


def _write_vote(path, key, session, bill):
    import json

    path.write_text(json.dumps({"dedupe_key": key, "legislative_session": session, "bill_identifier": bill}))
    return str(path)


def test_vote_key_collision_found_across_sessions(tmp_path):
    a = _write_vote(tmp_path / "vote_event_a.json", "roll-call-7", "2025", "HB 1")
    b = _write_vote(tmp_path / "vote_event_b.json", "roll-call-7", "2025E1", "HB 1")
    collisions, unreadable = vj.find_vote_key_collisions([a, b])
    assert collisions == {"roll-call-7": [("2025", "HB 1"), ("2025E1", "HB 1")]}
    assert unreadable == []


def test_vote_key_collision_found_across_bills_in_one_session(tmp_path):
    a = _write_vote(tmp_path / "vote_event_a.json", "pdf-url", "194th", "S1")
    b = _write_vote(tmp_path / "vote_event_b.json", "pdf-url", "194th", "H2")
    assert list(vj.find_vote_key_collisions([a, b])[0]) == ["pdf-url"]


def test_vote_key_repeated_on_the_same_session_and_bill_is_not_a_collision(tmp_path):
    a = _write_vote(tmp_path / "vote_event_a.json", "k", "2025", "HB 1")
    b = _write_vote(tmp_path / "vote_event_b.json", "k", "2025", "HB 1")
    assert vj.find_vote_key_collisions([a, b]) == ({}, [])


def test_votes_without_a_key_are_ignored_and_unreadable_files_are_reported(tmp_path):
    a = _write_vote(tmp_path / "vote_event_a.json", None, "2025", "HB 1")
    b = _write_vote(tmp_path / "vote_event_b.json", "", "2025E1", "HB 1")
    bad = tmp_path / "vote_event_c.json"
    bad.write_text("{not json")
    missing = str(tmp_path / "missing.json")
    assert vj.find_vote_key_collisions([a, b, str(bad), missing]) == ({}, [str(bad), missing])


def _fake_gate_d(votes_by_session, status="pass"):
    """A run_gate_d stand-in that writes each session's votes into the datadir it is given."""
    def fake(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None):
        import os

        os.makedirs(datadir, exist_ok=True)
        for i, (key, bill) in enumerate(votes_by_session.get(session, [])):
            _write_vote(__import__("pathlib").Path(datadir) / f"vote_event_{i}.json", key, session, bill)
        return vj.GateResult("D", True, status, "x"), [], None
    return fake


def _probe_votes(tmp_path, votes):
    import pathlib

    d = pathlib.Path(tmp_path) / "_probe" / "nc"
    d.mkdir(parents=True)
    for i, (key, session, bill) in enumerate(votes):
        _write_vote(d / f"vote_event_{i}.json", key, session, bill)


def test_gate_i_passes_with_a_single_active_session(tmp_path):
    result = vj.run_gate_i(object(), "nc", "2025", ["2025"], 5, str(tmp_path))
    assert result.status == "pass" and result.blocking is True


def test_gate_i_fails_when_a_key_repeats_in_another_session(tmp_path):
    _probe_votes(tmp_path, [("roll-call-7", "2025", "HB 1")])
    fake = _fake_gate_d({"2025E1": [("roll-call-7", "HB 9")]})
    with patch.object(vj, "run_gate_d", side_effect=fake):
        result = vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 5, str(tmp_path))
    assert result.status == "fail"
    assert any("roll-call-7" in d for d in result.details)


def test_gate_i_passes_when_keys_differ_across_sessions(tmp_path):
    _probe_votes(tmp_path, [("2025-roll-call-7", "2025", "HB 1")])
    fake = _fake_gate_d({"2025E1": [("2025E1-roll-call-7", "HB 9")]})
    with patch.object(vj, "run_gate_d", side_effect=fake):
        result = vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 5, str(tmp_path))
    assert result.status == "pass"


def test_gate_i_is_inconclusive_when_another_session_cannot_be_sampled(tmp_path):
    _probe_votes(tmp_path, [("k", "2025", "HB 1")])
    with patch.object(vj, "run_gate_d", side_effect=_fake_gate_d({}, status="fail")):
        result = vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 5, str(tmp_path))
    assert result.status == "warn"


def test_gate_i_is_inconclusive_when_the_sample_has_no_vote_events(tmp_path):
    (__import__("pathlib").Path(tmp_path) / "_probe" / "nc").mkdir(parents=True)
    with patch.object(vj, "run_gate_d", side_effect=_fake_gate_d({})):
        result = vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 5, str(tmp_path))
    assert result.status == "warn"


def test_gate_i_is_inconclusive_when_a_vote_file_cannot_be_read(tmp_path):
    _probe_votes(tmp_path, [("2025-k", "2025", "HB 1")])
    (__import__("pathlib").Path(tmp_path) / "_probe" / "nc" / "vote_event_bad.json").write_text("{not json")
    fake = _fake_gate_d({"2025E1": [("2025E1-k", "HB 9")]})
    with patch.object(vj, "run_gate_d", side_effect=fake):
        result = vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 5, str(tmp_path))
    assert result.status == "warn"
    assert any("vote_event_bad.json" in d for d in result.details)


def test_gate_i_samples_at_most_the_capped_number_of_other_sessions(tmp_path):
    _probe_votes(tmp_path, [("k", "2025", "HB 1")])
    seen = []

    def fake(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None):
        seen.append(session)
        return vj.GateResult("D", True, "pass", "x"), [], None

    with patch.object(vj, "run_gate_d", side_effect=fake):
        vj.run_gate_i(object(), "nc", "2025", ["2025", "a", "b", "c", "d"], 5, str(tmp_path))
    assert seen == ["a", "b"]


def test_classify_gate_i_failure_is_yellow_and_inconclusive_is_not_green():
    base = [vj.GateResult("A", True, "pass", "x")]
    assert vj.classify_probe(base + [vj.GateResult("I", True, "fail", "x")]) == "yellow"
    assert vj.classify_probe(base + [vj.GateResult("I", True, "warn", "x")]) == "yellow"
    assert vj.classify_probe(base + [vj.GateResult("I", True, "pass", "x")]) == "green"


# ── OPEN-261: gate J, unresolved voter attribution ─────────────────────────────


class _FakeVoterCursor:
    def __init__(self, total, unresolved, top_names=None):
        self.total = total
        self.unresolved = unresolved
        self.top_names = top_names or []
        self.executed = []

    def execute(self, sql, params=None):
        self.executed.append((sql, params))

    def fetchone(self):
        return (self.total, self.unresolved)

    def fetchall(self):
        return self.top_names


class _FakeVoterConn:
    def __init__(self, total, unresolved, top_names=None):
        self._cursor = _FakeVoterCursor(total, unresolved, top_names)

    def cursor(self):
        return self._cursor


def test_gate_j_is_advisory_and_not_blocking():
    conn = _FakeVoterConn(100, 0)
    result = vj.run_gate_j(conn, "fl", "2026", ["2026"])
    assert result.gate == "J" and result.blocking is False


def test_gate_j_passes_when_nothing_is_unresolved():
    conn = _FakeVoterConn(100, 0)
    result = vj.run_gate_j(conn, "fl", "2026", ["2026"])
    assert result.status == "pass"
    assert "0/100" in result.summary


def test_gate_j_warns_and_lists_top_offending_names_when_unresolved_rows_exist():
    conn = _FakeVoterConn(100, 10, [("Smith", 7), ("Jones", 3)])
    result = vj.run_gate_j(conn, "fl", "2026", ["2026"])
    assert result.status == "warn"
    assert "10/100" in result.summary and "10.0%" in result.summary
    assert any("Smith" in d and "7" in d for d in result.details)
    assert any("Jones" in d and "3" in d for d in result.details)


def test_gate_j_skips_when_the_sample_has_no_personvote_rows():
    conn = _FakeVoterConn(0, 0)
    result = vj.run_gate_j(conn, "fl", "2026", ["2026"])
    assert result.status == "skip"
    assert "nothing to resolve" in result.summary


def test_gate_j_skips_instead_of_crashing_when_no_session_was_found():
    # IL, IN, NY and VI had no session (the Fargate scrape failed first): session=None reached the join
    # of sampled sessions and raised TypeError, which ended the whole Mac half with no report (OPEN-472).
    conn = _FakeVoterConn(0, 0)
    for active in ([], ["2026"]):
        result = vj.run_gate_j(conn, "il", None, active)
        assert (result.gate, result.blocking, result.status) == ("J", False, "skip")
        assert "no session" in result.summary
    assert conn._cursor.executed == []  # nothing was queried


def test_gate_j_samples_at_most_the_capped_number_of_other_sessions():
    conn = _FakeVoterConn(0, 0)
    vj.run_gate_j(conn, "nc", "2025", ["2025", "a", "b", "c", "d"])
    _sql, params = conn._cursor.executed[0]
    assert params[1] == ["2025", "a", "b"]


def test_gate_j_sorts_after_gate_i_in_gate_order():
    assert vj.GATE_ORDER["J"] > vj.GATE_ORDER["I"]


def test_classify_gate_j_warn_is_yellow_via_advisory_warn_path():
    base = [vj.GateResult("A", True, "pass", "x")]
    assert vj.classify_probe(base + [vj.GateResult("J", False, "warn", "x")]) == "yellow"
    assert vj.classify_probe(base + [vj.GateResult("J", False, "pass", "x")]) == "green"


def test_a_clean_probe_with_no_vote_rows_stays_green():
    # A brand-new state has no imported votes at probe time; that must not turn the probe yellow.
    empty = vj.run_gate_j(_FakeVoterConn(0, 0), "co", "2026A", ["2026A"])
    assert vj.classify_probe([vj.GateResult("A", True, "pass", "x"), empty]) == "green"


def _scratch_postgres():
    """A throwaway database on the dev Postgres server (own database, dropped afterwards), or None."""
    import uuid
    import psycopg2
    try:
        admin = psycopg2.connect("postgresql://openstates:openstates_dev@localhost:5433/postgres", connect_timeout=2)
    except psycopg2.OperationalError:
        return None
    admin.autocommit = True
    name = "gate_j_test_" + uuid.uuid4().hex[:8]
    admin.cursor().execute(f"CREATE DATABASE {name}")
    return admin, name


def test_gate_j_query_against_a_real_postgres_counts_only_named_unresolved_rows():
    # The fake-cursor tests above never run the SQL; this one does, so a changed WHERE/FILTER fails.
    psycopg2 = __import__("pytest").importorskip("psycopg2")
    made = _scratch_postgres()
    if made is None:
        __import__("pytest").skip("dev Postgres on :5433 is not reachable")
    admin, name = made
    try:
        conn = psycopg2.connect(f"postgresql://openstates:openstates_dev@localhost:5433/{name}")
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE opencivicdata_jurisdiction (id text PRIMARY KEY);
            CREATE TABLE opencivicdata_legislativesession (id int PRIMARY KEY, jurisdiction_id text, identifier text);
            CREATE TABLE opencivicdata_bill (id text PRIMARY KEY, legislative_session_id int);
            CREATE TABLE opencivicdata_voteevent (id text PRIMARY KEY, bill_id text);
            CREATE TABLE opencivicdata_personvote (id serial PRIMARY KEY, vote_event_id text, voter_name text, voter_id text);
        """)
        jid = vj.ocd_jurisdiction_id("co")
        cur.execute("INSERT INTO opencivicdata_jurisdiction VALUES (%s)", (jid,))
        cur.execute("INSERT INTO opencivicdata_legislativesession VALUES (1, %s, '2026A'), (2, %s, '2025A')", (jid, jid))
        cur.execute("INSERT INTO opencivicdata_bill VALUES ('b1', 1), ('b2', 2)")
        cur.execute("INSERT INTO opencivicdata_voteevent VALUES ('v1', 'b1'), ('v2', 'b2')")
        cur.execute("""INSERT INTO opencivicdata_personvote (vote_event_id, voter_name, voter_id) VALUES
            ('v1', 'Resolved Rep', 'p1'),
            ('v1', 'Garcia', NULL), ('v1', 'Garcia', NULL), ('v1', 'Smith', NULL),
            ('v1', NULL, NULL),
            ('v2', 'Other Session', NULL)""")
        result = vj.run_gate_j(conn, "co", "2026A", ["2026A"])
        # 5 rows in 2026A; 3 have a name and no voter_id (the nameless row and the resolved row do not count);
        # the 2025A row is outside the sample.
        assert result.status == "warn"
        assert "3/5" in result.summary
        assert any("Garcia" in d and "2" in d for d in result.details)
        assert not any("Other Session" in d for d in result.details)
        # A session with no rows is the empty case.
        assert vj.run_gate_j(conn, "co", "2027A", ["2027A"]).status == "skip"
        conn.close()
    finally:
        admin.cursor().execute(f"DROP DATABASE IF EXISTS {name} WITH (FORCE)")
        admin.close()


# ── OPEN-458: the probe on Fargate, and finishing its output on the Mac ───────


class _Args:
    def __init__(self, do_import=False, force_import=False):
        self.do_import = do_import
        self.force_import = force_import


_FARGATE_ENV = {"MEMORY_BUCKET": "bucket", "MEMORY_PREFIX": "dev-probe-co-20261030"}


def test_gate_result_round_trips_through_a_dict():
    g = vj.GateResult("D", True, "fail", "blocked", details=["x"], block_signature=True)
    back = vj.GateResult.from_dict(g.to_dict())
    assert (back.gate, back.blocking, back.status, back.summary, back.details, back.block_signature) == (
        "D", True, "fail", "blocked", ["x"], True,
    )


def test_fargate_refusal_allows_a_plain_probe_run():
    """"co" is not a tracked jurisdiction -- a brand-new onboarding candidate has no manifest
    entry yet, and that is exactly the case this probe exists to run against."""
    assert vj.fargate_refusal("co", _Args(), _FARGATE_ENV) is None


def test_fargate_refusal_refuses_michigan():
    """Against the real, checked-in jurisdictions.yaml: mi.waf.fargate_safe is false."""
    assert "mi" in vj.fargate_refusal("mi", _Args(), _FARGATE_ENV)


def test_fargate_refusal_does_not_refuse_florida_despite_sharing_the_cookie_provider_profile():
    """AC: the probe's refusal and the manifest agree for every state -- specifically, mi and fl
    share waf.profile: cookie_provider but must disagree on the Fargate refusal, because only mi's
    cookie requires the Mac's mint."""
    assert vj.fargate_refusal("fl", _Args(), _FARGATE_ENV) is None


def test_fargate_refusal_agrees_with_waf_fargate_safe_for_every_state_in_the_real_manifest():
    from validate_jurisdictions import load_and_validate

    manifest, problems = load_and_validate(vj.MANIFEST_PATH)
    assert not problems, problems
    for code, entry in manifest.items():
        refused = vj.fargate_refusal(code, _Args(), _FARGATE_ENV) is not None
        assert refused == (not entry["waf"]["fargate_safe"]), code


def test_fargate_refusal_fails_closed_when_the_manifest_is_missing(tmp_path, monkeypatch):
    """No manifest means fargate_safe cannot be checked for ANYONE, so every state is refused --
    not silently allowed. A quiet pass here is the exact "measured zero" failure class OPEN-188/
    OPEN-152/OPEN-153 already found once."""
    monkeypatch.setattr(vj, "MANIFEST_PATH", str(tmp_path / "does-not-exist.yaml"))
    refusal = vj.fargate_refusal("co", _Args(), _FARGATE_ENV)
    assert refusal is not None and "does not validate" in refusal


def test_fargate_refusal_fails_closed_when_the_manifest_does_not_validate(tmp_path, monkeypatch):
    import yaml

    from test_validate_jurisdictions import _valid_entry

    bad = _valid_entry()
    del bad["waf"]["fargate_safe"]  # schema-invalid: fargate_safe is required
    manifest_path = tmp_path / "jurisdictions.yaml"
    manifest_path.write_text(yaml.safe_dump({"mi": bad}))
    monkeypatch.setattr(vj, "MANIFEST_PATH", str(manifest_path))

    refusal = vj.fargate_refusal("mi", _Args(), _FARGATE_ENV)
    assert refusal is not None and "does not validate" in refusal


def test_fargate_refusal_refuses_import_and_force_import():
    assert "--import" in vj.fargate_refusal("co", _Args(do_import=True), _FARGATE_ENV)
    assert "--import" in vj.fargate_refusal("co", _Args(force_import=True), _FARGATE_ENV)


def test_fargate_refusal_needs_a_bucket_and_a_non_prod_prefix():
    assert "MEMORY_BUCKET" in vj.fargate_refusal("co", _Args(), {"MEMORY_PREFIX": "dev-x"})
    assert "MEMORY_PREFIX" in vj.fargate_refusal("co", _Args(), {"MEMORY_BUCKET": "b"})
    for prod in ("prod", "PROD", "/prod/", " prod ", "prod/probe", "Prod/dev-x"):
        assert "'prod'" in vj.fargate_refusal("co", _Args(), {"MEMORY_BUCKET": "b", "MEMORY_PREFIX": prod})


def test_main_refuses_a_bad_fargate_run_before_touching_the_scraper(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "prod")
    with patch("openstates.cli.update.get_jurisdiction", side_effect=AssertionError("must not load a scraper")):
        assert vj.main(["co", "--fargate"]) == vj.EXIT_REFUSED
        assert vj.main(["mi", "--fargate"]) == vj.EXIT_REFUSED


class _FakeS3:
    def __init__(self, fail=False):
        self.objects = {}
        self.fail = fail

    def put_object(self, Bucket, Key, Body):
        if self.fail:
            raise RuntimeError("AccessDenied")
        self.objects[(Bucket, Key)] = Body


def test_upload_probe_output_writes_the_report_result_and_sample_under_the_probe_prefix(tmp_path):
    import io
    import tarfile

    sample = tmp_path / "_probe" / "co"
    sample.mkdir(parents=True)
    (sample / "bill_1.json").write_text("{}")
    s3 = _FakeS3()
    keys = vj.upload_probe_output(s3, "bucket", "/dev-probe-co/", "co", "run1", "# report", {"a": 1}, str(tmp_path))
    assert keys == [
        "dev-probe-co/probe/co/run1/sample.tar.gz",
        "dev-probe-co/probe/co/run1/report.md",
        "dev-probe-co/probe/co/run1/result.json",
    ]
    assert s3.objects[("bucket", keys[1])] == b"# report"
    with tarfile.open(fileobj=io.BytesIO(s3.objects[("bucket", keys[0])]), mode="r:gz") as tar:
        assert "_probe/co/bill_1.json" in tar.getnames()


class _FailsOnSecondPut(_FakeS3):
    def put_object(self, Bucket, Key, Body):
        if len(self.objects) >= 1:
            raise RuntimeError("AccessDenied")
        super().put_object(Bucket, Key, Body)


def test_a_failed_upload_never_leaves_a_result_json_behind(tmp_path):
    """result.json is the sign that a run's upload finished; --from-dir will not start without it."""
    (tmp_path / "_probe" / "co").mkdir(parents=True)
    s3 = _FailsOnSecondPut()
    try:
        vj.upload_probe_output(s3, "bucket", "dev", "co", "run1", "r", {}, str(tmp_path))
    except RuntimeError:
        pass
    assert not any(key.endswith("result.json") for _bucket, key in s3.objects)


def test_upload_probe_output_skips_the_sample_when_nothing_was_scraped(tmp_path):
    s3 = _FakeS3()
    keys = vj.upload_probe_output(s3, "bucket", "dev", "co", "run1", "r", {}, str(tmp_path))
    assert [k.rsplit("/", 1)[1] for k in keys] == ["report.md", "result.json"]


def _fargate_env(monkeypatch, tmp_path):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-co-20261030")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.delenv("DATABASE_URL", raising=False)


def test_main_fargate_uploads_a_red_report_and_exits_zero_when_the_module_cannot_load(tmp_path, monkeypatch):
    """A failed scraper import is still a finding worth reading, and a task that exits non-zero
    would show up in ECS as a failure for what is a perfectly good probe result."""
    import json

    _fargate_env(monkeypatch, tmp_path)
    s3 = _FakeS3()
    with patch("openstates.cli.update.get_jurisdiction", side_effect=ModuleNotFoundError("No module named 'suds'")), \
            patch.object(vj, "_s3_client", return_value=s3):
        assert vj.main(["ga", "--fargate"]) == 0
    result = json.loads(s3.objects[("bucket", "dev-probe-co-20261030/probe/ga/run1/result.json")])
    assert result["classification"] == "red" and result["gates"][0]["gate"] == "A"
    assert "suds" in s3.objects[("bucket", "dev-probe-co-20261030/probe/ga/run1/report.md")].decode()


def test_main_fargate_exits_with_the_upload_code_when_the_upload_fails(tmp_path, monkeypatch):
    _fargate_env(monkeypatch, tmp_path)
    with patch("openstates.cli.update.get_jurisdiction", side_effect=ModuleNotFoundError("x")), \
            patch.object(vj, "_s3_client", return_value=_FakeS3(fail=True)):
        assert vj.main(["ga", "--fargate"]) == vj.EXIT_UPLOAD_FAILED


def _passing(gate, blocking=True):
    return vj.GateResult(gate, blocking, "pass", f"{gate} ok")


def test_main_fargate_never_connects_to_a_database_and_skips_the_database_gates(tmp_path, monkeypatch):
    import json

    _fargate_env(monkeypatch, tmp_path)
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:p@localhost/openstates_dev")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    s3 = _FakeS3()
    juris = type("J", (), {"name": "Colorado"})()
    gate_a = vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])
    def load_scraper(module_name):
        assert "DATABASE_URL" not in os.environ, "scraper code must not be able to read the database URL on Fargate"
        return juris, None

    def scrape_one_bill(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None):
        import pathlib

        d = pathlib.Path(scraped_data_dir) / "_probe" / st
        d.mkdir(parents=True)
        (d / "bill_1.json").write_text("{}")
        return _passing("D"), [], None

    with patch("openstates.cli.update.get_jurisdiction", side_effect=load_scraper), \
            patch.object(vj, "run_gate_a", return_value=gate_a), \
            patch.object(vj, "run_gate_b", return_value=_passing("B")), \
            patch.object(vj, "run_gate_d", side_effect=scrape_one_bill), \
            patch.object(vj, "run_gate_i", return_value=_passing("I")), \
            patch("psycopg2.connect", side_effect=AssertionError("Fargate must not connect to a database")), \
            patch.object(vj, "_s3_client", return_value=s3):
        assert vj.main(["co", "--fargate"]) == 0
    result = json.loads(s3.objects[("bucket", "dev-probe-co-20261030/probe/co/run1/result.json")])
    by_gate = {g["gate"]: g for g in result["gates"]}
    assert by_gate["H"]["status"] == "skip" and by_gate["G"]["status"] == "skip"
    assert by_gate["J"]["status"] == "skip"
    assert result["session"] == "2026A" and result["active_sessions"] == ["2026A"]
    assert list(result["sample_files"]) == [os.path.join("_probe", "co", "bill_1.json")]
    assert ("bucket", "dev-probe-co-20261030/probe/co/run1/sample.tar.gz") in s3.objects
    report = s3.objects[("bucket", "dev-probe-co-20261030/probe/co/run1/report.md")].decode()
    assert "Ran on Fargate" in report and "--from-dir" in report


# ── --from-dir: the Mac-side half ────────────────────────────────────────────


def _downloaded_folder(tmp_path, st="nc", gates=None, session="2025", active=("2025", "2025E1")):
    import json
    import pathlib

    root = pathlib.Path(tmp_path)
    (root / "_probe" / st).mkdir(parents=True)
    gates = gates if gates is not None else [
        vj.GateResult("A", True, "pass", "fargate A", details=["active: 2025, 2025E1"]),
        vj.GateResult("B", True, "pass", "fargate B"),
        vj.GateResult("D", True, "pass", "fargate D"),
    ]
    (root / "result.json").write_text(json.dumps({
        "state": st, "run_id": "run1", "run_at": "2026-10-30T16:00:00+00:00", "session": session,
        "active_sessions": list(active), "sample_files": vj.sample_manifest(str(root)),
        "gates": [g.to_dict() for g in gates],
    }))
    return root


def _seal(root):
    """Record the sample as it now stands, as a finished Fargate run would have."""
    import json

    payload = json.loads((root / "result.json").read_text())
    payload["sample_files"] = vj.sample_manifest(str(root))
    (root / "result.json").write_text(json.dumps(payload))


def test_load_fargate_payload_reads_the_gates_back(tmp_path):
    root = _downloaded_folder(tmp_path)
    payload = vj.load_fargate_payload(str(root), "nc")
    assert [g.gate for g in payload["gates"]] == ["A", "B", "D"]
    assert payload["session"] == "2025"


def test_load_fargate_payload_explains_each_missing_piece(tmp_path):
    import pytest

    with pytest.raises(ValueError, match="result.json"):
        vj.load_fargate_payload(str(tmp_path), "nc")
    root = _downloaded_folder(tmp_path / "x")
    with pytest.raises(ValueError, match="not 'co'"):
        vj.load_fargate_payload(str(root), "co")
    import shutil

    shutil.rmtree(root / "_probe")
    with pytest.raises(ValueError, match="un-tar"):
        vj.load_fargate_payload(str(root), "nc")


def _sample_session(root, name, votes, with_bill=True):
    d = root / "_probe" / name
    d.mkdir(parents=True, exist_ok=True)
    if with_bill:
        (d / "bill_1.json").write_text("{}")
    for i, (key, session, bill) in enumerate(votes):
        _write_vote(d / f"vote_event_{i}.json", key, session, bill)


def test_load_fargate_payload_refuses_a_sample_that_is_not_the_one_the_run_produced(tmp_path):
    """Two probes of the same state un-tarred into one folder would leave the first run's files
    beside the second's: the gates would then judge a mix under the second run's A, B and D."""
    import pytest

    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _seal(root)
    vj.load_fargate_payload(str(root), "nc")  # untouched: accepted

    (root / "_probe" / "nc" / "bill_old_run.json").write_text("{}")
    with pytest.raises(ValueError, match="1 unexpected"):
        vj.load_fargate_payload(str(root), "nc")
    (root / "_probe" / "nc" / "bill_old_run.json").unlink()

    (root / "_probe" / "nc" / "vote_event_0.json").write_text('{"dedupe_key": "changed"}')
    with pytest.raises(ValueError, match="1 changed"):
        vj.load_fargate_payload(str(root), "nc")
    _write_vote(root / "_probe" / "nc" / "vote_event_0.json", "k", "2025", "HB 1")

    (root / "_probe" / "nc" / "bill_1.json").unlink()
    with pytest.raises(ValueError, match="1 file\\(s\\) missing"):
        vj.load_fargate_payload(str(root), "nc")


def test_load_fargate_payload_ignores_the_files_a_mac_import_writes_into_the_folder(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _seal(root)
    (root / "_probe" / "nc" / "jurisdiction_x.json").write_text("{}")
    (root / "_probe" / "_import" / "nc").mkdir(parents=True)
    (root / "_probe" / "_import" / "nc" / "bill_1.json").write_text("{}")
    vj.load_fargate_payload(str(root), "nc")  # a second --from-dir --import run on the same folder


def test_load_fargate_payload_refuses_a_result_with_no_sample_list_or_bad_gates(tmp_path):
    import json
    import pytest

    root = _downloaded_folder(tmp_path)
    good = json.loads((root / "result.json").read_text())

    def write(**changes):
        (root / "result.json").write_text(json.dumps({**good, **changes}))

    write(sample_files=None)
    with pytest.raises(ValueError, match="lists no sample files"):
        vj.load_fargate_payload(str(root), "nc")
    write(gates=good["gates"][:2])
    with pytest.raises(ValueError, match="exactly one gate D"):
        vj.load_fargate_payload(str(root), "nc")
    write(gates=good["gates"] + [good["gates"][0]])
    with pytest.raises(ValueError, match="exactly one gate A"):
        vj.load_fargate_payload(str(root), "nc")
    write(gates=[{**good["gates"][0], "status": "great"}] + good["gates"][1:])
    with pytest.raises(ValueError, match="malformed gate result"):
        vj.load_fargate_payload(str(root), "nc")
    write(gates=[{"gate": "A"}] + good["gates"][1:])
    with pytest.raises(ValueError, match="malformed gate result"):
        vj.load_fargate_payload(str(root), "nc")


def test_gate_i_from_dir_fails_when_a_key_repeats_across_downloaded_sessions(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("roll-call-7", "2025", "HB 1")])
    _sample_session(root, "nc-session-2025E1", [("roll-call-7", "2025E1", "HB 9")])
    result = vj.run_gate_i_from_dir("nc", "2025", ["2025", "2025E1"], str(root))
    assert result.status == "fail" and any("roll-call-7" in d for d in result.details)


def test_gate_i_from_dir_passes_when_keys_differ_and_does_not_scrape(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("2025-k", "2025", "HB 1")])
    _sample_session(root, "nc-session-2025E1", [("2025E1-k", "2025E1", "HB 9")])
    with patch.object(vj, "run_gate_d", side_effect=AssertionError("must not scrape")):
        assert vj.run_gate_i_from_dir("nc", "2025", ["2025", "2025E1"], str(root)).status == "pass"


def test_gate_i_from_dir_is_inconclusive_when_another_session_was_not_sampled(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    assert vj.run_gate_i_from_dir("nc", "2025", ["2025", "2025E1"], str(root)).status == "warn"
    _sample_session(root, "nc-session-2025E1", [], with_bill=False)  # a folder with no bills is not a sample
    assert vj.run_gate_i_from_dir("nc", "2025", ["2025", "2025E1"], str(root)).status == "warn"


def test_gate_i_from_dir_passes_with_a_single_active_session(tmp_path):
    root = _downloaded_folder(tmp_path, active=("2025",))
    assert vj.run_gate_i_from_dir("nc", "2025", ["2025"], str(root)).status == "pass"


def test_gate_i_from_dir_compares_at_most_the_capped_number_of_other_sessions(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _sample_session(root, "nc-session-a", [("a", "a", "HB 1")])
    _sample_session(root, "nc-session-b", [("b", "b", "HB 1")])
    _sample_session(root, "nc-session-c", [("k", "c", "HB 1")])  # would collide, but is past the cap
    result = vj.run_gate_i_from_dir("nc", "2025", ["2025", "a", "b", "c"], str(root))
    assert result.status == "pass"


def test_main_from_dir_reads_gates_a_b_d_from_the_fargate_run_and_runs_the_rest_here(tmp_path, monkeypatch):
    root = _downloaded_folder(tmp_path / "dl")
    _sample_session(root, "nc", [("roll-call-7", "2025", "HB 1")])
    _sample_session(root, "nc-session-2025E1", [("roll-call-7", "2025E1", "HB 9")])
    _seal(root)
    notes = tmp_path / "notes"
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    never = AssertionError("a --from-dir run must not scrape or re-run a Fargate gate")
    with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "NC"})(), None)), \
            patch.object(vj, "run_gate_a", side_effect=never), patch.object(vj, "run_gate_b", side_effect=never), \
            patch.object(vj, "run_gate_d", side_effect=never), patch.object(vj, "run_gate_i", side_effect=never):
        code = vj.main(["nc", "--from-dir", str(root), "--notes-dir", str(notes), "--people-dir", str(tmp_path)])
    report = next(notes.glob("nc-onboarding-probe-*.md")).read_text()
    assert "| A | yes | PASS | fargate A |" in report and "| D | yes | PASS | fargate D |" in report
    assert "| I | yes | FAIL |" in report and "roll-call-7" in report
    assert "| J | no | SKIP |" in report  # no DATABASE_URL in this test
    assert "come from the Fargate run run1" in report
    assert code == vj.exit_code_for_classification("yellow")


def test_main_from_dir_refuses_a_folder_that_is_not_a_probe_download(tmp_path):
    assert vj.main(["nc", "--from-dir", str(tmp_path)]) == vj.EXIT_REFUSED


def test_gate_h_import_fails_plainly_when_the_scraper_module_could_not_be_loaded_here():
    result = vj.run_gate_h(_FakeConn(people=3), "nc", "2025", [], True, "/venv", "nc", "/tmp/x", None)
    assert result.status == "fail" and "could not be loaded on this machine" in result.summary


def test_dockerfile_copies_the_probe_into_the_scrapers_image():
    """The probe runs on Fargate only if the image carries it; a file missing from this COPY
    line is a runtime 'No such file' on the task, found only after a deploy."""
    text = open(os.path.join(_HERE, "Dockerfile")).read()
    copy_line = next(line for line in text.splitlines() if line.startswith("COPY cloud_collector.py"))
    assert "verify-jurisdiction" in copy_line.split()


# ── OPEN-459: the sample limit counts bills, with a cap on everything ────────


class _Obj:
    def __init__(self, kind, name):
        self._type = kind
        self.name = name


def _scrape_of(*groups):
    """A scraper's output the way the real ones yield it: each bill's votes first, then the bill."""
    for votes, bill in groups:
        for i in range(votes):
            yield _Obj("vote_event", f"{bill}-v{i}")
        yield _Obj("bill", bill)


def _capped(groups, max_bills, max_objects):
    tally = {}
    kept = list(vj.cap_scrape_output(_scrape_of(*groups), max_bills, max_objects, tally))
    return kept, tally


def test_the_limit_counts_bills_not_objects():
    """Colorado's 20 objects were 1 bill and 19 votes; the limit must be 20 bills."""
    kept, tally = _capped([(5, f"HB{i}") for i in range(30)], max_bills=3, max_objects=1000)
    assert [o.name for o in kept if o._type == "bill"] == ["HB0", "HB1", "HB2"]
    assert (tally["bills"], tally["votes"], tally["objects"]) == (3, 15, 18)
    assert tally["stopped_by"] == "bill limit"


def test_each_kept_bill_keeps_all_its_votes_and_no_later_bill_leaks_votes():
    kept, _tally = _capped([(2, "HB1"), (3, "HB2"), (4, "HB3")], max_bills=2, max_objects=1000)
    assert [o.name for o in kept] == ["HB1-v0", "HB1-v1", "HB1", "HB2-v0", "HB2-v1", "HB2-v2", "HB2"]


def test_a_bill_group_that_would_pass_the_object_cap_is_dropped_whole():
    kept, tally = _capped([(2, "HB1"), (50, "HB2"), (1, "HB3")], max_bills=10, max_objects=10)
    assert [o.name for o in kept] == ["HB1-v0", "HB1-v1", "HB1"]
    assert tally["stopped_by"] == "object cap" and tally["bills"] == 1
    assert not any(o.name.startswith("HB2") for o in kept)  # no orphaned votes of a bill that is not there




def _scrape_of_generators(*groups):
    """Minnesota's shape (OPEN-1168): scrape() does `yield self.get_bill_info(...)`, one generator per bill."""
    for votes, bill in groups:
        yield _scrape_of((votes, bill))


def test_yielded_generators_are_flattened_like_core_does():
    groups = [(2, "HB1"), (3, "HB2"), (1, "HB3")]
    flat, flat_tally = _capped(groups, max_bills=10, max_objects=1000)
    tally = {}
    kept = list(vj.cap_scrape_output(_scrape_of_generators(*groups), 10, 1000, tally))
    assert [o.name for o in kept] == [o.name for o in flat] and len(kept) == 9
    assert (tally["bills"], tally["votes"], tally["objects"]) == (3, 6, 9) == (
        flat_tally["bills"], flat_tally["votes"], flat_tally["objects"])
    assert tally["stopped_by"] == "scraper finished"


def test_generator_shaped_scraper_still_obeys_the_bill_limit_and_object_cap():
    tally = {}
    kept = list(vj.cap_scrape_output(_scrape_of_generators(*[(1, f"HB{i}") for i in range(30)]), 3, 1000, tally))
    assert [o.name for o in kept if o._type == "bill"] == ["HB0", "HB1", "HB2"] and tally["stopped_by"] == "bill limit"
    tally = {}
    kept = list(vj.cap_scrape_output(_scrape_of_generators((2, "HB1"), (50, "HB2")), 10, 10, tally))
    assert [o.name for o in kept] == ["HB1-v0", "HB1-v1", "HB1"] and tally["stopped_by"] == "object cap"


def test_a_plain_yield_scraper_and_empty_objects_behave_as_before():
    tally = {}
    source = [None, [], _Obj("bill", "HB1"), _Obj("bill", "HB2")]
    kept = list(vj.cap_scrape_output(iter(source), 10, 100, tally))
    assert [o.name for o in kept] == ["HB1", "HB2"] and tally["bills"] == 2
    assert list(vj.cap_scrape_output(None, 10, 100, {})) == []


def test_a_scraper_that_finishes_early_is_reported_as_finished():
    kept, tally = _capped([(1, "HB1"), (1, "HB2")], max_bills=20, max_objects=1000)
    assert len(kept) == 4 and tally["stopped_by"] == "scraper finished" and tally["bills"] == 2




class _FakeBillScraper:
    """Stands in for a bills scraper: writes what it is handed, the way do_scrape does."""

    output = []

    def __init__(self, juris, datadir, strict_validation=False):
        self.datadir = datadir
        self.scrape = lambda session=None: iter(_FakeBillScraper.output)

    def do_scrape(self, **kwargs):
        import json
        import os

        for i, obj in enumerate(self.scrape(**kwargs)):
            with open(os.path.join(self.datadir, f"{obj._type}_{i}.json"), "w") as f:
                json.dump({"name": obj.name}, f)
        return {}


def _gate_d(tmp_path, output, sample_bills, max_objects):
    _FakeBillScraper.output = output
    juris = type("J", (), {"scrapers": {"bills": _FakeBillScraper}})()
    return vj.run_gate_d(juris, "zz", "2026", sample_bills, str(tmp_path), max_objects=max_objects)


def test_gate_d_stops_after_the_bill_limit_and_reports_bills_and_votes(tmp_path):
    result, files, _report = _gate_d(tmp_path, list(_scrape_of(*[(3, f"HB{i}") for i in range(10)])), 4, 1000)
    assert result.status == "pass" and len(files) == 4
    assert "dry scrape OK: 4 bill(s)" in result.summary  # the headline counts bills, as the limit does
    sample_line = next(d for d in result.details if d.startswith("sample:"))
    assert "4 bill(s) and 12 vote event(s)" in sample_line and "stopped by: bill limit" in sample_line


def test_gate_d_stops_at_the_object_cap_and_says_so(tmp_path):
    result, files, _report = _gate_d(tmp_path, list(_scrape_of(*[(20, f"HB{i}") for i in range(10)])), 10, 50)
    assert len(files) == 2
    assert any("stopped by: object cap" in d for d in result.details)




def test_gate_i_hands_the_object_cap_to_each_session_it_samples(tmp_path):
    _probe_votes(tmp_path, [("k", "2025", "HB 1")])
    seen = []

    def fake(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None):
        seen.append((session, sample, max_objects))
        return vj.GateResult("D", True, "pass", "x"), [], None

    with patch.object(vj, "run_gate_d", side_effect=fake):
        vj.run_gate_i(object(), "nc", "2025", ["2025", "2025E1"], 7, str(tmp_path), max_objects=123)
    assert seen == [("2025E1", 7, 123)]


def test_main_hands_the_sample_limits_to_gate_d_and_records_them(tmp_path, monkeypatch):
    import json

    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    s3 = _FakeS3()
    seen = {}

    def fake_d(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None):
        seen.update(sample=sample, max_objects=max_objects)
        return _passing("D"), [], None

    gate_a = vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])
    with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
            patch.object(vj, "run_gate_a", return_value=gate_a), patch.object(vj, "run_gate_b", return_value=_passing("B")), \
            patch.object(vj, "run_gate_d", side_effect=fake_d), patch.object(vj, "run_gate_i", return_value=_passing("I")), \
            patch.object(vj, "_s3_client", return_value=s3):
        assert vj.main(["co", "--fargate", "--sample-bills", "7", "--max-objects", "150"]) == 0
    assert seen == {"sample": 7, "max_objects": 150}
    result = json.loads(s3.objects[("bucket", "dev-probe-x/probe/co/run1/result.json")])
    assert result["sample_bills"] == 7 and result["max_objects"] == 150


class _Pulled:
    """An iterator that counts how many objects were asked of it: the cap must bound this, not only the output."""

    def __init__(self, objects):
        self._it = iter(objects)
        self.pulled = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.pulled += 1
        return next(self._it)


def _endless_votes():
    i = 0
    while True:
        yield _Obj("vote_event", f"v{i}")
        i += 1


def test_a_stream_of_votes_with_no_bill_stops_at_the_cap_instead_of_running_on():
    source, tally = _Pulled(_endless_votes()), {}
    assert list(vj.cap_scrape_output(source, 5, 50, tally)) == []
    assert source.pulled <= 51 and tally["stopped_by"] == "object cap"


def test_a_bill_whose_votes_alone_pass_the_cap_is_not_pulled_in_full():
    source, tally = _Pulled(_scrape_of((500, "HB1"))), {}
    assert list(vj.cap_scrape_output(source, 5, 20, tally)) == []
    assert source.pulled <= 21 and tally["bills"] == 0


def test_a_later_group_over_the_cap_is_cut_off_after_the_cap_and_earlier_bills_are_kept():
    source, tally = _Pulled(_scrape_of((2, "HB1"), (500, "HB2"))), {}
    kept = list(vj.cap_scrape_output(source, 5, 10, tally))
    assert [o.name for o in kept] == ["HB1-v0", "HB1-v1", "HB1"]
    assert source.pulled <= 11 and tally["stopped_by"] == "object cap"


class _CoreLikeBillScraper(_FakeBillScraper):
    """Like core's do_scrape: a scrape that wrote nothing raises ScrapeError 'no objects returned' (New Jersey, OPEN-1168)."""

    def do_scrape(self, **kwargs):
        if not list(self.scrape(**kwargs)):
            raise RuntimeError("ScrapeError stand-in: no objects returned from NJBillScraper scrape")
        return super().do_scrape(**kwargs)


def test_gate_d_shows_its_own_cap_message_not_cores_no_objects_returned(tmp_path):
    _FakeBillScraper.output = list(_scrape_of((100, "HB1")))
    juris = type("J", (), {"scrapers": {"bills": _CoreLikeBillScraper}})()
    result, files, _r = vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path), max_objects=10)
    assert files == [] and result.status == "warn"
    assert result.summary.startswith("cap reached before the first bill (10 objects held)")
    assert "no objects returned" not in result.summary and vj.classify_probe([result]) == "yellow"


def test_gate_d_a_real_scraper_error_is_still_a_failure_when_the_cap_was_reached(tmp_path):
    class Boom(_FakeBillScraper):
        def do_scrape(self, **kwargs):
            list(self.scrape(**kwargs))
            raise ValueError("site refused")
    _FakeBillScraper.output = list(_scrape_of((100, "HB1")))
    juris = type("J", (), {"scrapers": {"bills": Boom}})()
    result, _f, _r = vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path), max_objects=10)
    assert result.status == "fail" and "site refused" in result.summary


def test_gate_d_warns_plainly_when_the_cap_is_reached_before_the_first_bill(tmp_path):
    result, files, _report = _gate_d(tmp_path, list(_scrape_of((100, "HB1"))), 5, 10)
    assert files == [] and result.status == "warn"
    assert "raise --max-objects" in result.summary and "before the first bill" in result.summary
    assert vj.classify_probe([result]) == "yellow"  # inconclusive, not the red of a state that cannot be scraped


def test_every_repo_module_the_probe_imports_is_copied_into_the_image():
    # The probe runs on Fargate from the Dockerfile's COPY line; a module it imports that is not copied
    # there makes the next image's probe fail to start (OPEN-445's qa_primitives.py nearly did).
    import ast
    import re
    with open(os.path.join(_HERE, "verify-jurisdiction")) as f:
        tree = ast.parse(f.read())
    imported = {n.split(".")[0] for node in ast.walk(tree)
                for n in ([a.name for a in node.names] if isinstance(node, ast.Import)
                          else [node.module] if isinstance(node, ast.ImportFrom) and node.module else [])}
    local = {m for m in imported if os.path.exists(os.path.join(_HERE, m + ".py"))}
    with open(os.path.join(_HERE, "Dockerfile")) as f:
        copy_lines = [l for l in f.read().splitlines() if l.startswith("COPY ") and "verify-jurisdiction" in l.split()]
    assert len(copy_lines) == 1
    copied = set(copy_lines[0].split()[1:-1])
    assert {m + ".py" for m in local} <= copied, sorted({m + ".py" for m in local} - copied)


# ── a crashing gate still gives a report (OPEN-470) ───────────────────────────


class _GeneratorSessions:
    """Vermont's scraper returns its session list as a generator (OPEN-470)."""

    def __init__(self, sessions):
        self._sessions = sessions

    def get_session_list(self):
        return (s for s in self._sessions)


def test_gate_a_counts_a_generator_session_list_instead_of_crashing():
    with patch("openstates.cli.update.check_session_list", return_value=["2026"]):
        result = vj.run_gate_a(_GeneratorSessions(["2025", "2026"]), "vt")
    assert result.status == "pass"
    assert result.summary == "2 scraped session(s), 1 active"


def test_gate_a_fails_on_an_empty_generator_session_list():
    # A generator is always truthy, so before list() an empty one skipped the "no sessions" failure.
    result = vj.run_gate_a(_GeneratorSessions([]), "vt")
    assert result.status == "fail"
    assert "no sessions" in result.summary


# ── gate A names the sessions the site lists that ours lacks, and the reverse (OPEN-1123) ──────────────────────


class _SiteSessions:
    """A scraper stand-in: the site's list, and our list as core's check_session_list() reads it."""

    def __init__(self, site, ours, ignored=(), scraped_names=None):
        self._site = site
        self.legislative_sessions = [
            {"identifier": i, **({"_scraped_name": scraped_names[i]} if scraped_names and i in scraped_names else {})}
            for i in ours
        ]
        self.ignored_scraped_sessions = list(ignored)

    def get_session_list(self):
        return list(self._site)


def test_gate_a_names_a_site_session_our_list_lacks_even_when_the_check_fails():
    from openstates.cli.update import CommandError

    with patch("openstates.cli.update.check_session_list", side_effect=CommandError("Session(s) 2027 were reported")):
        result = vj.run_gate_a(_SiteSessions(["2026", "2027"], ["2026"]), "xx")
    assert result.status == "fail"
    assert "site lists, our scraper's list lacks: 2027" in result.details
    assert "our list has, the site does not list: none" in result.details


def test_gate_a_names_what_our_list_has_that_the_site_does_not_list_on_a_pass():
    with patch("openstates.cli.update.check_session_list", return_value={"2026"}):
        result = vj.run_gate_a(_SiteSessions(["2026"], ["2026", "2027"]), "xx")
    assert result.status == "pass"
    assert result.summary == "1 scraped session(s), 1 active"
    assert "site lists, our scraper's list lacks: none" in result.details
    assert "our list has, the site does not list: 2027" in result.details
    assert result.details[0] == "active: 2026"  # the line that was always there is unchanged


def test_gate_a_diff_uses_the_scraped_name_and_the_ignored_sessions_like_core():
    site = ["2026 Regular Session", "2025 Special"]
    with patch("openstates.cli.update.check_session_list", return_value={"2026"}):
        result = vj.run_gate_a(
            _SiteSessions(site, ["2026"], ignored=["2025 Special"], scraped_names={"2026": "2026 Regular Session"}), "xx")
    assert "site lists, our scraper's list lacks: none" in result.details
    assert "our list has, the site does not list: none" in result.details


def test_gate_a_diff_lists_several_names_sorted():
    lines = vj.session_diff_lines(_SiteSessions(["2028", "2027", "2026"], ["2026", "2025", "2024"]), ["2028", "2027", "2026"])
    assert lines == ["site lists, our scraper's list lacks: 2027, 2028", "our list has, the site does not list: 2024, 2025"]


def test_gate_a_says_so_when_the_scraper_has_no_site_session_list():
    class NoList:
        legislative_sessions = [{"identifier": "2026"}]

        def get_session_list(self):
            raise NotImplementedError()

    result = vj.run_gate_a(NoList(), "xx")
    assert result.status == "fail"
    assert any("no site session list" in d for d in result.details)


def test_gate_a_diff_reaches_the_report_and_result_json_as_names_only():
    with patch("openstates.cli.update.check_session_list", return_value={"2026"}):
        gate = vj.run_gate_a(_SiteSessions(["2026", "2027"], ["2026"]), "xx")
    d = gate.to_dict()
    assert "site lists, our scraper's list lacks: 2027" in d["details"]
    assert vj.GateResult.from_dict(d).details == gate.details


def test_guarded_turns_a_raising_gate_into_a_failed_gate_that_names_the_error():
    def boom():
        raise ModuleNotFoundError("No module named 'MySQLdb'")

    result = vj.guarded("D", True, boom)
    assert (result.gate, result.blocking, result.status) == ("D", True, "fail")
    assert "gate D crashed" in result.summary and "MySQLdb" in result.summary
    assert vj.guarded("F", False, lambda: "fine") == "fine"


def test_main_still_writes_the_report_when_gate_d_crashes(tmp_path, monkeypatch):
    """California's scraper builds a MySQL connection when it is created: gate D raised out of
    main() and the Fargate task wrote no result.json at all."""
    import json

    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    s3 = _FakeS3()
    gate_a = vj.GateResult("A", True, "pass", "ok", details=["active: 2026"])
    with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
            patch.object(vj, "run_gate_a", return_value=gate_a), patch.object(vj, "run_gate_b", return_value=_passing("B")), \
            patch.object(vj, "run_gate_d", side_effect=ModuleNotFoundError("No module named 'MySQLdb'")), \
            patch.object(vj, "_s3_client", return_value=s3):
        code = vj.main(["ca", "--fargate"])
    assert code == 0  # a Fargate task exits 0 once its output is uploaded, whatever the colour
    result = json.loads(s3.objects[("bucket", "dev-probe-x/probe/ca/run1/result.json")])
    d = next(g for g in result["gates"] if g["gate"] == "D")
    assert d["status"] == "fail" and "MySQLdb" in d["summary"]
    assert ("bucket", "dev-probe-x/probe/ca/run1/report.md") in s3.objects  # the readable report is uploaded too


def test_the_runtime_image_installs_the_command_line_tools_a_state_scraper_runs():
    """OPEN-471: New Mexico's scraper shells out to `mdb-export` (mdbtools); the image did not have it, so
    NM was RED on Fargate for a reason that had nothing to do with the state. These tools belong in the
    FINAL stage (the one that runs), not the builder's apt-get."""
    import re

    with open(os.path.join(_HERE, "Dockerfile")) as f:
        final_stage = f.read().split("\nFROM ")[-1]
    # Comments name the packages too, so look only at what the apt-get install commands actually list.
    code = "\n".join(line for line in final_stage.splitlines() if not line.lstrip().startswith("#"))
    installed = " ".join(re.findall(r"apt-get install([^&]*)", code))
    for package in ("poppler-utils", "mdbtools", "tesseract-ocr", "tesseract-ocr-eng"):  # OPEN-1642: OCR for scanned PDFs
        assert re.search(rf"(?<![\w-]){re.escape(package)}(?![\w-])", installed), \
            f"{package} is not installed in the runtime stage of the Dockerfile"


# ── OPEN-1011: --save-documents N (Fargate probe saves a few real bill-text documents) ──

_HTML_T, _PDF_T = "text/html", "application/pdf"
_DOCX_T = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
_PDF_BODY = b"%PDF-1.7 fake"
_DOCX_BODY = b"PK\x03\x04 fake"
_HTML_BODY = b"<html><body>Section 1. Be it enacted</body></html>"
_BODY_FOR = {_HTML_T: _HTML_BODY, _PDF_T: _PDF_BODY, _DOCX_T: _DOCX_BODY}


class _Resp:
    def __init__(self, body, status=200, headers=None):
        self.content, self.status_code, self.headers = body, status, headers or {}


class _FakeSource:
    """The fake HTTP source: serves the right body for each URL, in the order asked, and records every GET.
    `answers` overrides the answer for a URL ('raise' raises, or a (body, status) pair)."""

    def __init__(self, urls, answers=None):
        self.urls, self.answers, self.gets = urls, answers or {}, []

    def get(self, url, **kw):
        self.gets.append(url)
        answer = self.answers.get(url)
        if answer == "raise":
            raise TimeoutError("read timed out")
        if answer is not None:
            return _Resp(*answer)
        return _Resp(_BODY_FOR[self.urls[url]])


def _bill_with_links(tmp_path, name, identifier, versions, mtime):
    """A scraped bill file; `versions` is a list of lists of (url, media type)."""
    import json

    path = tmp_path / f"bill_{name}.json"
    path.write_text(json.dumps({"identifier": identifier, "versions": [
        {"note": f"v{i}", "links": [{"url": u, "media_type": m} for u, m in links]}
        for i, links in enumerate(versions, 1)
    ]}))
    os.utime(path, ns=(mtime, mtime))
    return str(path)


def _three_bills(tmp_path):
    """Two bills, each with an HTML, PDF and DOCX link in version 1 and a second version with HTML and PDF."""
    urls, files = {}, []
    for n, ident in enumerate(["HB 101", "SB 7"], 1):
        versions = []
        for v in (1, 2):
            links = []
            for ext, media in (("htm", _HTML_T), ("pdf", _PDF_T), ("docx", _DOCX_T)):
                if v == 2 and ext == "docx":
                    continue
                u = f"https://x.test/{n}/{v}.{ext}"
                urls[u] = media
                links.append((u, media))
            versions.append(links)
        files.append(_bill_with_links(tmp_path, "zy"[n - 1], ident, versions, mtime=n * 10**9))  # name order is the reverse of write order
    return urls, sorted(files)


def test_save_documents_saves_up_to_n_per_media_type_named_from_bill_version_and_type(tmp_path):
    urls, files = _three_bills(tmp_path)
    src = _FakeSource(urls)
    out = tmp_path / "docs"
    summary = vj.save_bill_documents(src.get, files, str(out), 2)
    assert sorted(os.listdir(out)) == sorted([
        "doc_HB-101__v1__html.html", "doc_HB-101__v1__pdf.pdf", "doc_HB-101__v1__docx.docx",
        "doc_HB-101__v2__html.html", "doc_HB-101__v2__pdf.pdf", "doc_SB-7__v1__docx.docx",
    ])
    assert (out / "doc_HB-101__v1__pdf.pdf").read_bytes() == _PDF_BODY
    assert summary["gets"] == 6 and len(summary["saved"]) == 6 and summary["stopped"] is None
    assert vj.sample_manifest(str(tmp_path)) == {}  # nothing here for the manifest to list


def test_save_documents_takes_the_first_sampled_bills_first(tmp_path):
    urls, files = _three_bills(tmp_path)  # files are handed over in reverse; the scrape wrote bill 1 first
    src = _FakeSource(urls)
    vj.save_bill_documents(src.get, files, str(tmp_path / "docs"), 1)
    assert src.gets == ["https://x.test/1/1.htm", "https://x.test/1/1.pdf", "https://x.test/1/1.docx"]


def test_save_documents_never_makes_more_than_n_times_three_gets(tmp_path):
    """Every document is oversize, so nothing is saved and nothing fills a quota: only the GET cap ends the run."""
    urls, files = _three_bills(tmp_path)
    src = _FakeSource(urls, {u: (b"%PDF" + b"x" * 50, 200) for u in urls if u.endswith("pdf")})
    summary = vj.save_bill_documents(src.get, files, str(tmp_path / "docs"), 1, max_bytes=10)
    assert len(src.gets) == 3 and summary["gets"] == 3
    assert summary["stopped"] == "GET cap of 3 reached"


def test_save_documents_skips_and_counts_oversize_documents_and_goes_on(tmp_path):
    urls, files = _three_bills(tmp_path)
    big = "https://x.test/1/1.pdf"
    src = _FakeSource(urls, {big: (b"%PDF" + b"x" * 100, 200)})
    out = tmp_path / "docs"
    summary = vj.save_bill_documents(src.get, files, str(out), 3, max_bytes=60)
    assert summary["skipped_oversize"] == 1 and summary["stopped"] is None
    assert "doc_HB-101__v1__pdf.pdf" not in os.listdir(out)
    assert "doc_HB-101__v2__pdf.pdf" in os.listdir(out)  # the next PDF link took its place


def test_save_documents_stops_at_the_first_error_and_makes_no_further_request(tmp_path):
    urls, files = _three_bills(tmp_path)
    for label, answer, text in [
        ("refusal", (b"denied", 403), "answered 403"),
        ("timeout", "raise", "TimeoutError"),
        ("empty 200", (b"", 200), "empty 200 answer"),
        ("html challenge", (b"<html>Just a moment...</html>", 200), "challenge"),
        ("pdf link served a web page", (b"<html>oops</html>", 200), "not a PDF"),
    ]:
        bad = "https://x.test/1/1.pdf" if label != "html challenge" else "https://x.test/1/1.htm"
        src = _FakeSource(urls, {bad: answer})
        out = tmp_path / label.replace(" ", "_")
        summary = vj.save_bill_documents(src.get, files, str(out), 3)
        assert text in summary["stopped"] and bad in summary["stopped"], label
        assert src.gets[-1] == bad, label  # nothing was asked after the failing GET: no retry, no next link
        assert src.gets.count(bad) == 1, label
        assert summary["gets"] == len(src.gets), label


def test_save_documents_stops_on_a_docx_link_that_is_not_a_word_file(tmp_path):
    urls, files = _three_bills(tmp_path)
    bad = "https://x.test/1/1.docx"
    src = _FakeSource(urls, {bad: (b"<html>no</html>", 200)})
    assert "not a Word file" in vj.save_bill_documents(src.get, files, str(tmp_path / "d"), 1)["stopped"]


def test_save_documents_ignores_other_media_types_and_links_without_a_url(tmp_path):
    f = _bill_with_links(tmp_path, "9", "HB 9", [[("https://x.test/a.txt", "text/plain"), ("", _PDF_T)]], 1)
    src = _FakeSource({})
    summary = vj.save_bill_documents(src.get, [f], str(tmp_path / "d"), 3)
    assert src.gets == [] and summary["saved"] == [] and summary["stopped"] is None


def _fake_scraper_class(source, urls, tmp_path):
    """A bills scraper as run_gate_d sees one: writes bill files into datadir on do_scrape, and fetches through get()."""
    import json

    class Scraper:
        retry_attempts_seen = []

        def __init__(self, juris, datadir, strict_validation=False):
            self.datadir = datadir
            self.retry_attempts = 5

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            for n, ident in enumerate(["HB 101", "SB 7"], 1):
                links = [{"url": u, "media_type": urls[u]} for u in urls if u.startswith(f"https://x.test/{n}/1.")]
                with open(os.path.join(self.datadir, f"bill_{n}.json"), "w") as f:
                    json.dump({"identifier": ident, "versions": [{"links": links}]}, f)
            return None

        def get(self, url, **kw):
            Scraper.retry_attempts_seen.append(self.retry_attempts)
            return source.get(url, **kw)

    return Scraper


def test_gate_d_with_save_documents_saves_into_the_sample_and_reports_what_it_did(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    (tmp_path / "u").mkdir()
    urls, _ = _three_bills(tmp_path / "u")
    src = _FakeSource(urls, {"https://x.test/2/1.pdf": (b"denied", 403)})
    cls = _fake_scraper_class(src, urls, tmp_path)
    doc_summary = {}
    result, bill_files, _ = vj.run_gate_d(
        _FakeJurisWithBills(cls), "zz", None, 5, str(tmp_path / "data"), save_documents=2, doc_summary=doc_summary,
    )
    docs = tmp_path / "data" / "_probe" / "zz" / "docs"
    assert result.status == "pass"  # the documents never change the gate's own verdict
    assert sorted(os.listdir(docs))[0].startswith("doc_HB-101__v1__")
    assert any("documents: " in d and "GET(s) made" in d for d in result.details)
    assert any("stopped, no further request" in d and "403" in d for d in result.details)
    assert doc_summary["gets"] == len(src.gets) and doc_summary["stopped"]
    assert set(cls.retry_attempts_seen) == {0}  # the scraper's own client, with its retries switched off
    assert sorted(vj.sample_manifest(str(tmp_path / "data"))) == [  # the documents are not in the manifest
        os.path.join("_probe", "zz", "bill_1.json"), os.path.join("_probe", "zz", "bill_2.json")]


def test_gate_d_default_makes_no_request_and_adds_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    (tmp_path / "u").mkdir()
    urls, _ = _three_bills(tmp_path / "u")
    src = _FakeSource(urls)
    cls = _fake_scraper_class(src, urls, tmp_path)
    plain, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "zz", None, 5, str(tmp_path / "a"))
    zero, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "zz", None, 5, str(tmp_path / "b"), save_documents=0, doc_summary={})
    strip = lambda g: [d for d in g.details if not d.startswith("wall clock") and not d.startswith("avg per-bill")]  # noqa: E731
    assert (plain.status, plain.summary.split(" in ")[0], strip(plain)) == (zero.status, zero.summary.split(" in ")[0], strip(zero))
    assert src.gets == []
    assert not (tmp_path / "b" / "_probe" / "zz" / "docs").exists()
    assert not any("documents" in d for d in zero.details)


def _emit(tmp_path, monkeypatch, **argkw):
    import json
    import types

    monkeypatch.setenv("SCRAPED_DATA_DIR", str(tmp_path / "scraped"))
    (tmp_path / "scraped" / "_probe" / "co").mkdir(parents=True)
    args = types.SimpleNamespace(notes_dir=str(tmp_path / "notes"), sample_bills=10, max_objects=200, **argkw)
    ctx = {"fargate": True, "run_id": "r1", "bucket": "b", "memory_prefix": "p", "session": "2026",
           "active_sessions": ["2026"], "notes": [], **({"documents": {"gets": 1}} if argkw.get("save_documents") else {})}
    s3 = _FakeS3()
    gates = [_passing("A"), _passing("B"), _passing("D")]
    with patch.object(vj, "_s3_client", return_value=s3):
        vj.emit_report(args, "co", "Colorado", gates, 0.0, datetime.datetime(2026, 11, 29, tzinfo=datetime.timezone.utc), ctx)
    return json.loads(s3.objects[("b", "p/probe/co/r1/result.json")])


def test_result_json_is_unchanged_by_default_and_records_the_option_when_used(tmp_path, monkeypatch):
    default = _emit(tmp_path / "d", monkeypatch)  # an args object from before the option existed
    zero = _emit(tmp_path / "z", monkeypatch, save_documents=0)
    assert default == zero
    assert "save_documents" not in zero and "documents" not in zero
    used = _emit(tmp_path / "u", monkeypatch, save_documents=3)
    assert used["save_documents"] == 3 and used["documents"] == {"gets": 1}
    assert {k: v for k, v in used.items() if k not in ("save_documents", "documents")} == zero


def test_from_dir_accepts_a_sample_with_a_docs_folder_and_gate_c_still_reads_links_only(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _seal(root)
    docs = root / "_probe" / "nc" / "docs"
    docs.mkdir()
    (docs / "doc_HB-1__v1__pdf.pdf").write_bytes(_PDF_BODY)
    (docs / "doc_HB-1__v1__html.html").write_bytes(_HTML_BODY)
    vj.load_fargate_payload(str(root), "nc")  # the manifest check still passes with the extra files
    # gate C is a function of the media types from the bill files' links: it takes no file bodies at all
    import inspect

    assert list(inspect.signature(vj.run_gate_c).parameters) == ["media_types_present", "conversion_functions_for_state", "st"]
    assert vj.run_gate_c({_PDF_T}, {_PDF_T: object()}, "nc").status == "pass"


def test_save_documents_needs_fargate_and_a_non_negative_number(capsys):
    import pytest

    for argv in (["co", "--save-documents", "2"], ["co", "--from-dir", "x", "--save-documents", "2"],
                 ["co", "--fargate", "--save-documents", "-1"]):
        with pytest.raises(SystemExit):
            vj.main(argv)
    assert "--save-documents" in capsys.readouterr().err


def test_save_documents_keeps_both_documents_when_two_identifiers_sanitise_to_the_same_name(tmp_path):
    a = _bill_with_links(tmp_path, "a", "HB 1", [[("https://x.test/a.pdf", _PDF_T)]], 1)
    b = _bill_with_links(tmp_path, "b", "HB-1", [[("https://x.test/b.pdf", _PDF_T)]], 2)
    c = _bill_with_links(tmp_path, "c", "!!!", [[("https://x.test/c.pdf", _PDF_T)]], 3)
    src = _FakeSource({u: _PDF_T for u in ("https://x.test/a.pdf", "https://x.test/b.pdf", "https://x.test/c.pdf")})
    out = tmp_path / "docs"
    summary = vj.save_bill_documents(src.get, [a, b, c], str(out), 3)
    assert len(os.listdir(out)) == 3 and summary["gets"] == 3 and len(summary["saved"]) == 3


def test_the_real_scrapelib_client_makes_one_request_and_no_retry_on_a_refusal(tmp_path, monkeypatch):
    """Through scraper.get itself (scrapelib's own retry loop), not a fake fetch: a client set to retry 5 times
    must, once run_gate_d has switched retries off, ask once and not go on to the next document."""
    import json

    import scrapelib
    import requests

    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    asked = []

    def refuse(self, method, url, **kw):
        asked.append(url)
        r = requests.Response()
        r.status_code, r._content, r.url = 503, b"busy", url
        return r

    monkeypatch.setattr(requests.Session, "request", refuse)

    class Bills(scrapelib.Scraper):
        def __init__(self, juris, datadir, strict_validation=False):
            super().__init__(requests_per_minute=0, retry_attempts=5, retry_wait_seconds=0)
            self.datadir = datadir

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            links = [{"url": f"https://x.test/{n}.pdf", "media_type": _PDF_T} for n in (1, 2, 3)]
            with open(os.path.join(self.datadir, "bill_1.json"), "w") as f:
                json.dump({"identifier": "HB 1", "versions": [{"links": links}]}, f)

    docs = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(Bills), "zz", None, 5, str(tmp_path / "d"), save_documents=2, doc_summary=docs)
    assert asked == ["https://x.test/1.pdf"]
    assert docs["gets"] == 1 and docs["saved"] == [] and "503" in docs["stopped"]
    assert result.status == "pass"


# ── OPEN-1021: --save-pages URL [URL ...] (specific pages through the state's own client and headers) ──

_CO_HOST = "https://leg.colorado.gov"
_CO_PAGES = [f"{_CO_HOST}/bills/{b}" for b in ("HB26-1033", "SB26-080", "HB26-1410")]
_PAGE_HTML = b"<html><body>Bill HB26-1033 Votes PERM MISC</body></html>"
_SCRAPER_HEADERS = {"User-Agent": "Mozilla/5.0 test", "Accept": "text/html,*/*;q=0.8"}


class _Clock:
    """An injectable clock: sleep() moves time forward, nothing really sleeps."""

    def __init__(self):
        self.now, self.slept = 1000.0, []

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.slept.append(seconds)
        self.now += seconds


class _PageSource:
    """The fake HTTP source for pages: answers 406 unless the scraper's own headers came with the request."""

    def __init__(self, answers=None, need=_SCRAPER_HEADERS):
        self.answers, self.need, self.gets, self.headers_seen = answers or {}, need, [], []

    def get(self, url, headers=None, **kw):
        self.gets.append(url)
        self.headers_seen.append(headers)
        self.kw_seen = kw
        if kw.get("allow_redirects") is not False:  # a redirect-following GET could reach another host
            raise AssertionError("page GETs must not follow redirects")
        if url in self.answers and self.answers[url] == "redirect":
            return _Resp(b"", 301)
        if any((headers or {}).get(k) != v for k, v in (self.need or {}).items()):
            return _Resp(b"", 406)
        answer = self.answers.get(url)
        if answer == "raise":
            raise TimeoutError("read timed out")
        return _Resp(*answer) if answer is not None else _Resp(_PAGE_HTML)


def _pages(tmp_path, urls, source=None, clock=None, headers=_SCRAPER_HEADERS, **kw):
    clock = clock or _Clock()
    source = source or _PageSource()
    out = tmp_path / "pages"
    summary = vj.save_pages(source.get, urls, {"leg.colorado.gov"}, str(out), headers=headers,
                            clock=clock, sleep=clock.sleep, **kw)
    return summary, source, clock, out


def test_save_pages_asks_once_per_url_and_saves_each_with_a_line_per_url(tmp_path):
    summary, src, clock, out = _pages(tmp_path, _CO_PAGES)
    assert src.gets == _CO_PAGES and summary["gets"] == 3 and summary["stopped"] is None
    assert sorted(os.listdir(out)) == ["page_bills-HB26-1033.html", "page_bills-HB26-1410.html", "page_bills-SB26-080.html"]
    assert (out / "page_bills-HB26-1033.html").read_bytes() == _PAGE_HTML
    assert [(e["status"], e["bytes"]) for e in summary["pages"]] == [(200, len(_PAGE_HTML))] * 3
    lines = vj.page_report_lines(summary, _SCRAPER_HEADERS)
    assert len(lines) == 4 and "status 200" in lines[1] and f"{len(_PAGE_HTML)} bytes" in lines[1] and "saved as" in lines[1]


def test_save_pages_sends_the_scrapers_own_headers_and_the_site_answers_406_without_them(tmp_path):
    summary, src, _, out = _pages(tmp_path / "with", _CO_PAGES[:1])
    assert src.headers_seen == [_SCRAPER_HEADERS] and len(summary["saved"]) == 1
    summary, src, _, out = _pages(tmp_path / "without", _CO_PAGES, headers=None)
    assert src.gets == _CO_PAGES[:1] and summary["saved"] == [] and "406" in summary["stopped"]
    assert summary["pages"][0]["status"] == 406


def test_save_pages_waits_until_ten_seconds_after_the_last_request(tmp_path):
    clock = _Clock()
    summary, src, _, _ = _pages(tmp_path, _CO_PAGES, clock=clock)
    assert clock.slept == [10, 10]  # nothing in between took any time: the whole gap is slept
    # a request that itself took 4 s only needs the remaining 6 s
    clock2 = _Clock()
    real_get = _PageSource().get

    def slow_get(url, **kw):
        clock2.now += 4
        return real_get(url, **kw)

    vj.save_pages(slow_get, _CO_PAGES[:2], {"leg.colorado.gov"}, str(tmp_path / "p2"), headers=_SCRAPER_HEADERS,
                  clock=clock2, sleep=clock2.sleep)
    assert clock2.slept == [6]


def test_save_pages_stops_at_the_first_bad_answer_and_asks_for_nothing_more(tmp_path):
    import pytest

    bad = {
        "406": (b"", 406), "429": (b"slow down", 429), "403": (b"no", 403), "empty 200": (b"", 200),
        "timeout": "raise", "challenge": (b"<html>Just a moment...</html>", 200), "500": (b"err", 500),
    }
    for label, answer in bad.items():
        src = _PageSource({_CO_PAGES[1]: answer})
        summary, src, _, out = _pages(tmp_path / label.replace(" ", "_"), _CO_PAGES, src)
        assert src.gets == _CO_PAGES[:2], label  # the third URL is never asked for, nor is anything retried
        assert summary["stopped"] and summary["stopped"].startswith(_CO_PAGES[1]), label
        assert [e["outcome"].split(" ")[0] for e in summary["pages"]] == ["saved", "stopped:", "not"], label
        assert os.listdir(out) == ["page_bills-HB26-1033.html"], label


def test_save_pages_refuses_other_hosts_before_any_request_and_goes_on_with_the_rest(tmp_path):
    urls = ["https://evil.example/bills/HB26-1033", _CO_PAGES[0], "ftp://leg.colorado.gov/x", "https://leg.colorado.gov.evil.example/x"]
    summary, src, _, _ = _pages(tmp_path, urls)
    assert src.gets == [_CO_PAGES[0]]
    outcomes = [e["outcome"] for e in summary["pages"]]
    assert outcomes[0].startswith("refused before any request") and "evil.example" in outcomes[0]
    assert outcomes[2].startswith("refused before any request") and outcomes[3].startswith("refused before any request")
    assert summary["stopped"] is None and len(summary["saved"]) == 1


def test_save_pages_asks_for_a_repeated_url_only_once(tmp_path):
    summary, src, _, _ = _pages(tmp_path, [_CO_PAGES[0], _CO_PAGES[0]])
    assert src.gets == [_CO_PAGES[0]] and "already asked" in summary["pages"][1]["outcome"]


def test_save_pages_skips_and_counts_an_oversize_page_and_goes_on(tmp_path):
    src = _PageSource({_CO_PAGES[0]: (b"x" * 100, 200)})
    summary, src, _, out = _pages(tmp_path, _CO_PAGES[:2], src, max_bytes=len(_PAGE_HTML))
    assert summary["skipped_oversize"] == 1 and len(src.gets) == 2 and os.listdir(out) == ["page_bills-SB26-080.html"]


def test_save_pages_keeps_both_pages_when_two_urls_sanitise_to_the_same_name(tmp_path):
    summary, _, _, out = _pages(tmp_path, [f"{_CO_HOST}/a-b", f"{_CO_HOST}/a_b", f"{_CO_HOST}/a/b"])
    assert len(os.listdir(out)) == 3 and len(summary["saved"]) == 3


def test_bill_source_hosts_come_from_the_sampled_bills_sources(tmp_path):
    import json

    f = tmp_path / "bill_1.json"
    f.write_text(json.dumps({"sources": [{"url": "https://Leg.Colorado.gov/bills/HB26-1033"}, {"url": ""}, {"url": "https://other.test/x"}]}))
    (tmp_path / "bill_2.json").write_text("not json")
    assert vj.bill_source_hosts([str(f), str(tmp_path / "bill_2.json")]) == {"leg.colorado.gov", "other.test"}


def _scraper_with_module_headers(source, tmp_path, headers, sources=("https://leg.colorado.gov/bills/HB26-1033",)):
    """A bills scraper whose own module defines HEADERS (as scrapers/co/bills.py does) and passes them on each call."""
    import json
    import types

    mod = types.ModuleType("fake_state_bills")
    if headers is not None:
        mod.HEADERS = headers
    sys.modules["fake_state_bills"] = mod

    class Scraper:
        def __init__(self, juris, datadir, strict_validation=False):
            self.datadir, self.retry_attempts = datadir, 5

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            with open(os.path.join(self.datadir, "bill_1.json"), "w") as f:
                json.dump({"identifier": "HB 1", "sources": [{"url": u} for u in sources], "versions": []}, f)

        def get(self, url, **kw):
            Scraper.retries_seen.append(self.retry_attempts)
            return source.get(url, **kw)

        retries_seen = []

    Scraper.__module__ = "fake_state_bills"
    return Scraper


def test_gate_d_fetches_pages_through_the_scrapers_client_with_the_modules_own_headers(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    src = _PageSource()
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS)
    page_summary = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "data"),
                                 save_pages_urls=_CO_PAGES[:1] + ["https://evil.example/x"], page_summary=page_summary)
    assert src.headers_seen == [_SCRAPER_HEADERS]  # the probe wrote no header of its own: it is the module's dict
    assert set(cls.retries_seen) == {0}
    assert os.listdir(tmp_path / "data" / "_probe" / "co" / "pages") == ["page_bills-HB26-1033.html"]
    assert result.status == "pass"  # the pages never change the gate's own verdict
    assert any(d.startswith("pages: ") and "1 GET(s) made for 2 URL(s)" in d for d in result.details)
    assert any(f"{_CO_PAGES[0]}: status 200" in d for d in result.details)
    assert any("evil.example" in d and "refused before any request" in d for d in result.details)
    assert page_summary["gets"] == 1
    assert sorted(vj.sample_manifest(str(tmp_path / "data"))) == [os.path.join("_probe", "co", "bill_1.json")]


def test_gate_d_without_module_headers_sends_none_and_the_site_refuses(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    src = _PageSource()
    cls = _scraper_with_module_headers(src, tmp_path, None)
    page_summary = {}
    vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "data"), save_pages_urls=_CO_PAGES, page_summary=page_summary)
    assert src.gets == _CO_PAGES[:1] and "406" in page_summary["stopped"]


def test_gate_d_default_requests_no_page_and_adds_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    src = _PageSource()
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS)
    plain, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "a"))
    none, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "b"), save_pages_urls=None, page_summary={})
    strip = lambda g: [d for d in g.details if not d.startswith("wall clock") and not d.startswith("avg per-bill")]  # noqa: E731
    assert (plain.status, strip(plain)) == (none.status, strip(none))
    assert src.gets == [] and not (tmp_path / "b" / "_probe" / "co" / "pages").exists()
    assert not any("pages" in d for d in none.details)


def test_the_real_scrapelib_client_carries_the_modules_headers_and_stops_on_a_406_without_retry(tmp_path, monkeypatch):
    """Through scraper.get itself: the headers passed per call reach the request, and a 406 is one request, no retry."""
    import json
    import types

    import requests
    import scrapelib

    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    asked = []

    def site(self, method, url, **kw):
        asked.append((url, dict(kw.get("headers") or {})))
        r = requests.Response()
        ok = kw.get("headers", {}).get("Accept") == _SCRAPER_HEADERS["Accept"]
        r.status_code, r._content, r.url = (200, _PAGE_HTML, url) if ok else (406, b"", url)
        return r

    monkeypatch.setattr(requests.Session, "request", site)

    def build(headers):
        mod = types.ModuleType("fake_real_bills")
        if headers:
            mod.HEADERS = headers
        sys.modules["fake_real_bills"] = mod

        class Bills(scrapelib.Scraper):
            def __init__(self, juris, datadir, strict_validation=False):
                super().__init__(requests_per_minute=0, retry_attempts=5, retry_wait_seconds=0)
                self.datadir = datadir

            def scrape(self, **kw):
                return iter(())

            def do_scrape(self, **kw):
                with open(os.path.join(self.datadir, "bill_1.json"), "w") as f:
                    json.dump({"identifier": "HB 1", "sources": [{"url": _CO_PAGES[0]}]}, f)

        Bills.__module__ = "fake_real_bills"
        return Bills

    summ = {}
    vj.run_gate_d(_FakeJurisWithBills(build(_SCRAPER_HEADERS)), "co", None, 5, str(tmp_path / "ok"), save_pages_urls=_CO_PAGES[:1], page_summary=summ)
    assert len(asked) == 1 and asked[0][1]["Accept"] == _SCRAPER_HEADERS["Accept"] and len(summ["saved"]) == 1
    asked.clear()
    summ = {}
    vj.run_gate_d(_FakeJurisWithBills(build(None)), "co", None, 5, str(tmp_path / "no"), save_pages_urls=_CO_PAGES, page_summary=summ)
    assert [u for u, _ in asked] == _CO_PAGES[:1] and summ["saved"] == [] and "406" in summ["stopped"]


def test_result_json_records_save_pages_only_when_used(tmp_path, monkeypatch):
    default = _emit(tmp_path / "d", monkeypatch)
    none = _emit(tmp_path / "n", monkeypatch, save_pages=None)
    assert default == none and "save_pages" not in none and "pages" not in none
    used = _emit(tmp_path / "u", monkeypatch, save_pages=["https://leg.colorado.gov/bills/HB26-1033"])
    assert used["save_pages"] == ["https://leg.colorado.gov/bills/HB26-1033"] and "pages" in used
    assert {k: v for k, v in used.items() if k not in ("save_pages", "pages")} == none


def test_from_dir_accepts_a_sample_with_a_pages_folder(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _seal(root)
    pages = root / "_probe" / "nc" / "pages"
    pages.mkdir()
    (pages / "page_bills-HB26-1033.html").write_bytes(_PAGE_HTML)
    vj.load_fargate_payload(str(root), "nc")  # the manifest check still passes with the extra files


def test_save_pages_needs_fargate_and_takes_at_most_eight_urls_and_asks_for_nothing_otherwise(capsys):
    import pytest

    nine = [f"{_CO_HOST}/bills/HB26-{n}" for n in range(1000, 1009)]
    with patch.object(vj, "load_and_validate", side_effect=AssertionError("must be refused before anything runs")):
        for argv in (["co", "--save-pages", nine[0]], ["co", "--fargate", "--save-pages", *nine],
                     ["co", "--from-dir", "x", "--save-pages", nine[0]]):
            with pytest.raises(SystemExit):
                vj.main(argv)
    err = capsys.readouterr().err
    assert "only works with --fargate" in err and "at most 8" in err and "nothing was requested" in err


def test_save_pages_never_follows_a_redirect_and_a_3xx_answer_ends_the_run(tmp_path):
    summary, src, _, out = _pages(tmp_path, _CO_PAGES, _PageSource({_CO_PAGES[0]: "redirect"}))
    assert src.gets == _CO_PAGES[:1] and src.kw_seen == {"allow_redirects": False}
    assert "301" in summary["stopped"] and summary["pages"][0]["status"] == 301 and not out.exists()


def test_the_real_scrapelib_client_is_told_not_to_follow_redirects(tmp_path, monkeypatch):
    import requests
    import scrapelib

    seen = []

    def site(self, method, url, **kw):
        seen.append(kw.get("allow_redirects"))
        r = requests.Response()
        r.status_code, r._content, r.url = 302, b"", url
        r.headers["Location"] = "https://other.example/"
        return r

    monkeypatch.setattr(requests.Session, "request", site)
    client = scrapelib.Scraper(requests_per_minute=0, retry_attempts=0)
    summary, _, _, _ = _pages(tmp_path, _CO_PAGES, type("S", (), {"get": staticmethod(client.get)})())
    assert seen == [False] and "302" in summary["stopped"]


def test_save_pages_reads_the_clock_once_per_gap_and_never_sleeps_a_negative_time(tmp_path):
    ticks = iter([1000.0, 1009.5, 1011.0])  # the clock moves on between two reads; later reads are far past any gap
    slept = []
    src = _PageSource()
    vj.save_pages(src.get, _CO_PAGES, {"leg.colorado.gov"}, str(tmp_path / "p"), headers=_SCRAPER_HEADERS,
                  clock=lambda: next(ticks, 2000.0), sleep=slept.append)
    assert slept == [0.5] and len(src.gets) == 3


# ── OPEN-1044: a raising gate or dry scrape leaves its full traceback in the task log and report.md ──


def _raising_scraper(depth=0):
    class Bills:
        def __init__(self, juris, datadir, strict_validation=False):
            self.datadir = datadir

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            def parse_bill_row():
                return {}["bill"]  # the raise site the traceback must name
            parse_bill_row()

    return Bills


def _render(results):
    return vj.render_report("zz", "Zed", "red", results, 1.0, datetime.datetime(2026, 12, 1))


def test_dry_scrape_raise_puts_the_traceback_in_the_log_and_report_and_keeps_the_gate_line(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    monkeypatch.setenv("OPEN1044_SECRET_SENTINEL", "hunter2-env-value")
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(_raising_scraper()), "zz", None, 5, str(tmp_path / "d"))
    assert result.status == "fail"
    assert result.summary == "dry scrape raised: KeyError: 'bill'"  # today's gate line, unchanged
    err = capsys.readouterr().err
    assert "TRACEBACK (gate D dry scrape)" in err and "in parse_bill_row" in err and 'return {}["bill"]' in err
    report = _render([result])
    assert "- traceback (gate D dry scrape):\n\n```\nTraceback (most recent call last):" in report  # labelled, fenced
    assert "in parse_bill_row" in report
    assert "| D | yes | " in report and "dry scrape raised: KeyError: 'bill'" in report
    assert "hunter2-env-value" not in err + report and "OPEN1044_SECRET_SENTINEL" not in err + report


def test_a_crashing_gate_logs_its_traceback_and_keeps_its_gate_line(capsys):
    def gate_a():
        raise ValueError("boom")

    result = vj.guarded("A", True, gate_a)
    assert result.summary == "gate A crashed: ValueError: boom"
    assert "TRACEBACK (gate A)" in capsys.readouterr().err
    assert "in gate_a" in _render([result])


def test_the_report_block_is_capped_to_the_last_lines_but_the_log_is_whole(capsys):
    try:
        raise RuntimeError("\n".join(f"detail {n}" for n in range(100)) + "\nbottom")
    except RuntimeError as exc:
        block = vj.log_traceback("gate Z", exc)
    err = capsys.readouterr().err
    body = block.split("\n")
    assert len(body) == vj.TRACEBACK_REPORT_LINES + 1 and "last 40 of" in body[0]
    assert body[-1] == "bottom"  # the end is kept, the start is cut
    assert "detail 0" not in block and "detail 0" in err  # the log holds everything


def test_a_traceback_that_contains_a_code_fence_stays_inside_one_block():
    try:
        raise ValueError("bad ```html``` page ````")
    except ValueError as exc:
        block = vj.log_traceback("gate Z", exc)
    gate = vj.GateResult("Z", True, "fail", "gate Z crashed", details=[block])
    lines = _render([gate]).split("\n")
    fences = [i for i, r in enumerate(lines) if set(r) == {"`"} and len(r) >= 3]
    assert [len(lines[i]) for i in fences] == [5, 5]  # one opening and one closing fence, longer than the 4-run inside
    assert any("bad ```html``` page ````" in r for r in lines[fences[0]:fences[1]])


# ── OPEN-1096: --save-bill-pages FILE (up to 60 bills' status pages, 2 s apart, through the same save_pages) ──

_BILL_LIST = "# co 2026 run 1\n\n" + "\n".join(f"{_CO_HOST}/bills/HB26-{n}" for n in range(1000, 1003)) + "\n  # trailing note\n"


def _bill_pages(tmp_path, urls, source=None, clock=None, **kw):
    clock = clock or _Clock()
    source = source or _PageSource()
    out = tmp_path / "bill-pages"
    summary = vj.save_pages(source.get, urls, {"leg.colorado.gov"}, str(out), headers=_SCRAPER_HEADERS, clock=clock, sleep=clock.sleep,
                            min_gap=vj.BILL_PAGE_GAP_SECONDS, forbid_key=True, **kw)
    return summary, source, clock, out


def test_bill_page_urls_ignores_blank_and_comment_lines_and_keeps_the_order():
    assert vj.bill_page_urls(_BILL_LIST) == [f"{_CO_HOST}/bills/HB26-{n}" for n in (1000, 1001, 1002)]
    assert vj.bill_page_urls("\n# only a header\n\n") == []
    assert vj.bill_page_urls("  https://a.test/x  \r\nhttps://a.test/y\r\n") == ["https://a.test/x", "https://a.test/y"]


def test_bill_page_urls_allows_sixty_and_refuses_the_sixty_first():
    import pytest

    sixty = "\n".join(f"{_CO_HOST}/bills/HB26-{n}" for n in range(60))
    assert len(vj.bill_page_urls(sixty)) == 60 == vj.MAX_BILL_PAGES
    with pytest.raises(ValueError, match="at most 60 URLs .got 61"):
        vj.bill_page_urls(sixty + f"\n{_CO_HOST}/bills/HB26-60")
    assert len(vj.bill_page_urls("# header\n" * 100 + sixty)) == 60  # comment lines do not count


def test_bill_pages_are_two_seconds_apart_by_an_injected_clock_and_the_default_stays_ten(tmp_path):
    summary, src, clock, out = _bill_pages(tmp_path, _CO_PAGES)
    assert clock.slept == [2, 2] and vj.BILL_PAGE_GAP_SECONDS == 2 and len(src.gets) == 3
    ten = _pages(tmp_path / "d", _CO_PAGES)[2]
    assert ten.slept == [10, 10] and vj.MIN_PAGE_GAP_SECONDS == 10  # --save-pages keeps its own pacing


def test_bill_pages_same_host_accepted_and_refused_with_the_allowed_hosts_named(tmp_path):
    urls = [_CO_PAGES[0], "https://evil.example/bills/1", "https://leg.colorado.gov.evil.example/x"]
    summary, src, _, _ = _bill_pages(tmp_path, urls)
    assert src.gets == [_CO_PAGES[0]]
    assert "evil.example" in summary["pages"][1]["outcome"] and "leg.colorado.gov" in summary["pages"][1]["outcome"]
    assert summary["pages"][2]["outcome"].startswith("refused before any request") and summary["stopped"] is None


def test_bill_pages_stop_at_the_first_refusal_and_at_an_empty_200_and_ask_for_nothing_more(tmp_path):
    for label, answer in {"406": (b"", 406), "empty 200": (b"", 200), "timeout": "raise", "429": (b"x", 429),
                          "challenge": (b"<html>Just a moment...</html>", 200)}.items():
        urls = [f"{_CO_HOST}/bills/HB26-{n}" for n in range(1000, 1010)]
        summary, src, _, out = _bill_pages(tmp_path / label.replace(" ", "_"), urls, _PageSource({urls[2]: answer}))
        assert src.gets == urls[:3], label  # nothing after the third, and no retry of it
        assert summary["gets"] == 3 and summary["stopped"], label
        assert all(e["outcome"].startswith("not requested") for e in summary["pages"][3:]), label
        assert len(os.listdir(out)) == 2, label


def test_bill_pages_refuse_a_url_with_key_in_the_query_without_echoing_it_and_go_on(tmp_path):
    import json

    secret = f"{_CO_HOST}/bills/HB26-1033?apikey=SECRET123"
    summary, src, _, _ = _bill_pages(tmp_path, [secret, f"{_CO_HOST}/bills/x?Key=SECRET456", _CO_PAGES[1], f"{_CO_HOST}/bills/keyword", f"{_CO_HOST}/bills/key=7"])
    assert src.gets == [_CO_PAGES[1], f"{_CO_HOST}/bills/keyword", f"{_CO_HOST}/bills/key=7"]  # only the QUERY is checked, as the ticket says
    text = "\n".join(vj.page_report_lines(summary, _SCRAPER_HEADERS, "bill-pages")) + json.dumps(summary)
    assert "SECRET123" not in text and "SECRET456" not in text and "'key='" in text
    assert summary["pages"][0]["outcome"].startswith("refused before any request")


def test_a_key_url_on_another_host_is_withheld_too_and_a_relative_url_is_refused(tmp_path):
    import json

    summary, src, _, _ = _bill_pages(tmp_path, ["https://evil.example/x?api_key=SECRET789", "/bills/HB26-1033", "bills/HB26-1033", _CO_PAGES[0]])
    assert src.gets == [_CO_PAGES[0]]
    assert "SECRET789" not in json.dumps(summary) + "".join(vj.page_report_lines(summary, None, "bill-pages"))
    assert all(e["outcome"].startswith("refused before any request") for e in summary["pages"][:3])


def test_save_pages_itself_does_not_refuse_key_so_the_older_option_is_unchanged(tmp_path):
    summary, src, _, _ = _pages(tmp_path, [f"{_CO_HOST}/bills/HB26-1033?key=1"])
    assert len(src.gets) == 1


def test_gate_d_bill_pages_use_their_own_folder_label_gap_and_the_same_client(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    calls = []
    real = vj.save_pages
    monkeypatch.setattr(vj, "save_pages", lambda *a, **kw: calls.append(kw) or real(*a, **{**kw, "sleep": lambda s: None}))
    src = _PageSource()
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS)
    summ = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "data"),
                                 save_pages_urls=_CO_PAGES[:2], page_summary=summ, bill_pages=True)
    probe = tmp_path / "data" / "_probe" / "co"
    assert sorted(os.listdir(probe / "bill-pages")) == ["page_bills-HB26-1033.html", "page_bills-SB26-080.html"]
    assert not (probe / "pages").exists()
    assert src.headers_seen == [_SCRAPER_HEADERS] * 2 and set(cls.retries_seen) == {0}
    assert any(d.startswith("bill-pages: 2 GET(s) made for 2 URL(s)") for d in result.details)
    assert not any(d.startswith("pages: ") for d in result.details)
    assert calls[0]["min_gap"] == 2 and calls[0]["forbid_key"] is True  # the bill-pages rules reach save_pages from gate D
    assert sorted(vj.sample_manifest(str(tmp_path / "data"))) == [os.path.join("_probe", "co", "bill_1.json")]
    plain = []
    vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "d2"), save_pages_urls=_CO_PAGES[:1], page_summary={})
    assert "min_gap" not in calls[-1] and "forbid_key" not in calls[-1]  # --save-pages is called as before


def test_result_json_records_save_bill_pages_only_when_used(tmp_path, monkeypatch):
    default = _emit(tmp_path / "d", monkeypatch)
    none = _emit(tmp_path / "n", monkeypatch, bill_page_urls=None)
    assert default == none and "save_bill_pages" not in none and "bill_pages" not in none
    used = _emit(tmp_path / "u", monkeypatch, bill_page_urls=_CO_PAGES)
    assert used["save_bill_pages"] == len(_CO_PAGES) and "bill_pages" in used
    assert {k: v for k, v in used.items() if k not in ("save_bill_pages", "bill_pages")} == none


def test_from_dir_accepts_a_sample_with_a_bill_pages_folder(tmp_path):
    root = _downloaded_folder(tmp_path)
    _sample_session(root, "nc", [("k", "2025", "HB 1")])
    _seal(root)
    pages = root / "_probe" / "nc" / "bill-pages"
    pages.mkdir()
    (pages / "page_bills-HB26-1033.html").write_bytes(_PAGE_HTML)
    vj.load_fargate_payload(str(root), "nc")


def test_save_bill_pages_options_are_refused_before_anything_runs(tmp_path, capsys):
    import pytest

    lst = tmp_path / "list.txt"
    lst.write_text(_BILL_LIST, encoding="utf-8")
    sixty_one = tmp_path / "big.txt"
    sixty_one.write_text("\n".join(f"{_CO_HOST}/b/{n}" for n in range(61)))
    empty = tmp_path / "empty.txt"
    empty.write_text("# nothing\n")
    bad = tmp_path / "bad.txt"
    bad.write_bytes(b"\xff\xfe\x00bad")
    cases = [["co", "--save-bill-pages", str(lst)],                                    # needs --fargate
             ["co", "--from-dir", "x", "--save-bill-pages", str(lst)],
             ["co", "--fargate", "--save-bill-pages", str(sixty_one)],                  # the 61st
             ["co", "--fargate", "--save-bill-pages", str(empty)],
             ["co", "--fargate", "--save-bill-pages", str(tmp_path / "missing.txt")],
             ["co", "--fargate", "--save-bill-pages", str(bad)],
             ["co", "--fargate", "--save-bill-pages", str(lst), "--save-pages", _CO_PAGES[0]],
             ["co", "--fargate", "--save-bill-pages", str(lst), "--save-bill-pages-text", "x"],
             ["co", "ga", "--fargate", "--save-bill-pages", str(lst)],                  # one state only
             ["--all", "--fargate", "--save-bill-pages", str(lst)]]
    with patch.object(vj, "load_and_validate", side_effect=AssertionError("must be refused before anything runs")):
        for argv in cases:
            with pytest.raises(SystemExit):
                vj.main(argv)
    err = capsys.readouterr().err
    for needle in ("only works with --fargate", "at most 60 URLs (got 61)", "no URL in it", "cannot be combined"):
        assert needle in err


def test_save_bill_pages_file_and_text_give_the_same_list(tmp_path):
    lst = tmp_path / "list.txt"
    lst.write_text(_BILL_LIST, encoding="utf-8")
    seen = []
    with patch.object(vj, "load_and_validate", side_effect=lambda *a: seen.append(1) or (_ for _ in ()).throw(RuntimeError("stop here"))):
        for argv in (["co", "--fargate", "--save-bill-pages", str(lst)], ["co", "--fargate", "--save-bill-pages-text", _BILL_LIST]):
            try:
                vj.main(argv)
            except RuntimeError:
                pass
    assert len(seen) == 2  # both got past argument parsing (a 3-URL list, comments and blanks ignored)


# ── OPEN-1122: --save-vote-pages (Mississippi roll-call PDFs, North Dakota roll-call pages) ──────────────────

_MS_HOST = "https://billstatus.ls.state.ms.us"
_MS_BILL = f"{_MS_HOST}/documents/2026/xml/HB0001.xml"


def _ms_xml(*votes):
    actions = "".join(f"<ACTION><ACT_DESC>x</ACT_DESC><ACT_VOTE>{v}</ACT_VOTE></ACTION>" for v in votes)
    return f"<MEASURE><HISTORY>{actions}</HISTORY></MEASURE>".encode()


def _saved_ms(tmp_path, xml, name="page_HB0001.html", url=_MS_BILL):
    out = tmp_path / "bill-pages"
    out.mkdir(exist_ok=True)
    (out / name).write_bytes(xml)
    return [{"file": name, "url": url, "bytes": len(xml)}], str(out)


def test_ms_vote_page_urls_come_from_act_vote_on_the_saved_xmls_own_scheme_and_host(tmp_path):
    saved, d = _saved_ms(tmp_path, _ms_xml("../../../../Senate/votes/2026/S0100.pdf", "../../../../House/votes/2026/H0200.pdf", ""))
    urls, left = vj.vote_page_urls("ms", saved, d)
    assert urls == [f"{_MS_HOST}/Senate/votes/2026/S0100.pdf", f"{_MS_HOST}/House/votes/2026/H0200.pdf"]
    assert left == 0   # https, as the XML page itself was: the scraper's own http:// prefix would be a redirect the probe never follows


def test_ms_vote_page_urls_skip_duplicates_and_an_xml_that_does_not_parse(tmp_path):
    saved, d = _saved_ms(tmp_path, _ms_xml("../../../../Senate/votes/S1.pdf", "../../../../Senate/votes/S1.pdf"))
    (tmp_path / "bill-pages" / "page_bad.html").write_bytes(b"<html><not xml")
    saved.append({"file": "page_bad.html", "url": f"{_MS_HOST}/bad", "bytes": 14})
    saved.append({"file": "missing.html", "url": f"{_MS_HOST}/gone", "bytes": 1})
    assert vj.vote_page_urls("ms", saved, d)[0] == [f"{_MS_HOST}/Senate/votes/S1.pdf"]


def test_ms_act_vote_that_is_not_a_path_is_ignored(tmp_path):
    saved, d = _saved_ms(tmp_path, _ms_xml("Senate/votes/S1.pdf", "https://other.test/x.pdf", "../../../../ok.pdf"))
    assert vj.vote_page_urls("ms", saved, d)[0] == [f"{_MS_HOST}/ok.pdf"]


def test_nd_vote_page_is_the_bill_actions_page_of_each_overview_the_way_the_scraper_derives_it(tmp_path):
    overview = "https://ndlegis.gov/assembly/69-2025/regular/bill-overview/bo1540.html"
    saved = [{"file": "a", "url": overview, "bytes": 1},
             {"file": "b", "url": "https://ndlegis.gov/assembly/69-2025/regular/bill-actions/ba1540.html", "bytes": 1},
             {"file": "c", "url": "https://ndlegis.gov/assembly/69-2025/regular/other/x.html", "bytes": 1}]
    urls, _ = vj.vote_page_urls("nd", saved, str(tmp_path))
    assert urls == ["https://ndlegis.gov/assembly/69-2025/regular/bill-actions/ba1540.html"]  # the one that changes; the other two do not


def test_vote_page_urls_for_any_other_state_are_none_and_the_cap_counts_what_was_left_out(tmp_path):
    saved, d = _saved_ms(tmp_path, _ms_xml(*[f"../../../../Senate/votes/S{n}.pdf" for n in range(35)]))
    assert vj.vote_page_urls("co", saved, d) == ([], 0)
    urls, left = vj.vote_page_urls("ms", saved, d)
    assert len(urls) == vj.MAX_VOTE_PAGES == 30 and left == 5 and urls[0].endswith("/S0.pdf")


def _gate_d_ms(tmp_path, monkeypatch, answers, vote_pages=True, urls=(_MS_BILL,)):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    real = vj.save_pages
    calls = []
    monkeypatch.setattr(vj, "save_pages", lambda *a, **kw: calls.append(kw) or real(*a, **{**kw, "sleep": lambda s: None}))
    src = _PageSource(answers)
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS, sources=(_MS_BILL,))
    bills, votes = {}, {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ms", None, 5, str(tmp_path / "data"),
                                 save_pages_urls=list(urls), page_summary=bills, bill_pages=True,
                                 vote_pages=vote_pages, vote_summary=votes)
    return result, src, calls, votes, tmp_path / "data" / "_probe" / "ms"


_MS_VOTE = f"{_MS_HOST}/Senate/votes/2026/S0100.pdf"
_MS_ANSWERS = {_MS_BILL: (_ms_xml("../../../../Senate/votes/2026/S0100.pdf"), 200), _MS_VOTE: (b"%PDF-1.4 roll call", 200)}


def test_gate_d_follows_the_saved_bill_pages_to_their_vote_pages_in_their_own_folder(tmp_path, monkeypatch):
    result, src, calls, votes, probe = _gate_d_ms(tmp_path, monkeypatch, _MS_ANSWERS)
    assert src.gets == [_MS_BILL, _MS_VOTE]
    assert sorted(os.listdir(probe / "vote-pages")) == ["page_Senate-votes-2026-S0100-pdf.html"]
    assert (probe / "vote-pages" / "page_Senate-votes-2026-S0100-pdf.html").read_bytes() == b"%PDF-1.4 roll call"
    assert sorted(os.listdir(probe / "bill-pages")) == ["page_documents-2026-xml-HB0001-xml.html"]
    assert votes["gets"] == 1 and votes["left_out_by_cap"] == 0
    assert any(d.startswith("vote-pages: 1 GET(s) made for 1 URL(s)") for d in result.details)
    assert calls[1]["min_gap"] == 2 and calls[1]["forbid_key"] is True and calls[1]["headers"] == _SCRAPER_HEADERS
    assert src.headers_seen == [_SCRAPER_HEADERS] * 2


def test_gate_d_asks_for_no_vote_page_unless_vote_pages_is_set_and_keeps_the_bill_pages_run_as_it_was(tmp_path, monkeypatch):
    result, src, calls, votes, probe = _gate_d_ms(tmp_path, monkeypatch, _MS_ANSWERS, vote_pages=False)
    assert src.gets == [_MS_BILL] and not (probe / "vote-pages").exists() and votes == {}
    assert not any("vote-pages" in d for d in result.details)


def test_gate_d_asks_for_no_vote_page_after_the_bill_pages_run_stopped(tmp_path, monkeypatch):
    second = f"{_MS_HOST}/documents/2026/xml/HB0002.xml"
    answers = {**_MS_ANSWERS, second: (b"", 403)}  # the first bill page is saved and points at a vote page; the second stops the run
    result, src, calls, votes, probe = _gate_d_ms(tmp_path, monkeypatch, answers, urls=(_MS_BILL, second))
    assert src.gets == [_MS_BILL, second]   # no vote page after the stop, although the first saved page names one
    assert not (probe / "vote-pages").exists() and votes == {}


def test_gate_d_one_bill_page_naming_35_votes_gets_exactly_30_vote_gets_and_reports_5_left_out(tmp_path, monkeypatch):
    names = [f"../../../../Senate/votes/2026/S{n:04d}.pdf" for n in range(35)]
    result, src, _, votes, _ = _gate_d_ms(tmp_path, monkeypatch, {_MS_BILL: (_ms_xml(*names), 200)})
    assert len(src.gets) == 31 and src.gets[0] == _MS_BILL   # 1 bill page, then the 30 cap (60 - 1 would allow 59)
    assert votes["gets"] == 30 and votes["left_out_by_cap"] == 5
    assert any("5 more vote page(s) were found and not asked for (cap 30" in d for d in result.details)


def test_a_derived_vote_url_on_another_host_is_refused_before_any_request_even_when_the_bill_page_was_fine(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "vote_page_urls", lambda *a, **kw: (["https://elsewhere.test/Senate/votes/S1.pdf", _MS_VOTE], 0))
    result, src, _, votes, probe = _gate_d_ms(tmp_path, monkeypatch, _MS_ANSWERS)
    assert src.gets == [_MS_BILL, _MS_VOTE]   # the off-host URL was never asked for; the same-host one was
    first = votes["pages"][0]
    assert first["outcome"].startswith("refused before any request: host 'elsewhere.test'") and first["status"] is None
    assert [e["outcome"].startswith("saved as") for e in votes["pages"]] == [False, True]
    assert not any("elsewhere.test" in f for f in os.listdir(probe / "vote-pages"))


def test_an_xml_external_entity_in_a_saved_bill_page_is_not_resolved(tmp_path):
    secret = tmp_path / "secret.txt"
    secret.write_text("/Senate/votes/leaked.pdf")
    xml = (f'<?xml version="1.0"?><!DOCTYPE m [<!ENTITY e SYSTEM "file://{secret}">]>'
           "<MEASURE><HISTORY><ACTION><ACT_VOTE>&e;</ACT_VOTE></ACTION></HISTORY></MEASURE>").encode()
    saved, d = _saved_ms(tmp_path, xml)
    assert vj.vote_page_urls("ms", saved, d)[0] == []   # the file's text must never reach a URL


def test_the_vote_pages_get_what_the_bill_pages_left_of_the_sixty_get_cap(tmp_path, monkeypatch):
    bills = [f"{_MS_HOST}/documents/2026/xml/HB{n:04d}.xml" for n in range(1, 56)]  # 55 bill pages: 5 GETs left of 60
    answers = {u: (_ms_xml(f"../../../../Senate/votes/2026/S{n:04d}.pdf", f"../../../../House/votes/2026/H{n:04d}.pdf"), 200)
               for n, u in enumerate(bills, 1)}
    result, src, _, votes, _ = _gate_d_ms(tmp_path, monkeypatch, answers, urls=bills)
    assert len(src.gets) == 60 and src.gets[:55] == bills       # 55 bill pages + 5 vote pages = the 60-GET cap
    assert votes["gets"] == 5 and votes["left_out_by_cap"] == 105
    assert any("vote-pages: 105 more vote page(s) were found and not asked for (cap 5" in d for d in result.details)


def test_a_vote_page_redirect_is_followed_within_the_remaining_sixty_get_budget_and_no_further(tmp_path, monkeypatch):
    # OPEN-1121 x OPEN-1122: the remaining budget (60 minus the bill-page GETs, hops included) is the vote list's GET cap, not the
    # number of vote URLs: one vote page with 2 GETs left may follow its one hop; with only 1 left the hop is refused.
    first = f"{_MS_HOST}/Senate/votes/2026/S0001.pdf"
    for n_bills, followed in ((58, True), (59, False)):
        bills = [f"{_MS_HOST}/documents/2026/xml/HB{n:04d}.xml" for n in range(1, n_bills + 1)]
        answers = {u: (_ms_xml("../../../../Senate/votes/2026/S0001.pdf"), 200) for u in bills}
        answers[first] = _redirect(first + "?x=1")
        answers[first + "?x=1"] = (b"%PDF", 200)
        _, src, _, votes, _ = _gate_d_ms(tmp_path / str(n_bills), monkeypatch, answers, urls=bills)
        assert (len(src.gets) == 60 and src.gets[-1] == first + "?x=1") if followed else (len(src.gets) == 60 and src.gets[-1] == first)
        assert (votes["stopped"] is None) if followed else ("GET cap of 1" in votes["stopped"])


def test_no_vote_page_is_asked_for_when_the_bill_pages_used_all_sixty(tmp_path, monkeypatch):
    bills = [f"{_MS_HOST}/documents/2026/xml/HB{n:04d}.xml" for n in range(1, 61)]
    answers = {u: (_ms_xml(f"../../../../Senate/votes/2026/S{n:04d}.pdf"), 200) for n, u in enumerate(bills, 1)}
    _, src, _, votes, _ = _gate_d_ms(tmp_path, monkeypatch, answers, urls=bills)
    assert src.gets == bills and votes["gets"] == 0 and votes["left_out_by_cap"] == 60


def test_a_refused_vote_page_stops_the_vote_run_and_is_reported(tmp_path, monkeypatch):
    answers = {**_MS_ANSWERS, _MS_VOTE: (b"", 403),
               _MS_BILL: (_ms_xml("../../../../Senate/votes/2026/S0100.pdf", "../../../../Senate/votes/2026/S0101.pdf"), 200)}
    result, src, _, votes, _ = _gate_d_ms(tmp_path, monkeypatch, answers)
    assert src.gets == [_MS_BILL, _MS_VOTE]  # the second vote page is not requested after the 403
    assert votes["stopped"] and any("vote-pages: stopped" in d for d in result.details)


def test_a_vote_page_on_another_host_is_refused_before_any_request(tmp_path, monkeypatch):
    answers = {_MS_BILL: (_ms_xml("../../../../Senate/votes/S1.pdf"), 200)}
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    src = _PageSource(answers)
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS, sources=("https://elsewhere.test/bill",))
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ms", None, 5, str(tmp_path / "d"),
                                 save_pages_urls=[_MS_BILL], page_summary={}, bill_pages=True, vote_pages=True, vote_summary={})
    assert src.gets == []  # the bill page itself was refused (not the state's bill site), so no vote page follows


def test_result_json_records_save_vote_pages_only_when_used(tmp_path, monkeypatch):
    default = _emit(tmp_path / "d", monkeypatch)
    used = _emit(tmp_path / "u", monkeypatch, save_vote_pages=True)
    assert "save_vote_pages" not in default and "vote_pages" not in default
    assert used["save_vote_pages"] is True and "vote_pages" in used
    assert {k: v for k, v in used.items() if k not in ("save_vote_pages", "vote_pages")} == default


def test_save_vote_pages_is_refused_without_bill_pages_and_for_a_state_with_no_rule(tmp_path, capsys):
    import pytest

    lst = tmp_path / "list.txt"
    lst.write_text("https://ndlegis.gov/assembly/x/bill-overview/bo1.html\n", encoding="utf-8")
    cases = [["ms", "--fargate", "--save-vote-pages"],
             ["co", "--fargate", "--save-bill-pages", str(lst), "--save-vote-pages"]]
    with patch.object(vj, "load_and_validate", side_effect=AssertionError("must be refused before anything runs")):
        for argv in cases:
            with pytest.raises(SystemExit):
                vj.main(argv)
    err = capsys.readouterr().err
    assert "needs --save-bill-pages" in err and "only defined for ms, nd" in err
    seen = []
    with patch.object(vj, "load_and_validate", side_effect=lambda *a: seen.append(1) or (_ for _ in ()).throw(RuntimeError("stop here"))):
        for st in ("nd", "MS"):
            try:
                vj.main([st, "--fargate", "--save-bill-pages", str(lst), "--save-vote-pages"])
            except RuntimeError:
                pass
    assert len(seen) == 2


# ── OPEN-1121: the page saver follows a redirect to the declared host, and only there ─────────────────────────

_HTTP = "http://leg.colorado.gov/bills/HB26-1033"
_HTTPS = f"{_CO_HOST}/bills/HB26-1033"


def _redirect(to, status=301):
    return (b"", status, {"Location": to})


def test_an_http_to_https_redirect_on_the_declared_host_is_followed_once_and_saved_under_the_original_name(tmp_path):
    src = _PageSource({_HTTP: _redirect(_HTTPS)})
    summary, src, clock, out = _pages(tmp_path, [_HTTP], src, get_cap=10)
    assert src.gets == [_HTTP, _HTTPS] and src.kw_seen == {"allow_redirects": False}   # the client is never told to follow
    assert summary["gets"] == 2 and not summary["stopped"]
    assert os.listdir(out) == ["page_bills-HB26-1033.html"]   # the ORIGINAL address's name
    entry = summary["pages"][0]
    assert entry["status"] == 200 and entry["redirected_to"] == [_HTTPS]
    assert entry["outcome"] == f"saved as page_bills-HB26-1033.html (after 1 redirect(s) to {_HTTPS})"


def test_the_page_is_saved_under_the_original_addresss_name_not_the_redirect_targets(tmp_path):
    old, new = f"{_CO_HOST}/bills/old-number", f"{_CO_HOST}/bills/renamed-bill/"
    summary, src, _, out = _pages(tmp_path, [old], _PageSource({old: _redirect(new)}), get_cap=10)
    assert src.gets == [old, new]
    assert os.listdir(out) == ["page_bills-old-number.html"]          # the target's name would be page_bills-renamed-bill.html
    assert summary["saved"][0]["url"] == old and summary["pages"][0]["redirected_to"] == [new]


def test_a_redirect_to_another_port_is_not_followed_and_gets_no_request(tmp_path):
    for label, start, target in (("https8443", _HTTPS, "https://leg.colorado.gov:8443/bills/x"),
                                 ("http8080", _HTTP, "http://leg.colorado.gov:8080/bills/x"),
                                 ("to-low-port", _HTTPS, "https://leg.colorado.gov:22/bills/x")):
        summary, src, _, _ = _pages(tmp_path / label, [start], _PageSource({start: _redirect(target)}), get_cap=10)
        assert src.gets == [start], label
        assert "uses port" in summary["stopped"] and summary["pages"][0]["status"] == 301, label


def test_the_default_port_and_the_pages_own_explicit_port_are_followed(tmp_path):
    ported = "https://leg.colorado.gov:8443/bills/a"
    cases = (("default443", _HTTP, "https://leg.colorado.gov:443/bills/x"),   # http -> https, the default port written out
             ("default80", _HTTP, "http://leg.colorado.gov:80/bills/x"),
             ("same-explicit", ported, "https://leg.colorado.gov:8443/bills/b"))   # the page's own port stays
    for label, start, target in cases:
        summary, src, _, _ = _pages(tmp_path / label, [start], _PageSource({start: _redirect(target)}), get_cap=10)
        assert src.gets == [start, target] and not summary["stopped"], label
    _, src, _, _ = _pages(tmp_path / "plain", [ported], _PageSource({ported: _redirect("https://leg.colorado.gov/bills/x")}), get_cap=10)
    assert len(src.gets) == 2   # back to the default port is the same site too


def test_a_relative_location_on_the_same_host_is_resolved_and_followed(tmp_path):
    src = _PageSource({_HTTPS: _redirect("/bills/HB26-1033/")})
    summary, src, _, _ = _pages(tmp_path, [_HTTPS], src, get_cap=10)
    assert src.gets == [_HTTPS, f"{_CO_HOST}/bills/HB26-1033/"] and not summary["stopped"]


def test_a_redirect_to_another_host_is_not_requested_and_ends_the_run(tmp_path):
    src = _PageSource({_CO_PAGES[0]: _redirect("https://elsewhere.test/bills/HB26-1033")})
    summary, src, _, out = _pages(tmp_path, _CO_PAGES, src)
    assert src.gets == _CO_PAGES[:1]   # the target is never asked for, nor the next page
    assert summary["pages"][0]["status"] == 301 and "host 'elsewhere.test'" in summary["stopped"] and not out.exists()
    assert summary["pages"][1]["outcome"].startswith("not requested")


def test_a_subdomain_a_port_free_other_scheme_or_a_secret_in_the_address_is_not_followed(tmp_path):
    for label, target in (("a subdomain", "https://www.leg.colorado.gov/bills/x"), ("ftp", "ftp://leg.colorado.gov/x"),
                          ("key=", f"{_CO_HOST}/bills/x?Key=SECRET123"), ("javascript", "javascript:alert(1)")):
        summary, src, _, _ = _pages(tmp_path / label.replace("=", "_"), [_HTTPS], _PageSource({_HTTPS: _redirect(target)}))
        assert src.gets == [_HTTPS], label
        assert "redirect not followed" in summary["stopped"], label
        assert "SECRET123" not in summary["stopped"], label


def test_a_malformed_location_is_a_clean_stop_not_a_crash_and_no_target_is_requested(tmp_path):
    for label, bad in (("ipv6", "http://[::1"), ("ipv6b", "https://leg.colorado.gov:80[/x")):
        summary, src, _, _ = _pages(tmp_path / label, [_HTTPS], _PageSource({_HTTPS: _redirect(bad)}), get_cap=10)
        assert src.gets == [_HTTPS], label
        assert "not a valid URL" in summary["stopped"] or "redirect not followed" in summary["stopped"], label
        assert summary["pages"][0]["status"] == 301, label


def test_a_key_in_the_path_of_the_target_is_not_followed_either(tmp_path):
    summary, src, _, _ = _pages(tmp_path, [_HTTPS], _PageSource({_HTTPS: _redirect(f"{_CO_HOST}/bills;key=SECRET789/x")}), get_cap=10)
    assert src.gets == [_HTTPS] and "'key='" in summary["stopped"] and "SECRET789" not in summary["stopped"]


def test_only_301_302_307_308_are_followed_so_a_303_ends_the_run(tmp_path):
    followed = []
    for status in (301, 302, 307, 308, 303):
        summary, src, _, _ = _pages(tmp_path / str(status), [_HTTPS], _PageSource({_HTTPS: _redirect(f"{_CO_HOST}/new", status)}), get_cap=10)
        followed.append((status, len(src.gets)))
    assert followed == [(301, 2), (302, 2), (307, 2), (308, 2), (303, 1)]


def test_a_redirect_with_no_location_header_ends_the_run(tmp_path):
    summary, src, _, _ = _pages(tmp_path, [_HTTPS], _PageSource({_HTTPS: "redirect"}))
    assert src.gets == [_HTTPS] and "no Location header" in summary["stopped"] and summary["pages"][0]["status"] == 301


def test_two_hops_are_followed_and_a_third_redirect_stops_with_three_gets(tmp_path):
    a, b, c = f"{_CO_HOST}/a", f"{_CO_HOST}/b", f"{_CO_HOST}/c"
    src = _PageSource({a: _redirect(b, 302), b: _redirect(c, 307), c: (_PAGE_HTML, 200)})
    summary, src, _, _ = _pages(tmp_path / "two", [a], src, get_cap=10)
    assert src.gets == [a, b, c] and summary["pages"][0]["redirected_to"] == [b, c] and not summary["stopped"]
    loop = _PageSource({a: _redirect(b), b: _redirect(c), c: _redirect(a, 308)})
    summary, loop, _, out = _pages(tmp_path / "three", [a], loop, get_cap=10)
    assert loop.gets == [a, b, c] and "more than 2 redirects" in summary["stopped"] and not out.exists()   # a loop cannot run on


def test_every_hop_keeps_the_pause_by_the_injected_clock(tmp_path):
    src = _PageSource({_HTTP: _redirect(_HTTPS)})
    summary, _, clock, _ = _pages(tmp_path, [_HTTP, _CO_PAGES[1]], src, min_gap=10, get_cap=10)
    assert src.gets == [_HTTP, _HTTPS, _CO_PAGES[1]]
    assert len(clock.slept) == 2 and all(abs(x - 10) < 1e-6 for x in clock.slept)   # before the hop and before the next URL


def test_the_followed_hops_count_against_the_get_cap_so_later_pages_are_not_asked_for(tmp_path):
    urls = [f"{_CO_HOST}/p{n}" for n in range(4)]
    src = _PageSource({u: _redirect(u + "/") for u in urls})
    summary, src, _, out = _pages(tmp_path, urls, src, get_cap=5)
    assert len(src.gets) == 5 and summary["gets"] == 5          # p0, p0/, p1, p1/, p2 -- then the cap
    assert "GET cap of 5" in summary["stopped"]
    assert [e["outcome"].startswith("saved") for e in summary["pages"][:2]] == [True, True]
    assert summary["pages"][3]["outcome"].startswith("not requested")


def test_the_default_cap_is_the_number_of_urls_so_a_redirect_uses_up_a_later_page(tmp_path):
    src = _PageSource({_CO_PAGES[0]: _redirect(_CO_PAGES[0] + "/")})
    summary, src, _, _ = _pages(tmp_path, _CO_PAGES, src)   # 3 URLs: 3 GETs at most
    assert len(src.gets) == 3 and "GET cap of 3" in summary["stopped"]


def _gate_d_bill_pages(tmp_path, monkeypatch, answers, urls, **module):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    for name, value in module.items():
        monkeypatch.setattr(vj, name, value)
    real = vj.save_pages
    monkeypatch.setattr(vj, "save_pages", lambda *a, **kw: real(*a, **{**kw, "sleep": lambda s: None}))
    src = _PageSource(answers)
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS)
    summ = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / "data"),
                                 save_pages_urls=urls, page_summary=summ, bill_pages=True)
    return result, src, summ


def test_gate_d_bill_pages_count_followed_hops_against_the_sixty_get_cap_and_off_host_gets_no_get(tmp_path, monkeypatch):
    urls = [f"{_CO_HOST}/b{n}" for n in range(3)]
    answers = {urls[0]: _redirect(urls[0] + "/"), urls[1]: _redirect("https://elsewhere.test/x")}
    result, src, summ = _gate_d_bill_pages(tmp_path, monkeypatch, answers, urls)
    assert src.gets == [urls[0], urls[0] + "/", urls[1]]        # the off-host target was never requested; nor urls[2]
    assert summ["gets"] == 3 and "host 'elsewhere.test'" in summ["stopped"]
    two = urls[:2]   # 2 URLs but a cap of 3: the gate passes the bill-pages cap (not the URL count), and hops count against it
    capped, src2, summ2 = _gate_d_bill_pages(tmp_path / "capped", monkeypatch, {u: _redirect(u + "/") for u in two}, two, MAX_BILL_PAGES=3)
    assert len(src2.gets) == 3 and "GET cap of 3" in summ2["stopped"]


def test_gate_d_save_pages_uses_the_eight_get_cap_with_hops_counted(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    real = vj.save_pages
    monkeypatch.setattr(vj, "save_pages", lambda *a, **kw: real(*a, **{**kw, "sleep": lambda s: None}))
    results = {}
    for label, n in (("four", 4), ("eight", 8)):
        urls = [f"{_CO_HOST}/p{label}{i}" for i in range(n)]
        src = _PageSource({u: _redirect(u + "/") for u in urls})
        cls = _scraper_with_module_headers(src, tmp_path / label, _SCRAPER_HEADERS)
        summ = {}
        vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / label / "data"), save_pages_urls=urls, page_summary=summ)
        results[label] = (len(src.gets), summ["stopped"])
    assert results["four"] == (8, None)                      # 4 pages with a hop each use the whole 8-GET cap, and no more
    assert results["eight"][0] == 8 == vj.MAX_SAVE_PAGES and "GET cap of 8" in results["eight"][1]


# ── OPEN-1089: the state's declared site (juris.url, from the openstates metadata) is always an allowed host, besides the sampled bills' hosts (and nothing else) ──


class _DeclaredSiteJuris:
    def __init__(self, bills_cls, url):
        self.scrapers = {"bills": bills_cls}
        self.url = url


def _no_bill_scraper(src, tmp_path):
    """A scraper whose dry scrape writes no bill (Connecticut's constructor fails: OPEN-1041), so the sampled-source list is empty."""
    class Scraper:
        retry_attempts = 3

        def __init__(self, juris, datadir, strict_validation=False):
            pass

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            list(self.scrape(**kw))

        def get(self, url, **kw):
            return src.get(url, **kw)

    Scraper.__module__ = "fake_ct_bills"
    return Scraper


_CT_PAGE = "https://www.cga.ct.gov/asp/menu/legdownload.asp"
_AZ_PAGE = "https://www.azleg.gov/rules/"


def _gate_d_pages(tmp_path, monkeypatch, urls, juris_url, bills=False, **kw):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    monkeypatch.setattr(vj, "save_pages", (lambda real: lambda *a, **k: real(*a, **{**k, "sleep": lambda s: None}))(vj.save_pages))
    src = _PageSource() if bills else _PageSource(need=None)
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS) if bills else _no_bill_scraper(src, tmp_path)
    summ = {}
    vj.run_gate_d(_DeclaredSiteJuris(cls, juris_url), "st", None, 5, str(tmp_path / "data"), save_pages_urls=urls, page_summary=summ, **kw)
    return summ, src


def test_no_bill_sampled_allows_the_declared_site_host_connecticut_and_arizona(tmp_path, monkeypatch):
    for page, site in ((_CT_PAGE, "http://www.cga.ct.gov"), (_AZ_PAGE, "https://www.azleg.gov/")):
        summ, src = _gate_d_pages(tmp_path / site.split("/")[2], monkeypatch, [page], site)
        assert src.gets == [page] and len(summ["saved"]) == 1
        assert list(summ["allowed_hosts"].values()) == ["declared site"]  # the report names where the host came from
        assert f"{site.split('/')[2]} (declared site)" in vj.page_report_lines(summ, None)[0]


def test_no_bill_sampled_still_refuses_a_third_party_or_other_state_host_and_a_look_alike(tmp_path, monkeypatch):
    urls = ["https://evil.example/x", "https://www.azleg.gov/rules/", "https://www.cga.ct.gov.evil.example/x", "ftp://www.cga.ct.gov/x",
            "https://evilwww.cga.ct.gov/x", "https://x.www.cga.ct.gov/x", "https://cga.ct.gov/x"]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, "http://www.cga.ct.gov")
    assert src.gets == [] and all(e["outcome"].startswith("refused before any request") for e in summ["pages"])
    assert "www.cga.ct.gov (declared site)" in summ["pages"][0]["outcome"]  # a refusal says which hosts are allowed


def test_no_bill_and_no_declared_site_allows_nothing(tmp_path, monkeypatch):
    for url in (None, "", "not a url", "ftp://ftp.cga.ct.gov/pub"):
        summ, src = _gate_d_pages(tmp_path, monkeypatch, [_CT_PAGE], url)
        assert src.gets == [] and summ["allowed_hosts"] == {}, url


def test_a_sampled_bill_host_and_the_declared_host_are_both_allowed_and_nothing_else(tmp_path, monkeypatch):
    # Arizona shape: bills sampled on one host, the rules page on the declared www host (fake leg.colorado.gov stands for apps.azleg.gov)
    urls = [_CO_PAGES[0], _CT_PAGE, "https://evil.example/x", "https://www.cga.ct.gov.evil.example/x", "https://other-state.test/x"]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, "http://www.cga.ct.gov", bills=True)
    assert src.gets == [_CO_PAGES[0], _CT_PAGE]
    assert summ["allowed_hosts"] == {"leg.colorado.gov": "sampled bill", "www.cga.ct.gov": "declared site"}


def test_declared_and_sampled_host_the_same_gets_both_labels_and_no_subdomain_or_suffix_match(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, ["https://sub.leg.colorado.gov/x", "https://leg.colorado.gov/bills/HB26-1033"],
                              "https://leg.colorado.gov/", bills=True)
    assert summ["allowed_hosts"] == {"leg.colorado.gov": "sampled bill, declared site"}
    assert src.gets == ["https://leg.colorado.gov/bills/HB26-1033"]  # a subdomain is not the declared host


def test_the_state_shapes_arizona_north_dakota_minnesota_oklahoma_are_accepted_beside_a_sampled_bill(tmp_path, monkeypatch):
    for site in ("https://www.azleg.gov/", "https://www.legis.nd.gov", "https://www.leg.mn.gov/", "https://www.oklegislature.gov"):
        host = site.split("/")[2]
        summ, src = _gate_d_pages(tmp_path / host, monkeypatch, [f"https://{host}/calendar", f"https://x.{host}/y"], site, bills=True)
        assert src.gets == [f"https://{host}/calendar"], host
        assert summ["allowed_hosts"][host] == "declared site"


def test_declared_site_does_not_loosen_caps_stop_or_key_rules(tmp_path, monkeypatch):
    # stop at first refusal: the second page is never asked for
    src = _PageSource(answers={_CT_PAGE: (b"", 503)}, need=None)
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    summ = {}
    vj.run_gate_d(_DeclaredSiteJuris(_no_bill_scraper(src, tmp_path), "http://www.cga.ct.gov"), "st", None, 5, str(tmp_path / "d"),
                  save_pages_urls=[_CT_PAGE, "https://www.cga.ct.gov/other"], page_summary=summ)
    assert src.gets == [_CT_PAGE] and summ["stopped"]
    # no key= in the bill-pages mode, even on the declared host
    summ, src = _gate_d_pages(tmp_path / "k", monkeypatch, [_CT_PAGE + "?key=1", _CT_PAGE], "http://www.cga.ct.gov", bill_pages=True)
    assert src.gets == [_CT_PAGE] and summ["pages"][0]["url"] == "(URL withheld)"
    # the 8-page cap is still argument parsing
    assert vj.MAX_SAVE_PAGES == 8 and vj.MIN_PAGE_GAP_SECONDS == 10


def test_declared_site_hosts_reads_only_the_jurisdictions_own_url():
    class J:
        url = "HTTP://WWW.CGA.CT.GOV/path"
    assert vj.declared_site_hosts(J()) == {"www.cga.ct.gov"} and vj.declared_site_hosts(object()) == set()


# ── OPEN-1107: --record-responses N (the bodies the scraper's own GETs and POSTs got in the dry scrape) ──

_RI = "https://status.rilegislature.gov"


class _RecScraper:
    """Like scrapelib's Scraper: get() and post() both go through request(), which answers from `answers`
    ((method, url) -> (body, status)); every call is logged with what the caller passed."""

    def __init__(self, answers=None):
        self.answers, self.calls = answers or {}, []

    def request(self, method, url, params=None, data=None, headers=None, **kw):
        self.calls.append((method, url, params, data, headers))
        body, status = self.answers.get((method, url), (b"<html>ok " + url.encode() + b"</html>", 200))
        return _Resp(body, status)

    def get(self, url, **kw):
        return self.request("GET", url, **kw)

    def post(self, url, data=None, **kw):
        return self.request("POST", url, data=data, **kw)


def _record(tmp_path, scraper, limit, **kw):
    out = tmp_path / "responses"
    return vj.record_scraper_responses(scraper, limit, str(out), **kw), out


def test_record_responses_saves_get_and_post_in_order_by_method_and_path(tmp_path):
    sc = _RecScraper()
    summary, out = _record(tmp_path, sc, 10)
    sc.get(f"{_RI}/RIGL/title-1")
    sc.post(f"{_RI}/search", data={"billnumber": "H 7001"})
    sc.get(f"{_RI}/RIGL/title-2")
    assert sorted(os.listdir(out)) == ["response_001_GET_RIGL-title-1.body", "response_002_POST_search.body", "response_003_GET_RIGL-title-2.body"]
    assert [(e["method"], e["host"], e["path"], e["status"]) for e in summary["saved"]] == [
        ("GET", "status.rilegislature.gov", "/RIGL/title-1", 200), ("POST", "status.rilegislature.gov", "/search", 200),
        ("GET", "status.rilegislature.gov", "/RIGL/title-2", 200)]
    assert (out / "response_002_POST_search.body").read_bytes() == b"<html>ok " + f"{_RI}/search".encode() + b"</html>"
    assert summary["saved"][1]["bytes"] == len((out / "response_002_POST_search.body").read_bytes()) and summary["seen"] == 3


def test_record_responses_stops_at_the_cap_and_keeps_the_first_ones(tmp_path):
    sc = _RecScraper()
    summary, out = _record(tmp_path, sc, 2)
    for n in range(5):
        sc.get(f"{_RI}/p{n}")
    assert sorted(os.listdir(out)) == ["response_001_GET_p0.body", "response_002_GET_p1.body"]
    assert len(summary["saved"]) == 2 and summary["seen"] == 5 and len(sc.calls) == 5  # the scraper's own requests all went on


def test_record_responses_never_saves_request_headers_form_data_or_query_values(tmp_path):
    import json

    sc = _RecScraper()
    summary, out = _record(tmp_path, sc, 5)
    sc.post(f"{_RI}/search?key=SECRETKEY&token=TOK&apikey=AK&api_key=AK2&page=2", data={"viewstate": "SESSIONSTATE", "pw": "FORMSECRET"},
            headers={"X-API-Key": "HEADERSECRET"}, params={"key": "PARAMSECRET"})
    sc.get(f"{_RI}/a;key=PATHSECRET/b;token=PT")
    everything = json.dumps(summary) + "".join(f"{n}" for n in os.listdir(out)) + "".join(vj.response_report_lines(summary))
    for secret in ("SECRETKEY", "TOK", "AK2", "AK", "SESSIONSTATE", "FORMSECRET", "HEADERSECRET", "PARAMSECRET", "PATHSECRET", "PT", "page=2", "?"):
        assert secret not in everything, secret
    assert [e["path"] for e in summary["saved"]] == ["/search", "/a;key=/b;token="]  # the query is dropped, a key in the path is blanked


def test_record_responses_skips_non_200_empty_and_oversize_without_using_a_slot(tmp_path):
    sc = _RecScraper({("GET", f"{_RI}/404"): (b"gone", 404), ("GET", f"{_RI}/301"): (b"x", 301), ("GET", f"{_RI}/empty"): (b"", 200),
                      ("GET", f"{_RI}/big"): (b"x" * 11, 200),
                      ("GET", f"{_RI}/good"): (b"good", 200), ("GET", f"{_RI}/later"): (b"later", 200)})
    summary, out = _record(tmp_path, sc, 1, max_bytes=10)
    for p in ("404", "301", "empty", "big", "good", "later"):
        sc.get(f"{_RI}/{p}")
    assert os.listdir(out) == ["response_001_GET_good.body"]
    assert summary["skipped_oversize"] == 1 and summary["seen"] == 6
    assert "1 skipped as over" in vj.response_report_lines(summary)[0]


def test_record_responses_is_transparent_same_object_same_arguments_errors_pass_through(tmp_path):
    sc = _RecScraper()
    real_answer = _Resp(b"body")
    sc.request = lambda method, url, **kw: real_answer  # a replaced client: the wrapper wraps whatever was there
    summary, _ = _record(tmp_path, sc, 5)
    assert sc.post(f"{_RI}/x", data={"a": 1}) is real_answer and sc.get(f"{_RI}/y") is real_answer
    sc2 = _RecScraper()
    _record(tmp_path / "two", sc2, 5)
    sc2.post(f"{_RI}/x", data={"a": 1}, headers={"H": "v"}, timeout=3)
    assert sc2.calls == [("POST", f"{_RI}/x", None, {"a": 1}, {"H": "v"})]  # exactly one request, arguments untouched

    class Boom(_RecScraper):
        def request(self, *a, **kw):
            raise TimeoutError("read timed out")

    sc3 = Boom()
    s3, out3 = _record(tmp_path / "three", sc3, 5)
    try:
        sc3.get(f"{_RI}/x")
        raise AssertionError("the scraper's own error must reach the scraper")
    except TimeoutError:
        pass
    assert s3["saved"] == [] and not out3.exists()


def test_record_responses_a_save_error_is_counted_and_the_scraper_still_gets_its_answer(tmp_path):
    sc = _RecScraper()
    blocker = tmp_path / "responses"
    blocker.write_text("a file where the folder should be")
    summary = vj.record_scraper_responses(sc, 5, str(blocker))
    assert sc.get(f"{_RI}/x").status_code == 200
    assert summary["save_errors"] == 1 and summary["saved"] == []


def test_record_responses_keeps_both_files_when_paths_sanitise_alike_and_can_be_stopped(tmp_path):
    sc = _RecScraper()
    summary, out = _record(tmp_path, sc, 5)
    sc.get(f"{_RI}/a-b")
    sc.get(f"{_RI}/a/b")
    assert len(os.listdir(out)) == 2
    vj.stop_recording_responses(sc)
    sc.get(f"{_RI}/c")
    assert len(os.listdir(out)) == 2 and "request" not in sc.__dict__


def _recording_scraper_class(requests_made):
    import json as _json

    class Scraper(_RecScraper):
        def __init__(self, juris, datadir, strict_validation=False):
            super().__init__()
            self.datadir, self.retry_attempts = datadir, 5

        def scrape(self, **kw):
            return iter(())

        def do_scrape(self, **kw):
            for method, path in requests_made:
                (self.post if method == "POST" else self.get)(f"{_RI}{path}")
            with open(os.path.join(self.datadir, "bill_1.json"), "w") as f:
                _json.dump({"identifier": "H 1", "sources": [{"url": f"{_RI}/"}], "versions": []}, f)

        def post_scrape_get(self, url):
            return self.get(url)

    return Scraper


def test_gate_d_records_the_dry_scrapes_own_requests_and_not_later_ones(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    cls = _recording_scraper_class([("GET", "/"), ("POST", "/search"), ("POST", "/search"), ("GET", "/bill/1")])
    summ = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "data"), record_responses=3, response_summary=summ)
    folder = tmp_path / "data" / "_probe" / "ri" / "responses"
    assert sorted(os.listdir(folder)) == ["request-log.jsonl", "response_001_GET_index.body", "response_002_POST_search.body", "response_003_POST_search.body"]
    assert result.status == "pass" and len(summ["saved"]) == 3 and summ["seen"] == 4
    assert any(d.startswith("responses: 3 of up to 3 saved from 4 request(s)") for d in result.details)
    assert any(d.startswith("responses: POST status.rilegislature.gov/search: status 200") for d in result.details)
    assert sorted(vj.sample_manifest(str(tmp_path / "data"))) == [os.path.join("_probe", "ri", "bill_1.json"), os.path.join("_probe", "ri", "responses", "request-log.jsonl")]  # saved bodies are not sample files; the request log is (OPEN-1287)


def test_gate_d_default_records_nothing_and_changes_nothing(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    made = [("GET", "/"), ("POST", "/search")]
    cls = _recording_scraper_class(made)
    plain, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "a"))
    zero, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "b"), record_responses=0, response_summary={})
    strip = lambda g: [d for d in g.details if not d.startswith("wall clock") and not d.startswith("avg per-bill")]  # noqa: E731
    assert (plain.status, strip(plain)) == (zero.status, strip(zero))
    assert not (tmp_path / "a" / "_probe" / "ri" / "responses").exists() and not (tmp_path / "b" / "_probe" / "ri" / "responses").exists()
    assert not any(d.startswith("responses:") for d in zero.details)


def test_result_json_records_record_responses_only_when_used(tmp_path, monkeypatch):
    default = _emit(tmp_path / "d", monkeypatch)
    zero = _emit(tmp_path / "z", monkeypatch, record_responses=0)
    assert default == zero and "record_responses" not in zero and "responses" not in zero
    used = _emit(tmp_path / "u", monkeypatch, record_responses=5)
    assert used["record_responses"] == 5 and "responses" in used
    assert {k: v for k, v in used.items() if k not in ("record_responses", "responses")} == zero


def test_record_responses_option_is_refused_before_anything_runs(capsys):
    import pytest

    cases = [["ri", "--record-responses", "3"], ["ri", "--fargate", "--record-responses", "41"], ["ri", "--fargate", "--record-responses", "-1"],
             ["ri", "--from-dir", "x", "--record-responses", "3"]]
    with patch.object(vj, "load_and_validate", side_effect=AssertionError("must be refused before anything runs")):
        for argv in cases:
            with pytest.raises(SystemExit):
                vj.main(argv)
    err = capsys.readouterr().err
    assert "only works with --fargate" in err and "takes 1 to 40 (got 41)" in err and "(got -1)" in err
    with patch.object(vj, "load_and_validate", side_effect=RuntimeError("stop here")):
        for n in ("1", "40"):
            with pytest.raises(RuntimeError):
                vj.main(["ri", "--fargate", "--record-responses", n])


def test_gate_d_stops_recording_before_the_page_saver_runs(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    cls = _recording_scraper_class([("POST", "/search")])
    summ, pages = {}, {}
    vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "data"), record_responses=5, response_summary=summ,
                  save_pages_urls=[f"{_RI}/page"], page_summary=pages)
    assert pages["gets"] == 1 and len(pages["saved"]) == 1  # the page saver did fetch
    assert sorted(os.listdir(tmp_path / "data" / "_probe" / "ri" / "responses")) == ["request-log.jsonl", "response_001_POST_search.body"] and summ["seen"] == 1


# ── OPEN-1127: a raised HTTPError (the refusal) is saved too, so Illinois' 403 can be read ──

class _RefusedResp(_Resp):
    def __init__(self, body=b"Forbidden", status=403, headers=None):
        super().__init__(body, status)
        self.headers = headers or {}


class _HTTPErr(Exception):
    """Like scrapelib.HTTPError: carries .response."""

    def __init__(self, response):
        super().__init__(f"{response.status_code} while retrieving x")
        self.response = response


_NASTY_HEADERS = {"Content-Type": "text/html", "Server": "AkamaiGHost", "Set-Cookie": "SESSIONCOOKIE=1", "Cookie": "COOKIEVAL",
                  "Authorization": "Bearer AUTHSECRET", "X-Api-Key": "APIKEYSECRET", "X-Auth-Token": "TOKENSECRET", "Date": "Mon, 30 Nov 2026"}


def _refusing(answers):
    """A scraper whose request raises _HTTPErr for the (method, url) pairs in `answers` (an exception or a _RefusedResp)."""
    class Refusing(_RecScraper):
        def request(self, method, url, **kw):
            self.calls.append((method, url))
            a = answers.get(url)
            if isinstance(a, BaseException):
                raise a
            if a is not None:
                raise _HTTPErr(a)
            return _Resp(b"fine", 200)
    return Refusing()


def test_a_raised_http_error_is_saved_with_status_allow_listed_headers_and_body_and_reraised_unchanged(tmp_path):
    resp = _RefusedResp(b"<html>Access Denied ref 123</html>", 403, dict(_NASTY_HEADERS, **{"Content-Length": "34"}))
    err = _HTTPErr(resp)
    sc = _refusing({f"{_RI}/GetGeneralAssemblies": err})
    summary, out = _record(tmp_path, sc, 3)
    try:
        sc.get(f"{_RI}/GetGeneralAssemblies")
        raise AssertionError("must re-raise")
    except _HTTPErr as caught:
        assert caught is err and caught.response is resp and str(caught) == "403 while retrieving x"
    assert os.listdir(out) == ["error_001_GET_GetGeneralAssemblies.http"]
    text = (out / "error_001_GET_GetGeneralAssemblies.http").read_bytes()
    assert text == (b"HTTP 403\nContent-Type: text/html\nContent-Length: 34\nServer: AkamaiGHost\nDate: Mon, 30 Nov 2026\n\n"
                    b"<html>Access Denied ref 123</html>")
    assert summary["errors"] == [{"file": "error_001_GET_GetGeneralAssemblies.http", "method": "GET", "host": "status.rilegislature.gov",
                                  "path": "/GetGeneralAssemblies", "status": 403, "bytes": 34}] and summary["seen"] == 1 and summary["saved"] == []


def test_refusal_headers_cookies_and_secrets_never_reach_a_file_a_file_name_or_the_report(tmp_path):
    import json

    resp = _RefusedResp(b"denied", 403, dict(_NASTY_HEADERS, Location="https://USERINFO:PW@status.rilegislature.gov/login/PATHTOK?sig=SIGVAL&code=CODEVAL&state=ST#FRAGSECRET"))
    sc = _refusing({f"{_RI}/a;key=PATHSECRET/b?apikey=QSECRET": _HTTPErr(resp)})
    summary, out = _record(tmp_path, sc, 3)
    with __import__("pytest").raises(_HTTPErr):
        sc.post(f"{_RI}/a;key=PATHSECRET/b?apikey=QSECRET", data={"pw": "FORMSECRET"}, headers={"Authorization": "REQAUTH"})
    everything = (json.dumps(summary) + "".join(os.listdir(out)) + "".join(vj.response_report_lines(summary))
                  + "".join((out / n).read_text() for n in os.listdir(out)))
    for secret in ("SESSIONCOOKIE", "COOKIEVAL", "AUTHSECRET", "APIKEYSECRET", "TOKENSECRET", "LOCTOKEN", "PATHSECRET", "QSECRET", "FORMSECRET",
                   "REQAUTH", "USERINFO", "SIGVAL", "CODEVAL", "FRAGSECRET", "Set-Cookie", "Authorization", "X-Api-Key", "X-Auth-Token"):
        assert secret not in everything, secret
    assert "Location: https://status.rilegislature.gov/login/PATHTOK\n" in everything and "AkamaiGHost" in everything  # the allow-list still passes the rest


def test_a_timeout_or_connection_error_saves_nothing_and_still_raises(tmp_path):
    for exc in (TimeoutError("read timed out"), ConnectionError("reset"), _HTTPErr(type("NoResp", (), {"status_code": None})())):
        sc = _refusing({f"{_RI}/x": exc})
        summary, out = _record(tmp_path / type(exc).__name__, sc, 3)
        with __import__("pytest").raises(type(exc)):
            sc.get(f"{_RI}/x")
        assert summary["errors"] == [] and summary["saved"] == [] and not out.exists() and summary["seen"] == 1


def test_refusal_body_is_cut_at_64_kb_and_the_error_cap_is_separate_from_the_success_cap(tmp_path):
    big = _RefusedResp(b"x" * (64 * 1024 + 500), 429)
    sc = _refusing({f"{_RI}/e{n}": big for n in range(8)})
    summary, out = _record(tmp_path, sc, 1)
    for n in range(8):
        with __import__("pytest").raises(_HTTPErr):
            sc.get(f"{_RI}/e{n}")
    sc.get(f"{_RI}/ok1")
    sc.get(f"{_RI}/ok2")
    names = sorted(os.listdir(out))
    assert names == [f"error_{n:03d}_GET_e{n - 1}.http" for n in range(1, 6)] + ["response_001_GET_ok1.body"]  # 5 errors, 1 success: separate caps
    assert vj.MAX_RECORD_ERRORS == 5 and summary["errors_over_cap"] == 3 and len(summary["errors"]) == 5
    assert summary["errors"][0]["bytes"] == 64 * 1024 and len((out / names[0]).read_bytes()) == len(b"HTTP 429\n\n") + 64 * 1024
    assert "5 of up to 5 refusals" in vj.response_report_lines(summary)[-6] and "3 more not saved" in vj.response_report_lines(summary)[-6]
    assert any("refused, status 429, size 65536 bytes, saved as error_001_GET_e0.http" in l for l in vj.response_report_lines(summary))


def test_a_returned_200_and_a_returned_non_200_are_unchanged_by_the_error_capture(tmp_path):
    sc = _RecScraper({("GET", f"{_RI}/404"): (b"gone", 404)})
    summary, out = _record(tmp_path, sc, 2)
    assert sc.get(f"{_RI}/404").status_code == 404 and sc.get(f"{_RI}/ok").status_code == 200
    assert os.listdir(out) == ["response_001_GET_ok.body"] and summary["errors"] == [] and summary["seen"] == 2


def test_a_failure_to_save_a_refusal_is_counted_and_the_original_error_still_reaches_the_scraper(tmp_path):
    err = _HTTPErr(_RefusedResp())
    sc = _refusing({f"{_RI}/x": err})
    blocker = tmp_path / "responses"
    blocker.write_text("a file where the folder should be")
    summary = vj.record_scraper_responses(sc, 5, str(blocker))
    with __import__("pytest").raises(_HTTPErr) as caught:
        sc.get(f"{_RI}/x")
    assert caught.value is err and summary["save_errors"] == 1 and summary["errors"] == []


def test_gate_d_a_refused_request_is_saved_reported_and_gate_a_style_error_text_is_the_same(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))

    class Scraper(_RecScraper):
        def __init__(self, juris, datadir, strict_validation=False):
            super().__init__()
            self.datadir = datadir

        def scrape(self, **kw):
            return iter(())

        def request(self, method, url, **kw):
            raise _HTTPErr(_RefusedResp(b"nope", 403, {"Server": "x"}))

        def do_scrape(self, **kw):
            self.get(f"{_RI}/GetGeneralAssemblies")

    plain, _, _ = vj.run_gate_d(_FakeJurisWithBills(Scraper), "il", None, 5, str(tmp_path / "a"))
    summ = {}
    rec, _, _ = vj.run_gate_d(_FakeJurisWithBills(Scraper), "il", None, 5, str(tmp_path / "b"), record_responses=2, response_summary=summ)
    assert plain.status == rec.status == "fail" and plain.summary == rec.summary  # the error line is identical to today
    assert sorted(os.listdir(tmp_path / "b" / "_probe" / "il" / "responses")) == ["error_001_GET_GetGeneralAssemblies.http", "request-log.jsonl"]
    assert any("refused, status 403" in d for d in rec.details) and len(summ["errors"]) == 1
    assert not (tmp_path / "a" / "_probe" / "il" / "responses").exists()


# ── OPEN-1130: the same capture on gate A's get_session_list() (Illinois' 403 happens there, before the dry scrape) ──

class _ReqInfo:
    method = "GET"


class _SessionListResp(_RefusedResp):
    """Like a requests.Response behind raise_for_status(): status, headers, body, the url and the request."""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.url = "https://USERNAME:USERINFOSECRET@ilga.gov/API/Legislation/GetGeneralAssemblies?key=URLKEYSECRET#FRAGSECRET"
        self.request = _ReqInfo()


class _SessionListJuris:
    def __init__(self, exc):
        self.exc = exc

    def get_session_list(self):
        raise self.exc


def _gate_a_403(body=b"<html>Access Denied ref 123</html>", headers=None):
    resp = _SessionListResp(body, 403, dict(_NASTY_HEADERS, **(headers or {})))
    return _HTTPErr(resp)


def _gate_a(tmp_path, exc, limit=3, summary=None):
    summary = new = summary if summary is not None else vj.new_response_summary(limit)
    out = tmp_path / "responses"
    return vj.run_gate_a(_SessionListJuris(exc), "il", (summary, str(out))), new, out


def test_gate_a_a_403_on_the_session_list_is_saved_with_status_allowed_headers_and_body(tmp_path):
    result, summary, out = _gate_a(tmp_path, _gate_a_403(headers={"Content-Length": "34"}))

    assert os.listdir(out) == ["error_001_GET_API-Legislation-GetGeneralAssemblies.http"]
    text = (out / "error_001_GET_API-Legislation-GetGeneralAssemblies.http").read_bytes()
    head, _, body = text.partition(b"\n\n")
    assert head.decode().splitlines() == ["HTTP 403", "Content-Type: text/html", "Content-Length: 34", "Server: AkamaiGHost", "Date: Mon, 30 Nov 2026"]
    assert body == b"<html>Access Denied ref 123</html>"
    assert summary["errors"] == [{"file": "error_001_GET_API-Legislation-GetGeneralAssemblies.http", "method": "GET", "host": "ilga.gov",
                                  "path": "/API/Legislation/GetGeneralAssemblies", "status": 403, "bytes": 34}]
    assert any("gate A's session-list call" in d and "refused, status 403" in d and "not redacted" in d for d in result.details)


def test_gate_a_the_error_line_is_the_same_with_and_without_the_capture(tmp_path):
    plain = vj.run_gate_a(_SessionListJuris(_gate_a_403()), "il")
    recorded, _, _ = _gate_a(tmp_path, _gate_a_403())

    assert plain.status == recorded.status == "fail" and plain.blocking == recorded.blocking
    assert plain.summary == recorded.summary == "get_session_list() raised " + repr(_gate_a_403())
    assert plain.details == []  # no recording asked for: nothing added, nothing saved


def test_gate_a_never_lets_a_cookie_authorization_or_key_reach_a_file_a_name_the_summary_or_the_report(tmp_path):
    import json

    result, summary, out = _gate_a(tmp_path, _gate_a_403())

    everything = b"\n".join([p.name.encode() + b"\n" + p.read_bytes() for p in out.iterdir()])
    everything += json.dumps(summary).encode() + "\n".join(result.details).encode()
    everything += "\n".join(vj.response_report_lines(summary)).encode()
    for secret in (b"SESSIONCOOKIE", b"COOKIEVAL", b"AUTHSECRET", b"APIKEYSECRET", b"TOKENSECRET", b"URLKEYSECRET", b"USERINFOSECRET", b"USERNAME", b"FRAGSECRET", b"Set-Cookie", b"Authorization"):
        assert secret not in everything, secret


def test_gate_a_a_timeout_or_connection_error_saves_nothing_and_the_answer_is_unchanged(tmp_path):
    for exc in (TimeoutError("timed out"), ConnectionError("reset"), _HTTPErr(type("NoStatus", (), {"status_code": None})())):
        result, summary, out = _gate_a(tmp_path, exc)
        assert result.status == "fail" and result.summary == "get_session_list() raised " + repr(exc)
        assert not out.exists() and summary["errors"] == [] and result.details == []


def test_gate_a_the_body_is_cut_at_64_kb(tmp_path):
    _, summary, out = _gate_a(tmp_path, _gate_a_403(body=b"x" * (64 * 1024 + 500)))

    text = next(out.iterdir()).read_bytes()
    assert len(text.partition(b"\n\n")[2]) == 64 * 1024 and summary["errors"][0]["bytes"] == 64 * 1024


def test_gate_a_and_gate_d_share_the_cap_of_five_refusals(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    data = tmp_path / "data"
    out = data / "_probe" / "il" / "responses"
    summary = vj.new_response_summary(2)
    for _ in range(3):  # gate A (three calls stand for three refusals before the scrape)
        vj.run_gate_a(_SessionListJuris(_gate_a_403()), "il", (summary, str(out)))
    assert len(summary["errors"]) == 3

    class Scraper(_RecScraper):
        def __init__(self, juris, datadir, strict_validation=False):
            super().__init__()

        def scrape(self, **kw):
            return iter(())

        def request(self, method, url, **kw):
            raise _HTTPErr(_RefusedResp(b"nope", 403, {"Server": "x"}))

        def do_scrape(self, **kw):
            for n in range(4):
                try:
                    self.get(f"{_RI}/e{n}")
                except _HTTPErr:
                    pass

    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(Scraper), "il", None, 5, str(data), record_responses=2, response_summary=summary)

    assert len(summary["errors"]) == 5 and summary["errors_over_cap"] == 2
    assert sorted(f for f in os.listdir(out) if f != "request-log.jsonl") == [f"error_{n:03d}_GET_{slug}.http" for n, slug in
                                       enumerate(["API-Legislation-GetGeneralAssemblies"] * 3 + ["e0", "e1"], start=1)]
    assert any("2 more not saved (cap reached)" in d for d in result.details)


def test_gate_a_a_failure_to_save_is_counted_and_gate_a_answers_as_before(tmp_path):
    blocker = tmp_path / "blocker"
    blocker.write_text("a file where the folder should be")
    summary = vj.new_response_summary(3)

    result = vj.run_gate_a(_SessionListJuris(_gate_a_403()), "il", (summary, str(blocker / "responses")))

    assert result.status == "fail" and result.summary == "get_session_list() raised " + repr(_gate_a_403())
    assert summary["save_errors"] == 1 and summary["errors"] == []


def test_main_gives_gate_a_and_gate_d_the_same_summary_only_when_asked(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    seen = {}

    def fake_a(juris, module_name, refusals=None):
        seen["a"] = refusals
        return vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])

    def fake_d(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None, **kw):
        seen["d"] = kw.get("response_summary")
        return _passing("D"), [], None

    def run(args):
        seen.clear()
        with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
                patch.object(vj, "run_gate_a", side_effect=fake_a), patch.object(vj, "run_gate_b", return_value=_passing("B")), \
                patch.object(vj, "run_gate_d", side_effect=fake_d), patch.object(vj, "run_gate_i", return_value=_passing("I")), \
                patch.object(vj, "_s3_client", return_value=_FakeS3()):
            assert vj.main(["co", "--fargate"] + args) == 0

    run(["--record-responses", "4"])
    summary, responses_dir = seen["a"]
    assert seen["d"] is summary and summary["limit"] == 4
    assert responses_dir.endswith(os.path.join("_probe", "co", "responses"))

    run([])
    assert seen["a"] is None and not seen["d"]


# ── OPEN-1137: --also-host names ONE extra host (the declared site's host without www., or a subdomain of it) for one run's --save-pages ──

_IL_SITE = "http://www.ilga.gov/"  # the declared site of Illinois in the openstates metadata
_IL_REPO = "https://ftp.ilga.gov/"


def test_also_host_admits_the_same_site_repository_and_the_report_says_so(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_IL_REPO], _IL_SITE, also_host="ftp.ilga.gov")
    assert src.gets == [_IL_REPO] and len(summ["saved"]) == 1
    assert summ["allowed_hosts"] == {"www.ilga.gov": "declared site", "ftp.ilga.gov": "also-host (named for this run)"}
    assert summ["also_host"] == {"host": "ftp.ilga.gov", "refused": None}
    assert "--also-host ftp.ilga.gov: accepted for this run" in "\n".join(vj.page_report_lines(summ, None))


def test_without_the_flag_the_exact_host_rule_is_unchanged(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_IL_REPO], _IL_SITE)
    assert src.gets == [] and "also_host" not in summ
    assert summ["pages"][0]["outcome"].startswith("refused before any request")
    assert list(summ["allowed_hosts"]) == ["www.ilga.gov"]


def test_the_apex_of_the_declared_site_may_be_named_too(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, ["https://ilga.gov/x"], _IL_SITE, also_host="ilga.gov")
    assert src.gets == ["https://ilga.gov/x"]


@pytest.mark.parametrize("host", [
    "notilga.gov", "ilga.gov.evil.example", "evil.example", "www.azleg.gov", "10.0.0.1", "ftp.ilga.gov:21", "https://ftp.ilga.gov",
    "ftp.ilga.gov/x", "user@ftp.ilga.gov", "", "ftp.ilga.gov.", "ftp ilga.gov", "ilga", "-ftp.ilga.gov", "FTP.EVIL.EXAMPLE",
])
def test_a_host_that_is_not_the_declared_sites_is_refused_before_any_request(tmp_path, monkeypatch, host):
    urls = [_IL_REPO, f"https://{host}/x"]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, _IL_SITE, also_host=host or None) if host else _gate_d_pages(tmp_path, monkeypatch, urls, _IL_SITE)
    assert src.gets == [] and all(e["outcome"].startswith("refused before any request") for e in summ["pages"])
    if host:
        assert summ["also_host"]["refused"] and "ftp.ilga.gov" not in summ["allowed_hosts"]
        assert "refused (" in "\n".join(vj.page_report_lines(summ, None))


def test_the_named_host_is_exact_not_a_suffix_and_the_look_alikes_stay_refused(tmp_path, monkeypatch):
    urls = ["https://x.ftp.ilga.gov/x", "https://ftp.ilga.gov.evil.example/x", "https://evilftp.ilga.gov/x", "ftp://ftp.ilga.gov/x"]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, _IL_SITE, also_host="ftp.ilga.gov")
    assert src.gets == []


def test_also_host_is_not_added_for_a_state_with_no_declared_site(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_IL_REPO], None, also_host="ftp.ilga.gov")
    assert src.gets == [] and summ["allowed_hosts"] == {} and summ["also_host"]["refused"]


# ── OPEN-1202: a host the MANIFEST lists for the state (scrape.probe_extra_hosts) may be named with --also-host although it is not the state's own site ──

_MT_SITE = "http://leg.mt.gov/"  # Montana's declared site in the openstates metadata
_MT_SHEET = "https://sosmt.gov/elections/veto-polling-results/"


def test_an_approved_extra_host_is_admitted_when_named_and_the_report_says_so(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_MT_SHEET], _MT_SITE, also_host="sosmt.gov", approved_hosts={"sosmt.gov"})
    assert src.gets == [_MT_SHEET] and len(summ["saved"]) == 1
    assert summ["allowed_hosts"] == {"leg.mt.gov": "declared site", "sosmt.gov": "also-host (approved extra source in the manifest)"}
    assert summ["also_host"] == {"host": "sosmt.gov", "refused": None}


def test_an_approved_host_is_not_asked_unless_it_is_named_with_also_host(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_MT_SHEET], _MT_SITE, approved_hosts={"sosmt.gov"})
    assert src.gets == [] and list(summ["allowed_hosts"]) == ["leg.mt.gov"]
    assert summ["pages"][0]["outcome"].startswith("refused before any request")


def test_a_host_the_manifest_does_not_list_is_refused_and_the_reason_says_so(tmp_path, monkeypatch):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_MT_SHEET], _MT_SITE, also_host="sosmt.gov")  # no approved list for the state
    assert src.gets == [] and "sosmt.gov" not in summ["allowed_hosts"]
    assert "not an approved extra source in the manifest (none listed)" in summ["also_host"]["refused"]


@pytest.mark.parametrize("host", ["sub.sosmt.gov", "sosmt.gov.evil.example", "notsosmt.gov", "evil.example", "10.0.0.1", "sosmt.gov:443", "https://sosmt.gov"])
def test_the_approval_is_the_exact_host_only_no_subdomain_suffix_or_other_host(tmp_path, monkeypatch, host):
    summ, src = _gate_d_pages(tmp_path, monkeypatch, [_MT_SHEET, f"https://{host}/x"], _MT_SITE, also_host=host, approved_hosts={"sosmt.gov"})
    assert src.gets == [] and summ["also_host"]["refused"] and host not in summ["allowed_hosts"]


def test_the_urls_of_an_approved_host_still_need_https_and_the_exact_host(tmp_path, monkeypatch):
    urls = ["http://x.sosmt.gov/x", "https://sosmt.gov.evil.example/x", "ftp://sosmt.gov/x", "https://evilsosmt.gov/x"]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, _MT_SITE, also_host="sosmt.gov", approved_hosts={"sosmt.gov"})
    assert src.gets == []


def test_an_approved_host_does_not_loosen_the_stop_or_the_cap(tmp_path, monkeypatch):
    urls = [f"https://sosmt.gov/p{i}" for i in range(10)]
    summ, src = _gate_d_pages(tmp_path, monkeypatch, urls, _MT_SITE, also_host="sosmt.gov", approved_hosts={"sosmt.gov"})
    assert len(src.gets) <= vj.MAX_SAVE_PAGES


def test_approved_extra_hosts_reads_the_states_manifest_list_and_nothing_else():
    manifest = {"mt": {"scrape": {"probe_extra_hosts": ["SosMT.gov"]}}, "co": {"scrape": {}}, "ak": {}}
    assert vj.approved_extra_hosts(manifest, "mt") == {"sosmt.gov"}
    assert vj.approved_extra_hosts(manifest, "co") == set() and vj.approved_extra_hosts(manifest, "ak") == set()
    assert vj.approved_extra_hosts(manifest, "tx") == set() and vj.approved_extra_hosts(None, "mt") == set()


def test_main_hands_gate_d_the_real_manifests_approved_hosts_for_that_state_only(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    seen = {}

    def fake_d(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None, **kw):
        seen.update(kw)
        return _passing("D"), [], None

    def run(st, host):
        seen.clear()
        with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
                patch.object(vj, "run_gate_a", return_value=vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])), \
                patch.object(vj, "run_gate_b", return_value=_passing("B")), patch.object(vj, "run_gate_d", side_effect=fake_d), \
                patch.object(vj, "run_gate_i", return_value=_passing("I")), patch.object(vj, "_s3_client", return_value=_FakeS3()):
            assert vj.main([st, "--fargate", "--save-pages", _MT_SHEET, "--also-host", host]) == 0

    run("mt", "sosmt.gov")  # jurisdictions.yaml in this checkout lists sosmt.gov for Montana (OPEN-1202)
    assert seen["approved_hosts"] == {"sosmt.gov"} and seen["also_host"] == "sosmt.gov"
    run("co", "sosmt.gov")
    assert seen["approved_hosts"] == set()


def test_also_host_does_not_loosen_the_stop_or_the_cap(tmp_path, monkeypatch):
    src = _PageSource(answers={_IL_REPO: (b"", 503)}, need=None)
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    monkeypatch.setattr(vj, "save_pages", (lambda real: lambda *a, **k: real(*a, **{**k, "sleep": lambda s: None}))(vj.save_pages))
    summ = {}
    vj.run_gate_d(_DeclaredSiteJuris(_no_bill_scraper(src, tmp_path), _IL_SITE), "st", None, 5, str(tmp_path / "data"),
                  save_pages_urls=[_IL_REPO, "https://ftp.ilga.gov/Legislation/"], page_summary=summ, also_host="ftp.ilga.gov")
    assert src.gets == [_IL_REPO] and summ["stopped"]  # the first refusal ends the run: the second page is never asked for


def test_also_host_needs_save_pages_and_a_plain_host_name_and_asks_for_nothing_otherwise(capsys):
    for argv in (["il", "--fargate", "--also-host", "ftp.ilga.gov"],
                 ["il", "--fargate", "--save-pages", _IL_REPO, "--also-host", "https://ftp.ilga.gov"],
                 ["il", "--fargate", "--save-pages", _IL_REPO, "--also-host", "10.1.2.3"],
                 ["il", "--fargate", "--save-pages", _IL_REPO, "--also-host", "ftp.ilga.gov:21"]):
        with pytest.raises(SystemExit):
            vj.main(argv)
    assert "also-host" in capsys.readouterr().err


# ── OPEN-1134: the FTP data ports a server names (passive replies), numbers only ──────────────────────────────────────

import json  # noqa: E402
import pytest  # noqa: E402

SECRET_ADDR = "203.0.113.77"
R227 = "227 Entering Passive Mode (203,0,113,77,200,15)"          # port 200*256+15 = 51215
R229 = "229 Entering Extended Passive Mode (|||49200|)"


def _ports(summary):
    return summary["ports"]


def test_a_227_reply_is_recorded_as_a_port_and_ftplibs_answer_is_unchanged():
    import ftplib

    summary = vj.new_ftp_port_summary()
    expected = ftplib.parse227(R227)
    with vj.record_ftp_data_ports(summary):
        got = ftplib.parse227(R227)
    assert got == expected == (SECRET_ADDR, 51215)         # the very value ftplib's own function returns, host included
    assert _ports(summary) == {51215: 1}


def test_a_229_reply_is_recorded_too_and_returns_what_ftplib_returns():
    import ftplib

    summary = vj.new_ftp_port_summary()
    peer = ("2001:db8::1", 21)
    expected = ftplib.parse229(R229, peer)
    with vj.record_ftp_data_ports(summary):
        got = ftplib.parse229(R229, peer)
    assert got == expected == ("2001:db8::1", 49200)
    assert _ports(summary) == {49200: 1}


def test_the_wrapper_sits_on_ftplibs_own_passive_path_for_both_address_families():
    import ftplib
    import socket

    class Sock:
        def getpeername(self):
            return ("198.51.100.9", 21)

    summary = vj.new_ftp_port_summary()
    with vj.record_ftp_data_ports(summary):
        for af, reply in ((socket.AF_INET, R227), (socket.AF_INET6, R229)):
            ftp = ftplib.FTP()
            ftp.af, ftp.sock = af, Sock()
            ftp.sendcmd = lambda cmd, reply=reply: reply
            host, port = ftp.makepasv()
            assert host == "198.51.100.9" and port in (51215, 49200)      # makepasv's own result, untouched
    assert _ports(summary) == {51215: 1, 49200: 1}


def test_an_error_reply_raises_the_same_error_and_records_nothing():
    import ftplib

    summary = vj.new_ftp_port_summary()
    with vj.record_ftp_data_ports(summary):
        with pytest.raises(ftplib.error_reply):
            ftplib.parse227("500 no passive mode")
        with pytest.raises(ftplib.error_proto):
            ftplib.parse227("227 no numbers here")
        with pytest.raises(ftplib.error_reply):
            ftplib.parse229("500 nope", ("x", 21))
    assert _ports(summary) == {}


def test_ftplib_is_restored_afterwards_even_when_the_scrape_raises():
    import ftplib

    real227, real229 = ftplib.parse227, ftplib.parse229
    with pytest.raises(RuntimeError):
        with vj.record_ftp_data_ports(vj.new_ftp_port_summary()):
            assert ftplib.parse227 is not real227
            raise RuntimeError("scrape failed")
    assert ftplib.parse227 is real227 and ftplib.parse229 is real229


def test_the_address_in_a_reply_never_reaches_the_summary_the_report_or_the_json():
    import ftplib

    summary = vj.new_ftp_port_summary()
    with vj.record_ftp_data_ports(summary):
        ftplib.parse227(R227)
        ftplib.parse229(R229, (SECRET_ADDR, 21))
    everything = json.dumps(summary) + json.dumps(vj.ftp_port_stats(summary)) + "\n".join(vj.ftp_port_report_lines(summary))
    for leak in (SECRET_ADDR, "203,0,113,77", "203.0.113", "113.77"):
        assert leak not in everything, leak


def test_the_numbers_are_connections_distinct_ports_min_max_and_the_sorted_list_up_to_50():
    summary = {"ports": {50010: 3, 49152: 1, 60000: 2}}
    stats = vj.ftp_port_stats(summary)
    assert stats == {"connections": 6, "distinct": 3, "min": 49152, "max": 60000, "ports": [49152, 50010, 60000]}
    (line,) = vj.ftp_port_report_lines(summary)
    assert "6 data connection(s), 3 distinct port(s), min 49152, max 60000, ports [49152, 50010, 60000]" in line


def test_more_than_50_distinct_ports_give_the_counts_but_no_list():
    fifty = {p: 1 for p in range(40000, 40050)}
    assert vj.ftp_port_stats({"ports": fifty})["ports"] == list(range(40000, 40050))     # 50 is listed
    over = {p: 1 for p in range(40000, 40051)}
    stats = vj.ftp_port_stats({"ports": over})
    assert stats["ports"] is None and stats["distinct"] == 51 and (stats["min"], stats["max"]) == (40000, 40050)
    assert "list not shown" in vj.ftp_port_report_lines({"ports": over})[0]


def test_a_state_without_an_ftp_data_connection_gets_no_line_and_no_key(tmp_path, monkeypatch):
    empty = vj.new_ftp_port_summary()
    assert vj.ftp_port_stats(empty) is None and vj.ftp_port_report_lines(empty) == []
    ctx_plain = _emit(tmp_path / "a", monkeypatch)                     # an ordinary run (no ftp_ports in ctx at all)
    assert "ftp_data_ports" not in ctx_plain


def _run_main_with_gate_d(tmp_path, monkeypatch, args, gate_d_body):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    s3 = _FakeS3()
    seen = {}

    def fake_d(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None, **kw):
        import ftplib

        seen["wrapped"] = ftplib.parse227 is not _ORIGINAL_PARSE227
        gate_d_body(ftplib)
        return vj.GateResult("D", True, "pass", "ok", details=["objects written: 1"]), [], None

    gate_a = vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])
    with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
            patch.object(vj, "run_gate_a", return_value=gate_a), patch.object(vj, "run_gate_b", return_value=_passing("B")), \
            patch.object(vj, "run_gate_d", side_effect=fake_d), patch.object(vj, "run_gate_i", return_value=_passing("I")), \
            patch.object(vj, "_s3_client", return_value=s3):
        assert vj.main(["tx"] + args) == 0
    result = json.loads(s3.objects[("bucket", "dev-probe-x/probe/tx/run1/result.json")]) if s3.objects else None
    report = next((v for k, v in s3.objects.items() if k[1].endswith("report.md")), b"")
    return seen, result, (report.decode() if isinstance(report, bytes) else report)


import ftplib as _ftplib_for_tests  # noqa: E402

_ORIGINAL_PARSE227 = _ftplib_for_tests.parse227


def test_a_fargate_probe_records_the_ports_in_the_report_and_result_json_only_when_a_data_connection_was_made(tmp_path, monkeypatch):
    seen, result, report = _run_main_with_gate_d(tmp_path / "a", monkeypatch, ["--fargate"], lambda f: (f.parse227(R227), f.parse227(R227)))

    assert seen["wrapped"] is True
    assert result["ftp_data_ports"] == {"connections": 2, "distinct": 1, "min": 51215, "max": 51215, "ports": [51215]}
    assert "ftp data ports (OPEN-1134): 2 data connection(s), 1 distinct port(s), min 51215, max 51215, ports [51215]" in report
    assert SECRET_ADDR not in report and SECRET_ADDR not in json.dumps(result) and _ftplib_for_tests.parse227 is _ORIGINAL_PARSE227

    seen, result, report = _run_main_with_gate_d(tmp_path / "b", monkeypatch, ["--fargate"], lambda f: None)   # no FTP in this state
    assert seen["wrapped"] is True and "ftp_data_ports" not in result and "ftp data ports" not in report


def test_the_wrapper_is_installed_only_under_fargate_in_the_source():
    code = "\n".join(l for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "verify-jurisdiction")).read().splitlines() if not l.lstrip().startswith("#"))
    assert "record_ftp_data_ports(ctx[\"ftp_ports\"]) if args.fargate else contextlib.nullcontext()" in code


# ── OPEN-1190: gate D builds the scraper under the state package's own settings, as os-update does ───────────────────────────────

class _PacedFakeScraper(_FakeBillScraper):
    def __init__(self, juris, datadir, strict_validation=False):
        from openstates import settings as core_settings

        super().__init__(juris, datadir, strict_validation)
        self.requests_per_minute = core_settings.SCRAPELIB_RPM  # what scrapelib's Scraper reads at construction


def _gate_d_paced(tmp_path, juris):
    _FakeBillScraper.output = []
    return vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path), max_objects=10)


def _paced_juris(module_name, settings_dict):
    import sys
    import types

    mod = types.ModuleType(module_name)
    if settings_dict is not None:
        mod.settings = settings_dict
    sys.modules[module_name] = mod
    return type("J", (), {"scrapers": {"bills": _PacedFakeScraper}, "__module__": module_name})()


def test_gate_d_builds_the_scraper_at_the_states_own_pace_and_says_so(tmp_path):
    from openstates import settings as core_settings

    juris = _paced_juris("zz_paced_state", {"SCRAPELIB_RPM": 30})
    before = core_settings.SCRAPELIB_RPM
    result, _files, _report = _gate_d_paced(tmp_path, juris)
    assert any("paced at 30 requests a minute" in d for d in result.details)
    assert core_settings.SCRAPELIB_RPM == before  # undone after the scraper is built


def test_gate_d_keeps_the_platform_pace_for_a_state_without_settings(tmp_path):
    from openstates import settings as core_settings

    juris = _paced_juris("zz_unpaced_state", None)
    result, _files, _report = _gate_d_paced(tmp_path, juris)
    assert any(f"paced at {core_settings.SCRAPELIB_RPM} requests a minute" in d for d in result.details)


# ── OPEN-1152: a separate "votes" scraper is probed under its own cap when the bills sample has no votes ──


def _vote_obj(i, yes=3, no=1, named=None):
    """A vote event the way a scraper yields one: the stated counts and the named voters."""
    voters = [("yes", f"Y{i}-{n}") for n in range(yes)] + [("no", f"N{i}-{n}") for n in range(no)] if named is None else named
    return type("V", (), {"_type": "vote_event", "bill": f"HB {i}", "motion": f"Passed {i}", "counts": [("yes", yes), ("no", no)], "voters": voters})()


class _FakeVotesScraper:
    """Stands in for a separate votes scraper: a long listing, one request noted per vote event pulled from it."""

    pulled = 0
    listing = 100
    voters = None  # override the named voters (to make a count differ)
    raises = None

    def __init__(self, juris, datadir, strict_validation=False):
        self.datadir = datadir

    def scrape(self, session=None):
        if _FakeVotesScraper.raises:
            raise _FakeVotesScraper.raises
        for i in range(_FakeVotesScraper.listing):
            _FakeVotesScraper.pulled += 1
            yield _vote_obj(i, named=_FakeVotesScraper.voters)

    def do_scrape(self, **kwargs):
        import json

        count = 0
        for i, obj in enumerate(self.scrape(**kwargs)):
            count += 1
            with open(os.path.join(self.datadir, f"vote_event_{i:03d}.json"), "w") as f:
                json.dump({"bill_identifier": obj.bill, "motion_text": obj.motion,
                           "counts": [{"option": o, "value": v} for o, v in obj.counts],
                           "votes": [{"option": o, "voter_name": n} for o, n in obj.voters]}, f)
        if not count:
            raise RuntimeError("no objects returned")
        return {}


def _gate_d_with_votes(tmp_path, bills_output, **votes):
    _FakeBillScraper.output = bills_output
    _FakeVotesScraper.pulled, _FakeVotesScraper.listing = 0, 100
    _FakeVotesScraper.voters, _FakeVotesScraper.raises = None, None
    for k, v in votes.items():
        setattr(_FakeVotesScraper, k, v)
    juris = type("J", (), {"scrapers": {"bills": _FakeBillScraper, "votes": _FakeVotesScraper}})()
    return vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path))


def test_votes_scraper_runs_when_the_bills_sample_has_no_votes_and_stops_at_its_cap(tmp_path):
    result, _files, _ = _gate_d_with_votes(tmp_path, list(_scrape_of((0, "HB1"), (0, "HB2"))))
    files = sorted(os.listdir(tmp_path / "_probe" / "zz"))
    assert len([f for f in files if f.startswith("vote_event_")]) == vj.VOTES_SCRAPER_MAX_EVENTS == 20
    assert _FakeVotesScraper.pulled == 20  # a listing of 100 rows: never asked for the 21st
    text = "\n".join(result.details)
    assert "votes scraper (separate, the bills sample had none): 20 vote event(s), stopped by: vote cap (cap 20 vote events)" in text
    assert result.status == "pass"


def test_votes_scraper_reports_three_tallies_stated_against_named(tmp_path):
    result, _f, _ = _gate_d_with_votes(tmp_path, list(_scrape_of((0, "HB1"))))
    lines = [d for d in result.details if "stated" in d]
    assert len(lines) == 3 and all(d.endswith("-> match") for d in lines)
    assert "stated no 1 yes 3 / named no 1 yes 3" in lines[0]


def test_votes_scraper_flags_a_count_that_differs_from_the_named_voters(tmp_path):
    result, _f, _ = _gate_d_with_votes(tmp_path, list(_scrape_of((0, "HB1"))), voters=[("yes", "A")])
    assert any(d.endswith("-> DIFFER") for d in result.details)


def test_votes_scraper_is_not_run_when_the_bills_sample_already_has_votes(tmp_path):
    result, _f, _ = _gate_d_with_votes(tmp_path, list(_scrape_of((2, "HB1"), (1, "HB2"))))
    assert _FakeVotesScraper.pulled == 0
    assert not any("votes scraper" in d for d in result.details)


def test_votes_scraper_is_not_run_for_a_state_without_one(tmp_path):
    result, _f, _ = _gate_d(tmp_path, list(_scrape_of((0, "HB1"))), 5, 1000)
    assert not any("votes scraper" in d for d in result.details)


def test_votes_scraper_error_makes_gate_d_a_warning_not_a_pass(tmp_path):
    result, _f, _ = _gate_d_with_votes(tmp_path, list(_scrape_of((0, "HB1"))), raises=ValueError("boom"))
    assert result.status == "warn" and "votes scraper raised: ValueError: boom" in result.summary
    assert any("votes scraper raised" in d for d in result.details)


def test_the_votes_scrapers_files_land_where_gate_i_reads_them(tmp_path):
    _gate_d_with_votes(tmp_path, list(_scrape_of((0, "HB1"))), listing=4)
    assert len([f for f in os.listdir(tmp_path / "_probe" / "zz") if f.startswith("vote_event_")]) == 4


def test_the_real_kansas_votes_scraper_on_a_mocked_listing_reports_events_with_named_voters(tmp_path, monkeypatch):
    """The acceptance case: Kansas' own KSVoteScraper (needs the scrapers fork on the path; skipped without it), its listing and vote
    pages mocked in the markup it reads, 100 listing rows over 5 pages, no network."""
    ks = pytest.importorskip("scrapers.ks.votes")
    rows = "".join(f'<tr data-href="/b2025_26/votes/{n}/"><td data-label="Measure"><a>HB {2000 + n}</a></td></tr>' for n in range(20))
    vote_page = ('<span class="list-kicker">House</span><span class="vote-hero-shorttitle">Final Action on HB</span>'
                 '<span class="vote-hero-meta-item">event April 10, 2026</span>'
                 + "".join(f'<div class="vote-tally-num"><span class="vote-tally-num-label">{lab}</span><span class="vote-tally-num-value">{n}</span></div>'
                           for lab, n in (("Yea", 2), ("Nay", 1), ("Other", 0)))
                 + '<ul><li class="vote-member" data-status="yea"><span class="vote-member-name"><a>Rep. A</a></span></li>'
                   '<li class="vote-member" data-status="yea"><span class="vote-member-name"><a>Rep. B</a></span></li>'
                   '<li class="vote-member" data-status="nay"><span class="vote-member-name"><a>Rep. C</a></span></li></ul>')
    gets = []

    def fake_get(self, url, **kw):
        gets.append(url)
        return type("R", (), {"text": f"<table>{rows}</table>" if "fragment" in url else vote_page})()

    monkeypatch.setattr(ks.KSVoteScraper, "get", fake_get)
    juris = type("J", (), {"scrapers": {"bills": _FakeBillScraper, "votes": ks.KSVoteScraper},
                           "legislative_sessions": [{"identifier": "2025-2026"}]})()
    _FakeBillScraper.output = list(_scrape_of((0, "HB1")))
    result, _f, _ = vj.run_gate_d(juris, "ks", "2025-2026", 5, str(tmp_path))
    text = "\n".join(result.details)
    assert "20 vote event(s), stopped by: vote cap" in text
    assert "stated absent 0 no 1 yes 2 / named absent 0 no 1 yes 2 -> match" in text
    assert sum("fragment" in u for u in gets) == 1 and len(gets) == 21  # one listing page and the 20 vote pages, nothing more


def test_the_votes_scraper_is_also_capped_in_requests_when_its_vote_pages_are_skipped(tmp_path, monkeypatch):
    """Skipped vote pages yield no events, so the event cap alone would let a long listing be walked to its end (OPEN-1152: never more
    requests than the cap). Kansas' own scraper, every vote page "not found"; Kansas retries inside `except Exception`, so the cap must
    not be an ordinary exception. The listing links to a next page on every page (scrapers main stops without that link)."""
    ks = pytest.importorskip("scrapers.ks.votes")
    rows = "".join(f'<tr data-href="/b2025_26/votes/{n}/"><td data-label="Measure"><a>HB {n}</a></td></tr>' for n in range(20))
    gets = []

    def fake_get(self, url, **kw):
        gets.append(url)
        # the current scraper stops at a listing page with no link to the next one, so every page links on: the listing never ends
        page = int(url.split("page=")[1].split("&")[0]) if "fragment" in url else 0
        nxt = f'<a hx-get="/b2025_26/votes/fragment/?page={page + 1}&per_page=20">next</a>'
        return type("R", (), {"text": f"<table>{rows}</table>{nxt}" if "fragment" in url else "Page Not Found"})()

    monkeypatch.setattr(ks.KSVoteScraper, "get", fake_get)
    juris = type("J", (), {"scrapers": {"bills": _FakeBillScraper, "votes": ks.KSVoteScraper},
                           "legislative_sessions": [{"identifier": "2025-2026"}]})()
    _FakeBillScraper.output = list(_scrape_of((0, "HB1")))
    result, _f, _ = vj.run_gate_d(juris, "ks", "2025-2026", 5, str(tmp_path))
    assert len(gets) == vj.VOTES_SCRAPER_MAX_GETS == 30
    assert "0 vote event(s), stopped by: request cap (30 GETs)" in "\n".join(result.details)


def test_a_votes_scraper_that_cannot_even_be_built_is_a_warning_not_an_abort(tmp_path):
    class Broken:
        def __init__(self, *a, **kw):
            raise RuntimeError("no such setting")

    juris = type("J", (), {"scrapers": {"bills": _FakeBillScraper, "votes": Broken}})()
    _FakeBillScraper.output = list(_scrape_of((0, "HB1")))
    result, _f, _ = vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path))
    assert result.status == "warn" and "votes scraper raised: RuntimeError: no such setting" in result.summary


# ── OPEN-1201: --max-page-mb raises the size limit of --save-pages only (5 MB stays the default and the other options' limit) ──

_MB = 1024 * 1024


def _big_page_source(mb):
    return _PageSource({_CO_PAGES[0]: (b"x" * (mb * _MB), 200)})


def _gate_d_big_page(tmp_path, monkeypatch, mb, **kw):
    """Gate D's --save-pages path with one `mb` MB page on the sampled host; returns the page summary and the files saved."""
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    monkeypatch.setattr(vj, "save_pages", (lambda real: lambda *a, **k: real(*a, **{**k, "sleep": lambda s: None}))(vj.save_pages))
    src = _big_page_source(mb)
    src.need = None
    cls = _scraper_with_module_headers(src, tmp_path, _SCRAPER_HEADERS)
    summ = {}
    vj.run_gate_d(_DeclaredSiteJuris(cls, None), "st", None, 5, str(tmp_path / "data"), save_pages_urls=[_CO_PAGES[0]], page_summary=summ, **kw)
    return summ


def test_a_page_between_five_mb_and_max_page_mb_is_saved_with_the_option_and_skipped_without(tmp_path, monkeypatch):
    without = _gate_d_big_page(tmp_path / "a", monkeypatch, 6)
    assert without["skipped_oversize"] == 1 and without["saved"] == [] and "over 5 MB" in vj.page_report_lines(without, None)[0]
    with_opt = _gate_d_big_page(tmp_path / "b", monkeypatch, 6, max_page_mb=30)
    assert with_opt["skipped_oversize"] == 0 and len(with_opt["saved"]) == 1 and with_opt["pages"][0]["bytes"] == 6 * _MB
    assert "over 30 MB" in vj.page_report_lines(with_opt, None)[0]


def test_a_page_over_max_page_mb_is_still_skipped(tmp_path, monkeypatch):
    summ = _gate_d_big_page(tmp_path, monkeypatch, 31, max_page_mb=30)
    assert summ["skipped_oversize"] == 1 and summ["saved"] == [] and summ["pages"][0]["outcome"] == "skipped: over 30 MB"


def test_max_page_mb_does_not_raise_the_limit_of_the_bill_pages_documents_or_recorded_responses(tmp_path, monkeypatch):
    # bill pages share save_pages() but keep 5 MB
    summ = _gate_d_big_page(tmp_path / "a", monkeypatch, 6, bill_pages=True, max_page_mb=30)
    assert summ["skipped_oversize"] == 1 and summ["saved"] == [] and summ["max_mb"] == 5 and "over 5 MB" in vj.page_report_lines(summ, None, "bill-pages")[0]
    # documents and recorded responses are called without any size argument, so they keep MAX_DOCUMENT_BYTES
    calls = {}
    def spy(name, result):
        return lambda *a, **k: (calls.setdefault(name, (a, k)), result)[1]

    monkeypatch.setattr(vj, "save_bill_documents", spy("docs", {"per_kind": 1, "get_cap": 3, "gets": 0, "saved": [], "skipped_oversize": 0, "stopped": None}))
    monkeypatch.setattr(vj, "record_scraper_responses", spy("responses", vj.new_response_summary(3)))
    _gate_d_big_page(tmp_path / "b", monkeypatch, 1, max_page_mb=30, save_documents=1, doc_summary={}, record_responses=3, response_summary={})
    assert "max_bytes" not in calls["docs"][1] and len(calls["docs"][0]) == 4
    assert "max_bytes" not in calls["responses"][1] and len(calls["responses"][0]) == 3


def test_max_page_mb_is_refused_without_save_pages_and_outside_five_to_forty(capsys):
    import pytest

    with patch.object(vj, "load_and_validate", side_effect=AssertionError("must be refused before anything runs")):
        for argv in (["co", "--fargate", "--max-page-mb", "30"],
                     ["co", "--fargate", "--save-pages", _CO_PAGES[0], "--max-page-mb", "41"],
                     ["co", "--fargate", "--save-pages", _CO_PAGES[0], "--max-page-mb", "4"],
                     ["co", "--fargate", "--save-pages", _CO_PAGES[0], "--max-page-mb", "0"]):
            with pytest.raises(SystemExit):
                vj.main(argv)
    err = capsys.readouterr().err
    assert "needs --save-pages" in err and err.count("takes 5 to 40") == 3 and "nothing was requested" in err


def test_main_gives_gate_d_max_page_mb_only_for_save_pages_and_only_when_asked(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-probe-x")
    monkeypatch.setenv("RUN_ID", "run1")
    monkeypatch.setenv("PYTHONPATH", str(tmp_path))
    seen = {}

    def fake_d(juris, st, session, sample, scraped_data_dir, datadir=None, max_objects=None, **kw):
        seen.clear()
        seen.update(kw)
        return _passing("D"), [], None

    def run(args):
        with patch("openstates.cli.update.get_jurisdiction", return_value=(type("J", (), {"name": "X"})(), None)), \
                patch.object(vj, "run_gate_a", return_value=vj.GateResult("A", True, "pass", "ok", details=["active: 2026A"])), \
                patch.object(vj, "run_gate_b", return_value=_passing("B")), patch.object(vj, "run_gate_d", side_effect=fake_d), \
                patch.object(vj, "run_gate_i", return_value=_passing("I")), patch.object(vj, "_s3_client", return_value=_FakeS3()):
            assert vj.main(["co", "--fargate"] + args) == 0

    run(["--save-pages", _CO_PAGES[0], "--max-page-mb", "32"])
    assert seen["max_page_mb"] == 32
    run(["--save-pages", _CO_PAGES[0]])
    assert "max_page_mb" not in seen


# ── OPEN-1287: --record-responses also writes request-log.jsonl (every request, in order) and gate D reads it ──

_WI = "https://docs.legis.wisconsin.gov"


class _Hop:
    def __init__(self, url):
        self.url = url


class _LogResp(_Resp):
    def __init__(self, body, status=200, history=0, url=None):
        super().__init__(body, status)
        self.history, self.url = [_Hop("x")] * history, url


class _LogHTTPError(Exception):
    def __init__(self, response):
        super().__init__("refused")
        self.response = response


class _LogClock:
    def __init__(self):
        self.now = 100.0

    def __call__(self):
        return self.now


class _LogScraper(_RecScraper):
    """A scraper whose answers are a script: url -> (status, hops, final url, raises). `clock` moves by `step` before each request."""

    def __init__(self, script, clock, step=10):
        super().__init__()
        self.script, self.clock, self.step = script, clock, step

    def request(self, method, url, **kw):
        self.clock.now += self.step
        status, hops, final, raises = self.script.get(url, (200, 0, None, False))
        resp = _LogResp(b"<html>x</html>", status, hops, final or url)
        if raises:
            raise _LogHTTPError(resp)
        return resp


def _logged(tmp_path, script, urls, step=10, **kw):
    clock = _LogClock()
    log = vj.RequestLog(clock=clock, **kw)
    sc = _LogScraper(script, clock, step)
    summary = vj.record_scraper_responses(sc, 5, str(tmp_path / "responses"), request_log=log)
    for u in urls:
        try:
            sc.get(u)
        except _LogHTTPError:
            pass
    stats = log.write(str(tmp_path / "responses"))
    lines = [json.loads(x) for x in (tmp_path / "responses" / "request-log.jsonl").read_text().splitlines()]
    return summary, stats, lines


def test_request_log_has_a_line_per_request_in_order_for_200_302_then_200_and_429(tmp_path):
    bill = f"{_WI}/2025/related/bills/assembly/ab1?key=SECRET&q=1"
    vote1, vote2 = f"{_WI}/document/votes/2025/av0300", f"{_WI}/document/votes/2025/av0301"
    script = {
        bill: (200, 0, None, False),
        vote1: (200, 1, f"{_WI}/2025/related/votes/assembly/av0300", False),   # 302 then 200
        vote2: (429, 1, f"{_WI}/2025/related/votes/assembly/av0301?token=SECRET2", True),    # refused on the redirect target
    }
    _, stats, lines = _logged(tmp_path, script, [bill, vote1, vote2])
    body, end = lines[:-1], lines[-1]
    assert [(e["n"], e["t"], e["method"], e["status"], e["hops"], e["saved"]) for e in body] == [
        (1, 0.0, "GET", 200, 0, True), (2, 10.0, "GET", 200, 1, True), (3, 20.0, "GET", 429, 1, True)]
    assert body[0]["url"] == f"{_WI}/2025/related/bills/assembly/ab1" and "SECRET" not in json.dumps(lines)  # the query is dropped, also from the redirect target
    assert body[1]["kind"] == body[2]["kind"] == "docs.legis.wisconsin.gov/document/votes/N/avN"
    assert body[1]["since_same_kind"] is None and body[2]["since_same_kind"] == 10.0  # the first of its kind says so
    assert body[2]["final_url"] == f"{_WI}/2025/related/votes/assembly/av0301" and "final_url" not in body[0]
    assert end["end"] and end["requests"] == 3 and end["lines_written"] == 3 and end["cut"] is False
    assert stats["refusals"] == [{"n": 3, "t": 20.0, "status": 429, "kind": body[2]["kind"], "hops": 1, "since_same_kind": 10.0,
                                  "final_url": body[2]["final_url"]}]


def test_request_log_notes_a_request_that_failed_without_an_answer(tmp_path):
    class Boom(_RecScraper):
        def request(self, *a, **kw):
            raise TimeoutError("read timed out")

    log = vj.RequestLog(clock=_LogClock())
    sc = Boom()
    vj.record_scraper_responses(sc, 5, str(tmp_path / "r"), request_log=log)
    with pytest.raises(TimeoutError):
        sc.get(f"{_WI}/x")
    assert [(e["status"], e["hops"], e["error"]) for e in log.lines] == [(None, 0, "TimeoutError")]


def test_request_log_is_cut_at_the_cap_says_so_and_still_counts_refusals(tmp_path):
    urls = [f"{_WI}/p/{i}" for i in range(6)]
    script = {urls[5]: (429, 0, None, True)}
    _, stats, lines = _logged(tmp_path, script, urls, max_lines=3)
    assert len(lines) == 4 and lines[-1] == {**lines[-1], "end": True, "requests": 6, "lines_written": 3, "cut": True, "line_cap": 3}
    assert stats["cut"] and stats["requests"] == 6 and [r["n"] for r in stats["refusals"]] == [6]  # the refusal is past the cap, still listed
    assert vj.MAX_REQUEST_LOG_LINES == 2000


def test_gate_d_prints_the_request_count_refusals_and_gap_and_keeps_the_log_in_the_manifest(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    cls = _recording_scraper_class([("GET", "/"), ("GET", "/votes/1"), ("GET", "/votes/2")])
    real = cls.request

    def request(self, method, url, **kw):
        if url.endswith("/votes/2"):
            raise _LogHTTPError(_LogResp(b"slow down", 429, 1, url + "/final"))
        return real(self, method, url, **kw)

    cls.request = request
    summ = {}
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "data"), record_responses=3, response_summary=summ)
    d = result.details
    assert any(x.startswith("request log: 3 request(s) made by the scraper, 3 line(s) in request-log.jsonl (not cut)") for x in d)
    assert any(x.startswith("request log: 1 refusal(s) (403/429) at request number(s) 3") for x in d)
    assert any("request 3: status 429" in x and "1 redirect hop(s)" in x and "s after the previous request of its kind" in x
               and "/votes/N" in x for x in d)
    assert summ["request_log"]["refusals"][0]["n"] == 3
    folder = tmp_path / "data" / "_probe" / "ri" / "responses"
    assert (folder / "request-log.jsonl").exists()
    assert os.path.join("_probe", "ri", "responses", "request-log.jsonl") in vj.sample_manifest(str(tmp_path / "data"))


def test_a_probe_without_record_responses_writes_no_request_log(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    cls = _recording_scraper_class([("GET", "/")])
    result, _, _ = vj.run_gate_d(_FakeJurisWithBills(cls), "ri", None, 5, str(tmp_path / "data"))
    assert not (tmp_path / "data" / "_probe" / "ri" / "responses").exists()
    assert not any(x.startswith("request log:") for x in result.details)


# ── OPEN-1415: --only-bills samples a given list instead of the first N ──────


class _IdObj(_Obj):
    def __init__(self, kind, name):
        super().__init__(kind, name)
        self.identifier = name.split("-")[0]


def _id_scrape(*groups):
    for votes, bill in groups:
        for i in range(votes):
            yield _IdObj("vote_event", f"{bill}-v{i}")
        yield _IdObj("bill", bill)


def test_only_bills_keeps_just_the_listed_groups_and_counts_nothing_else():
    tally = {}
    groups = [(0, "A1"), (2, "A2"), (1, "S3"), (3, "A4"), (0, "S5")]
    kept = list(vj.cap_scrape_output(_id_scrape(*groups), 10, 6, tally, only_bills=["S3", "A4"]))
    assert [o.name for o in kept] == ["S3-v0", "S3", "A4-v0", "A4-v1", "A4-v2", "A4"]
    assert tally["bills"] == 2 and tally["votes"] == 4 and tally["objects"] == 6  # the skipped A2's votes did not use the cap of 6
    assert tally["stopped_by"] == "bill list done" and tally["missing"] == []


def test_only_bills_reports_ids_never_seen_and_ignores_votes_without_their_bill():
    tally = {}
    source = list(_id_scrape((1, "A1"), (1, "A2"))) + [_IdObj("vote_event", "A9-v0")]
    kept = list(vj.cap_scrape_output(iter(source), 10, 100, tally, only_bills=["A2", "S77"]))
    assert [o.name for o in kept] == ["A2-v0", "A2"]
    assert tally["stopped_by"] == "scraper finished" and tally["missing"] == ["S77"]


def test_only_bills_default_is_the_old_behaviour():
    tally_a, tally_b = {}, {}
    a = list(vj.cap_scrape_output(_id_scrape((1, "A1"), (1, "A2")), 1, 100, tally_a))
    b = list(vj.cap_scrape_output(_id_scrape((1, "A1"), (1, "A2")), 1, 100, tally_b, only_bills=None))
    assert [o.name for o in a] == [o.name for o in b] == ["A1-v0", "A1"] and tally_a == tally_b


def test_only_bills_object_cap_still_applies_to_the_wanted_ones():
    tally = {}
    kept = list(vj.cap_scrape_output(_id_scrape((5, "A1"), (0, "A2")), 10, 3, tally, only_bills=["A1", "A2"]))
    assert kept == [] and tally["stopped_by"] == "object cap"


def test_only_bills_flag_is_fargate_only_and_needs_room_in_sample_bills():
    import pytest
    for argv in (["nj", "--only-bills", "A1,S2"], ["nj", "--fargate", "--sample-bills", "1", "--only-bills", "A1,S2"],
                 ["nj", "--fargate", "--only-bills", "A1;rm"], ["nj", "--fargate", "--only-bills", "A1,A1"]):
        with pytest.raises(SystemExit):
            vj.main(argv)


# ── OPEN-1417: --save-pages also saves PDFs and text types (raw bytes, size cap, type + size + sha256 recorded) ──

_PDF = b"%PDF-1.4\n1 0 obj << /Type /Catalog >> endobj\n%%EOF\n" + bytes(range(256)) * 4  # binary, not valid UTF-8
_CSV = b"session,start,end\n2025B,2025-08-21,2025-08-26\n"
_JSON = b'{"sessions": ["2025B"]}'
_XML = b"<?xml version='1.0'?><sessions><s>2025B</s></sessions>"
_PUB = [f"{_CO_HOST}/publication/{n}" for n in ("journal.pdf", "dates.csv", "data.json", "feed.xml", "notes.txt")]


def _typed(body, ctype):
    return (body, 200, {"Content-Type": ctype})


def test_save_pages_saves_a_pdf_and_a_csv_as_raw_bytes_with_type_size_and_sha256(tmp_path):
    import hashlib

    src = _PageSource({_PUB[0]: _typed(_PDF, "application/pdf"), _PUB[1]: _typed(_CSV, "text/csv; charset=utf-8")})
    summary, src, _, out = _pages(tmp_path, _PUB[:2], src, typed=True)
    assert sorted(os.listdir(out)) == ["page_publication-dates-csv.csv", "page_publication-journal-pdf.pdf"]
    assert (out / "page_publication-journal-pdf.pdf").read_bytes() == _PDF  # byte for byte, no decoding
    assert (out / "page_publication-dates-csv.csv").read_bytes() == _CSV
    pdf, csv_ = summary["saved"]
    assert (pdf["content_type"], pdf["bytes"], pdf["sha256"]) == ("application/pdf", len(_PDF), hashlib.sha256(_PDF).hexdigest())
    assert (csv_["content_type"], csv_["bytes"], csv_["sha256"]) == ("text/csv", len(_CSV), hashlib.sha256(_CSV).hexdigest())  # parameters dropped
    lines = vj.page_report_lines(summary, _SCRAPER_HEADERS)
    assert "type application/pdf" in lines[1] and f"sha256 {pdf['sha256']}" in lines[1] and f"{len(_PDF)} bytes" in lines[1]
    assert src.gets == _PUB[:2] and summary["gets"] == 2  # one GET per address


def test_save_pages_saves_json_xml_and_plain_text_with_their_own_extensions(tmp_path):
    src = _PageSource({_PUB[2]: _typed(_JSON, "application/json"), _PUB[3]: _typed(_XML, "text/xml"), _PUB[4]: _typed(b"hello", "text/plain"),
                       _PUB[0]: _typed(_XML, "application/xml")})
    summary, _, _, out = _pages(tmp_path, [_PUB[2], _PUB[3], _PUB[4], _PUB[0]], src, typed=True)
    assert [e["content_type"] for e in summary["saved"]] == ["application/json", "text/xml", "text/plain", "application/xml"]
    assert sorted(os.listdir(out)) == ["page_publication-data-json.json", "page_publication-feed-xml.xml",
                                       "page_publication-journal-pdf.xml", "page_publication-notes-txt.txt"]


def test_save_pages_over_the_cap_is_skipped_with_its_size_and_nothing_is_written(tmp_path):
    big = b"%PDF-1.4\n" + b"x" * 2000
    src = _PageSource({_PUB[0]: _typed(big, "application/pdf"), _PUB[1]: _typed(_CSV, "text/csv")})
    summary, _, _, out = _pages(tmp_path, _PUB[:2], src, typed=True, max_bytes=1000)
    assert summary["skipped_oversize"] == 1 and [e["file"] for e in summary["saved"]] == ["page_publication-dates-csv.csv"]
    entry = summary["pages"][0]
    assert entry["bytes"] == len(big) and entry["content_type"] == "application/pdf" and "sha256" not in entry and entry["outcome"].startswith("skipped: over")
    assert os.listdir(out) == ["page_publication-dates-csv.csv"]  # the over-cap file is not on disk, not even a truncated copy
    assert f"{len(big)} bytes" in vj.page_report_lines(summary, None)[1]


def test_save_pages_stops_at_a_refusal_for_a_pdf_run_too(tmp_path):
    src = _PageSource({_PUB[1]: (b"", 406)})
    summary, src, _, out = _pages(tmp_path, _PUB[:3], src, typed=True)
    assert src.gets == _PUB[:2] and summary["saved"] != [] and "406" in summary["stopped"]
    assert summary["pages"][2]["outcome"].startswith("not requested")


def test_save_pages_a_pdf_link_that_answers_an_error_page_ends_the_run(tmp_path):
    src = _PageSource({_PUB[0]: _typed(b"<html>Access denied</html>", "application/pdf")})
    summary, src, _, out = _pages(tmp_path, _PUB[:2], src, typed=True)
    assert src.gets == _PUB[:1] and summary["saved"] == [] and "not a PDF" in summary["stopped"]


def test_save_pages_a_pdf_without_a_content_type_is_recognised_by_its_first_bytes(tmp_path):
    src = _PageSource({_PUB[0]: (_PDF, 200)})
    summary, _, _, out = _pages(tmp_path, _PUB[:1], src, typed=True)
    assert os.listdir(out) == ["page_publication-journal-pdf.pdf"] and summary["saved"][0]["content_type"] == "application/pdf"


def test_save_pages_text_types_are_not_checked_for_challenge_wording(tmp_path):
    csv_with_word = b"note\ncaptcha was mentioned here\n"
    summary, _, _, out = _pages(tmp_path, _PUB[1:2], _PageSource({_PUB[1]: _typed(csv_with_word, "text/csv")}), typed=True)
    assert summary["stopped"] is None and len(summary["saved"]) == 1


def test_save_pages_html_is_unchanged_by_typed(tmp_path):
    answers = {_CO_PAGES[0]: _typed(_PAGE_HTML, "text/html; charset=utf-8"), _CO_PAGES[1]: (_PAGE_HTML, 200)}
    summary, _, _, out = _pages(tmp_path, _CO_PAGES[:2], _PageSource(answers), typed=True)
    assert sorted(os.listdir(out)) == ["page_bills-HB26-1033.html", "page_bills-SB26-080.html"]
    assert [e["content_type"] for e in summary["saved"]] == ["text/html", None]
    assert (out / "page_bills-HB26-1033.html").read_bytes() == _PAGE_HTML
    # and a challenge page is still caught as before
    src = _PageSource({_CO_PAGES[0]: _typed(b"<html>Just a moment...</html>", "text/html")})
    summary, _, _, _ = _pages(tmp_path / "c", _CO_PAGES[:2], src, typed=True)
    assert summary["saved"] == [] and "challenge" in summary["stopped"]


def test_save_pages_without_typed_keeps_every_answer_as_html_as_before(tmp_path):
    """The bill-pages and vote-pages lists do not pass typed: a PDF-looking or CSV answer is judged and named as HTML, exactly as before."""
    src = _PageSource({_PUB[1]: _typed(_CSV, "text/csv")})
    summary, _, _, out = _pages(tmp_path, _PUB[1:2], src)
    assert os.listdir(out) == ["page_publication-dates-csv.html"]
    # and the output keeps exactly its old shape: no new field in any entry, no new text in the report line
    assert set(summary["pages"][0]) == {"url", "status", "bytes", "outcome"} and set(summary["saved"][0]) == {"file", "url", "bytes"}
    assert "sha256" not in vj.page_report_lines(summary, None)[1] and "type " not in vj.page_report_lines(summary, None)[1]


def test_save_pages_report_and_result_hold_no_request_header_cookie_key_or_query_value(tmp_path):
    import json as _json

    secret_headers = {"User-Agent": "Mozilla/5.0 SECRET-UA", "Cookie": "sid=SECRET-COOKIE", "Accept": "x"}
    answers = {_PUB[0]: (_PDF, 200, {"Content-Type": "application/pdf; boundary=SECRET-PARAM", "Set-Cookie": "sid=SECRET-SET"})}
    clock, source, out = _Clock(), _PageSource(answers, need=None), tmp_path / "pages"
    summary = vj.save_pages(source.get, _PUB[:1], {"leg.colorado.gov"}, str(out), headers=secret_headers, clock=clock, sleep=clock.sleep, typed=True)
    blob = _json.dumps(summary) + "\n".join(vj.page_report_lines(summary, secret_headers))
    assert "SECRET" not in blob and "sid=" not in blob  # only header NAMES appear, never a value, and no response header at all
    assert "Cookie" in blob


def test_the_sample_tarball_keeps_a_saved_pdf_byte_for_byte(tmp_path):
    import io, tarfile

    summary, _, _, out = _pages(tmp_path / "w", _PUB[:1], _PageSource({_PUB[0]: _typed(_PDF, "application/pdf")}), typed=True)
    probe = tmp_path / "root" / "_probe" / "co" / "pages"
    os.makedirs(probe)
    (probe / "page_publication-journal-pdf.pdf").write_bytes(_PDF)
    uploaded = {}

    class _S3:
        def put_object(self, Bucket, Key, Body):
            uploaded[Key.rsplit("/", 1)[1]] = Body

    vj.upload_probe_output(_S3(), "b", "dev", "co", "r1", "report", {}, str(tmp_path / "root"))
    with tarfile.open(fileobj=io.BytesIO(uploaded["sample.tar.gz"]), mode="r:gz") as tar:
        assert tar.extractfile("_probe/co/pages/page_publication-journal-pdf.pdf").read() == _PDF


def test_gate_d_save_pages_saves_a_pdf_but_the_bill_pages_list_does_not_change(tmp_path, monkeypatch):
    monkeypatch.setattr(vj, "SCRAPE_LOCK_DIR", str(tmp_path / "no-locks"))
    real = vj.save_pages
    monkeypatch.setattr(vj, "save_pages", lambda *a, **kw: real(*a, **{**kw, "sleep": lambda s: None}))
    for label, kwargs, name in (("pages", {}, "page_publication-journal-pdf.pdf"), ("bill", {"bill_pages": True}, "page_publication-journal-pdf.html")):
        src = _PageSource({_PUB[0]: _typed(_PDF, "application/pdf")})
        cls = _scraper_with_module_headers(src, tmp_path / label, _SCRAPER_HEADERS)
        summ = {}
        vj.run_gate_d(_FakeJurisWithBills(cls), "co", None, 5, str(tmp_path / label / "data"), save_pages_urls=_PUB[:1], page_summary=summ, **kwargs)
        assert [e["file"] for e in summ["saved"]] == [name], label


# ── OPEN-1652: one listed bill goes to a scraper's own bill_no argument ──────


def _gate_d_only(tmp_path, scrape, only_bills):
    seen = {}

    class _Scraper(_FakeBillScraper):
        def __init__(self, juris, datadir, strict_validation=False):
            self.datadir = datadir
            self.scrape = scrape(seen)

    juris = type("J", (), {"scrapers": {"bills": _Scraper}})()
    result, _files, _report = vj.run_gate_d(juris, "zz", "2026", 5, str(tmp_path), only_bills=only_bills)
    return result, seen


def _scrape_with_bill_no(seen):
    def scrape(session=None, bill_no=None):
        seen.update(session=session, bill_no=bill_no)
        yield _IdObj("bill", bill_no or "A1")
    return scrape


def _scrape_without_bill_no(seen):
    def scrape(session=None):
        seen.update(session=session)
        yield _IdObj("bill", "A1")
        yield _IdObj("bill", "S2")
    return scrape


def test_one_only_bill_is_given_to_a_scraper_that_has_bill_no(tmp_path):
    result, seen = _gate_d_only(tmp_path, _scrape_with_bill_no, ["S810"])
    assert seen == {"session": "2026", "bill_no": "S810"}
    assert "passed bill_no=<id> to the scraper" in " ".join(result.details)


def test_several_only_bills_or_a_scraper_without_bill_no_stay_an_output_filter(tmp_path):
    result, seen = _gate_d_only(tmp_path, _scrape_with_bill_no, ["S810", "A810"])
    assert seen["bill_no"] is None
    assert "output filter only" in " ".join(result.details)
    result, seen = _gate_d_only(tmp_path / "b", _scrape_without_bill_no, ["S2"])
    assert "bill_no" not in seen and "output filter only" in " ".join(result.details)
