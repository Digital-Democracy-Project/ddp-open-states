"""Tests for cloud_session_list_check.py (OPEN-1475): the read-only pre-flight of core's check_session_list().

Nothing here touches the network or a state's site: the scrapers are fakes, and the guard under test is core's REAL
`check_session_list()` (so a change in what it refuses shows up here). S3 is test_cloud_collector's in-memory client."""
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import cloud_session_list_check as cslc
from test_cloud_collector import FakeS3Client

KEY = "working-tier/session-list-check/run1/session-list-check.json"


def make_scraper(name, listed, sessions, ignored=()):
    """A State stand-in: `sessions` are (identifier, _scraped_name or None, active) rows of legislative_sessions."""
    rows = []
    for identifier, scraped, active in sessions:
        row = {"identifier": identifier, "active": active}
        if scraped:
            row["_scraped_name"] = scraped
        rows.append(row)
    cls = type(name, (), {"legislative_sessions": rows, "ignored_scraped_sessions": list(ignored),
                          "get_session_list": lambda self: listed})
    return cls()


def loader(scrapers):
    calls = []

    def load(state):
        calls.append(state)
        return scrapers[state], None

    load.calls = calls
    return load


@pytest.fixture(autouse=True)
def _env(monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bkt")
    monkeypatch.setenv("MEMORY_PREFIX", "test")


def run(scrapers, states, s3=None):
    s3 = s3 or FakeS3Client()
    load = loader(scrapers)
    code = cslc.main(["run1", states], s3_client=s3, load=load)
    document = json.loads(s3.objects[KEY]) if KEY in s3.objects else None
    return code, document, load, s3


MS = [("2026", "2026 Regular Session", True), ("20262E", "2026 2nd Extraordinary Session", False)]


def test_unlisted_session_is_a_mismatch_naming_state_and_sessions():
    ms = make_scraper("Mississippi", ["2026 Regular Session", "2026 Second Extraordinary Session"], MS)
    code, doc, _, _ = run({"ms": ms}, "ms")
    assert code == 1
    entry = doc["states"]["ms"]
    assert entry["status"] == "mismatch"
    assert "Mississippi" in entry["message"] and "2026 Second Extraordinary Session" in entry["message"]


def test_clean_state_is_ok_and_exit_0():
    ut = make_scraper("Utah", ["2026 General Session", "Old"], [("2026", "2026 General Session", True)], ignored=["Old"])
    code, doc, _, _ = run({"ut": ut}, "ut")
    assert code == 0
    assert doc["states"]["ut"] == {"status": "clean"}


def test_ignored_and_scraped_name_both_count_as_known():
    # the name the site prints is matched against _scraped_name when present, else the identifier
    nc = make_scraper("NorthCarolina", ["2025", "Named"], [("2025", None, True), ("x", "Named", False)])
    assert run({"nc": nc}, "nc")[0] == 0


def test_empty_list_and_no_active_session_are_reported():
    empty = make_scraper("Hawaii", [], [("2026", None, True)])
    inactive = make_scraper("Maine", ["2026"], [("2026", None, False)])
    code, doc, _, _ = run({"hi": empty, "me": inactive}, "hi,me")
    assert code == 1
    assert doc["states"]["hi"]["status"] == "mismatch" and "no sessions" in doc["states"]["hi"]["message"]
    assert doc["states"]["me"]["status"] == "mismatch" and "No active sessions" in doc["states"]["me"]["message"]


def test_one_state_failing_does_not_stop_the_rest_and_names_no_detail():
    class Boom:
        legislative_sessions, ignored_scraped_sessions = [], []

        def get_session_list(self):
            raise RuntimeError("secret detail https://x")

    good = make_scraper("Florida", ["2026"], [("2026", None, True)])
    code, doc, load, _ = run({"ut": Boom(), "fl": good}, "ut,fl")
    assert load.calls == ["ut", "fl"]
    assert doc["states"]["ut"] == {"status": "unreadable", "message": "RuntimeError"}
    assert doc["states"]["fl"]["status"] == "clean"
    assert code == 1


def test_get_session_list_called_once_per_state_and_only_result_written():
    calls = []
    fl = make_scraper("Florida", ["2026"], [("2026", None, True)])
    fl.get_session_list = lambda: calls.append(1) or ["2026"]
    _, _, _, s3 = run({"fl": fl}, "fl")
    assert calls == [1]
    assert list(s3.objects) == [KEY]  # nothing else is written: no lock, no memory, no data


def test_bad_arguments_and_missing_bucket_write_nothing(monkeypatch):
    s3 = FakeS3Client()
    assert cslc.main(["run1", "FL!"], s3_client=s3) == 2
    assert cslc.main(["run1"], s3_client=s3) == 2
    monkeypatch.delenv("MEMORY_BUCKET")
    assert cslc.main(["run1", "fl"], s3_client=s3) == 2
    assert s3.objects == {}


def test_slow_state_is_unreadable_after_the_timeout(monkeypatch):
    import time

    slow = make_scraper("Utah", ["2026"], [("2026", None, True)])
    slow.get_session_list = lambda: time.sleep(5)
    monkeypatch.setenv("SESSION_LIST_TIMEOUT_S", "1")
    _, doc, _, _ = run({"ut": slow}, "ut")
    assert doc["states"]["ut"]["status"] == "unreadable" and "1 s" in doc["states"]["ut"]["message"]


def test_the_runner_is_copied_into_the_image():
    """RUNNER_SCRIPT runs /app/<name>: a runner missing from the Dockerfile's COPY list is a task that fails at launch."""
    text = open(os.path.join(os.path.dirname(__file__), "Dockerfile")).read()
    assert any(line.startswith("COPY ") and "cloud_session_list_check.py" in line.split() for line in text.splitlines())
