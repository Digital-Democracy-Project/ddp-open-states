"""
Tests for check-session-dates.py (OPEN-1265): upstream openstates vs our fork on each state's current and upcoming
regular-session dates. No network: the fetcher is injected. The fixtures have the real SHAPE of scrapers/<st>/__init__.py
(a list of dicts, one module constant like Delaware's GA154_START, one computed field the parser cannot read).
"""

import datetime as dt
import importlib.util
import json
import os

import pytest
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("check_session_dates", os.path.join(HERE, "check-session-dates.py"))
csd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(csd)

TODAY = dt.date(2026, 12, 3)


def src(*sessions, header=""):
    body = ",\n".join("        " + repr(s).replace("'GA154_START'", "GA154_START") for s in sessions)
    return f"{header}\nclass X(State):\n    legislative_sessions = [\n{body}\n    ]\n"


def sess(ident, start, end, cls="primary", **extra):
    return {"identifier": ident, "classification": cls, "start_date": start, "end_date": end, **extra}


OH_FORK = src(sess("135", "2023-01-03", "2024-12-31"), sess("136", "2025-01-06", "2026-12-31"))
OH_UP = src(sess("135", "2023-01-02", "2024-12-31"), sess("136", "2025-01-06", "2026-12-31"))


# --- parsing ---------------------------------------------------------------------------------------------------------

def test_parse_reads_the_sessions_and_a_module_constant():
    text = src(sess("153", "2025-01-14", "2026-06-30"), sess("154", "GA154_START", "2028-06-30"),
               header='GA154_START = "2027-01-12"')
    out = csd.parse_sessions(text)
    assert [s["identifier"] for s in out] == ["153", "154"]
    assert out[1]["start_date"] == "2027-01-12"  # the Name resolved to its module constant


def test_a_field_that_cannot_be_read_statically_is_reported_not_guessed():
    text = "class X(State):\n    legislative_sessions = [{'identifier': '154', 'start_date': '2027-01-12', 'end_date': compute()}]\n"
    (s,) = csd.parse_sessions(text)
    assert "end_date" not in s and s["_unreadable"] == ["end_date"]


@pytest.mark.parametrize("bad", ["def (:", "x = 1\n", "class X:\n    legislative_sessions = [1]\n"])
def test_a_file_that_does_not_parse_or_has_no_list_is_a_read_error(bad):
    with pytest.raises(csd.ReadError):
        csd.parse_sessions(bad)


# --- which sessions count --------------------------------------------------------------------------------------------

@pytest.mark.parametrize("s, expected", [
    (sess("a", "2025-01-01", "2026-12-31"), True),            # current
    (sess("b", "2027-01-12", "2028-06-30"), True),            # upcoming
    (sess("c", "2025-01-01", "2026-11-20"), True),            # ended 13 days ago: still current
    (sess("d", "2023-01-01", "2024-12-31"), False),           # long over
    (sess("e", "2026-03-01", "2026-12-31", cls="special"), False),  # special sessions are out of scope
    (sess("f", "2026-01-01", None), True),                    # no end date: needs a decision
])
def test_current_or_upcoming(s, expected):
    assert csd.is_current_or_upcoming(s, TODAY) is expected


# --- comparing -------------------------------------------------------------------------------------------------------

def run_compare(fork, up, today=TODAY):
    return csd.compare(csd.parse_sessions(fork), csd.parse_sessions(up), today)


def test_the_ohio_january_3_example_is_reproduced():
    """OPEN-1247: upstream says the 135th started 2023-01-02, our fork 2023-01-03 (the holiday rule). When the 135th was
    current (2023-06-15) the check reports exactly that difference, with both values."""
    diffs, needs = run_compare(OH_FORK, OH_UP, today=dt.date(2023, 6, 15))
    assert [(d["kind"], d["session"], d["fork"], d["upstream"]) for d in diffs] == [("start_date_differs", "135", "2023-01-03", "2023-01-02")]
    assert needs == []


def test_when_both_sides_agree_there_is_nothing():
    assert run_compare(OH_FORK, OH_FORK) == ([], [])


def test_an_end_date_that_differs_is_reported_and_needs_a_real_source():
    fork = src(sess("136", "2025-01-06", "2026-12-31"))
    up = src(sess("136", "2025-01-06", "2026-12-15"))
    diffs, needs = run_compare(fork, up)
    assert diffs == [{"kind": "end_date_differs", "session": "136", "fork": "2026-12-31", "upstream": "2026-12-15"}]
    assert needs[0]["session"] == "136" and "disagree" in needs[0]["reasons"][0]


def test_a_session_upstream_has_and_the_fork_lacks_is_alertable_but_the_reverse_is_not():
    fork = src(sess("153", "2025-01-14", "2026-06-30"))
    up = src(sess("153", "2025-01-14", "2026-06-30"), sess("154", "2027-01-12", "2028-06-30"))
    (d,), _ = run_compare(fork, up)
    assert d["kind"] == "missing_in_fork" and d["kind"] in csd.ALERT_KINDS
    (d2,), _ = run_compare(up, fork)
    assert d2["kind"] == "missing_upstream" and d2["kind"] not in csd.ALERT_KINDS  # our own addition: informational


@pytest.mark.parametrize("fork_end, up_end, who", [(None, "2026-12-31", "our fork"), ("2026-12-31", None, "upstream"), ("", "2026-12-31", "our fork")])
def test_a_missing_or_empty_end_date_needs_a_candidate(fork_end, up_end, who):
    fork = src(sess("136", "2025-01-06", fork_end))
    up = src(sess("136", "2025-01-06", up_end))
    _, needs = run_compare(fork, up)
    assert any(who in r for r in needs[0]["reasons"])


def test_an_unreadable_active_flag_alone_is_not_a_reason_to_ask_for_a_source():
    text = "class X(State):\n    legislative_sessions = [{'identifier': '154', 'classification': 'primary', 'start_date': '2027-01-12', 'end_date': '2028-06-30', 'active': date.today() >= START}]\n"
    assert run_compare(text, text) == ([], [])
    other = text.replace("'end_date': '2028-06-30'", "'end_date': end()")
    _, needs = run_compare(other, other)
    assert needs and "end_date" in needs[0]["reasons"][-1]


# --- candidates ------------------------------------------------------------------------------------------------------

GOOD = {"state": "oh", "session": "136", "end_date": "2026-12-31", "source_url": "https://www.legislature.ohio.gov/calendar", "read_on": "2026-12-03"}


def test_a_good_candidate_validates():
    assert csd.validate_candidate(GOOD, TODAY) == []


@pytest.mark.parametrize("field, value, fragment", [
    ("source_url", "", "source_url is required"),
    ("source_url", "http://example.com", "https://"),
    ("read_on", "", "read_on is required"),
    ("read_on", "2026-12-04", "future"),
    ("end_date", "soon", "ISO date"),
    ("session", "", "session is required"),
])
def test_a_candidate_without_a_real_source_or_date_is_refused(field, value, fragment):
    problems = csd.validate_candidate({**GOOD, field: value}, TODAY)
    assert any(fragment in p for p in problems), problems


def test_recording_a_candidate_writes_only_the_candidates_file_and_replaces_the_same_session(tmp_path):
    path = str(tmp_path / "logs" / "c.json")
    csd.record_candidate(path, GOOD, TODAY)
    csd.record_candidate(path, {**GOOD, "end_date": "2026-12-30"}, TODAY)
    data = json.load(open(path))
    assert len(data) == 1 and data[0]["end_date"] == "2026-12-30"
    assert sorted(os.listdir(tmp_path)) == ["logs"] and os.listdir(tmp_path / "logs") == ["c.json"]
    with pytest.raises(ValueError):
        csd.record_candidate(path, {**GOOD, "source_url": ""}, TODAY)


def test_a_candidate_is_attached_and_an_old_one_is_marked_stale():
    needs = [{"session": "136", "reasons": ["x"]}]
    csd.attach_candidates("oh", needs, [{**GOOD, "read_on": "2026-08-01"}], TODAY)
    assert needs[0]["candidate"]["stale"] is True and needs[0]["candidate"]["end_date"] == "2026-12-31"
    needs = [{"session": "136", "reasons": ["x"]}]
    csd.attach_candidates("oh", needs, [GOOD], TODAY)
    assert needs[0]["candidate"]["stale"] is False
    needs = [{"session": "137", "reasons": ["x"]}]
    csd.attach_candidates("oh", needs, [GOOD], TODAY)
    assert "candidate" not in needs[0]  # a different session


# --- the run ---------------------------------------------------------------------------------------------------------

def fake_get(files, failing=()):
    calls = []

    def get(url):
        calls.append(url)
        if "api.github.com" in url:
            return json.dumps([{"sha": "a" * 40, "commit": {"committer": {"date": "2026-11-10T00:00:00Z"}, "message": "add session\n\nbody"}}])
        for key in failing:
            if key in url:
                raise csd.ReadError(f"{url}: boom")
        for (repo, module), text in files.items():
            if repo in url and f"/{module}/" in url:
                return text
        raise csd.ReadError(f"{url}: 404")

    get.calls = calls
    return get


STATES = [{"code": "oh", "module": "oh", "site": "https://www.legislature.ohio.gov"}, {"code": "tx", "module": "tx", "site": None}]


def files():
    return {(csd.FORK_REPO, "oh"): OH_FORK, (csd.UPSTREAM_REPO, "oh"): OH_FORK,
            (csd.FORK_REPO, "tx"): src(sess("90", "2027-01-12", "2027-06-02")),
            (csd.UPSTREAM_REPO, "tx"): src(sess("90", "2027-01-12", "2027-05-31"))}


def test_run_reports_a_difference_with_upstreams_last_commit_only_for_the_state_that_differs():
    get = fake_get(files())
    out = csd.run(STATES, get, TODAY, [])
    assert out["oh"]["differences"] == [] and "upstream_commit" not in out["oh"]
    (d,) = out["tx"]["differences"]
    assert d["kind"] == "end_date_differs" and d["key"] == "tx|90|end_date_differs|2027-06-02|2027-05-31"
    assert out["tx"]["upstream_commit"]["sha"] == "a" * 10
    assert sum("api.github.com" in u for u in get.calls) == 1


def test_a_read_failure_is_a_failure_for_that_state_never_no_change_and_does_not_hide_the_others():
    get = fake_get(files(), failing=(csd.UPSTREAM_REPO + "/main/scrapers/oh",))
    out = csd.run(STATES, get, TODAY, [])
    assert out["oh"]["status"] == "failed" and "differences" not in out["oh"]
    assert out["tx"]["status"] == "ok"
    assert csd.summarize(out)["states_failed"] == ["oh"]


def test_main_writes_only_its_status_file_and_exits_3_when_a_state_could_not_be_read(tmp_path):
    manifest = tmp_path / "j.yaml"
    manifest.write_text(yaml.safe_dump({"oh": {"status": "live", "scraper_module": "oh", "scrape": {"probe_urls": ["https://www.legislature.ohio.gov"]}},
                                        "tx": {"status": "scraping", "scrape": {}}, "zz": {"status": "paused"}}))
    out = tmp_path / "out" / "s.json"
    get = fake_get(files(), failing=(csd.FORK_REPO + "/main/scrapers/tx",))
    rc = csd.main(["--manifest", str(manifest), "--out", str(out), "--candidates", str(tmp_path / "none.json"),
                   "--delay", "0", "--today", "2026-12-03"], get=get)
    assert rc == 3
    rec = json.load(open(out))
    assert sorted(rec["states"]) == ["oh", "tx"]  # the paused state is not checked
    assert rec["summary"]["states_failed"] == ["tx"]
    assert sorted(os.listdir(tmp_path)) == ["j.yaml", "out"]  # nothing else written anywhere


def test_main_exits_0_when_every_state_was_read_even_with_differences(tmp_path):
    manifest = tmp_path / "j.yaml"
    manifest.write_text(yaml.safe_dump({"tx": {"status": "scraping", "scrape": {}}}))
    rc = csd.main(["--manifest", str(manifest), "--out", str(tmp_path / "s.json"), "--candidates", str(tmp_path / "c.json"), "--delay", "0",
                   "--today", "2026-12-03"], get=fake_get(files()))
    assert rc == 0
    assert json.load(open(tmp_path / "s.json"))["summary"]["alertable_differences"] == 1


def test_main_record_candidate_refuses_a_bad_record_with_exit_2(tmp_path, capsys):
    rc = csd.main(["--candidates", str(tmp_path / "c.json"), "--record-candidate", "oh", "136", "2026-12-31", "--read-on", "2026-12-03"])
    assert rc == 2 and "source_url is required" in capsys.readouterr().err and not (tmp_path / "c.json").exists()
    rc = csd.main(["--candidates", str(tmp_path / "c.json"), "--record-candidate", "oh", "136", "2026-12-31",
                   "--source", "https://x.gov/cal", "--read-on", "2026-12-03", "--today", "2026-12-03"])
    assert rc == 0 and (tmp_path / "c.json").exists()


# --- transient errors are failures, never "no change" and never a missing session -----------------------------------------

@pytest.mark.parametrize("exc", [
    __import__("urllib.error").error.HTTPError("https://x", 404, "Not Found", {}, None),
    __import__("urllib.error").error.HTTPError("https://x", 429, "Too Many", {}, None),
    __import__("urllib.error").error.HTTPError("https://x", 500, "Server Error", {}, None),
    __import__("urllib.error").error.URLError("connection refused"),
    TimeoutError("timed out"),
    ConnectionResetError("reset"),
])
def test_http_get_turns_every_transport_error_into_a_read_error(monkeypatch, exc):
    def boom(req, timeout=None):
        raise exc

    monkeypatch.setattr(csd.urllib.request, "urlopen", boom)
    with pytest.raises(csd.ReadError):
        csd.http_get("https://raw.githubusercontent.com/x/y/main/scrapers/oh/__init__.py")


def test_a_404_on_either_file_fails_the_state_and_is_not_a_missing_session():
    for missing in (csd.FORK_REPO, csd.UPSTREAM_REPO):
        get = fake_get(files(), failing=(missing + "/main/scrapers/tx",))
        out = csd.run([STATES[1]], get, TODAY, [])
        assert out["tx"]["status"] == "failed" and "differences" not in out["tx"] and "needs_candidate" not in out["tx"]


def test_a_body_that_is_not_python_is_a_read_error_for_the_state():
    get = fake_get({**files(), (csd.UPSTREAM_REPO, "tx"): "<html>rate limited</html>"})
    out = csd.run([STATES[1]], get, TODAY, [])
    assert out["tx"]["status"] == "failed"


def test_the_repos_are_parameters_so_ddp_sync_can_pass_the_ones_its_fork_check_uses():
    files = {("example/fork", "tx"): src(sess("90", "2027-01-12", "2027-06-02")), ("example/up", "tx"): src(sess("90", "2027-01-12", "2027-05-31"))}
    get = fake_get(files)
    out = csd.run([STATES[1]], get, TODAY, [], fork_repo="example/fork", upstream_repo="example/up")
    assert out["tx"]["differences"][0]["kind"] == "end_date_differs"
    assert any("example/fork" in u for u in get.calls) and any("example/up" in u for u in get.calls)
    assert any("api.github.com/repos/example/up/" in u for u in get.calls)
