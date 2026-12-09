"""
SYNC-226: the watermark moves only after a GOOD load.

cloud_collector.py used to publish `<key>.ts` as part of a good collect, before the load ran. A load that failed after a good collect left
the watermark advanced, and the next incremental run silently skipped the bills that were collected but never loaded. Now the collector
stages the watermark with its run (`working-tier/<source>/<run>/_pending/<key>.ts`) and cloud_loader.py publishes it only after a good import,
and only if it is newer than the published one. A fake S3 client and a fake os-update: no network, no database.
"""

import json
import sys
import time
from unittest.mock import MagicMock, patch

import pytest

import cloud_collector as cc
import cloud_loader as cl
from test_cloud_collector import FakeS3Client, _fake_os_update

_REAL_TIME = time.time  # captured before any test patches it
TS_KEY = "dev-open201/ut/ut_2025S2/ut_2025S2.ts"
OLD = b"2026-08-28T00:00:00"


@pytest.fixture
def env(monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")


def _collect(tmp_path, monkeypatch, capsys, client, bill_files=2):
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=bill_files))
    assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    return json.loads(capsys.readouterr().out.strip().splitlines()[-1])["run_id"]


def _load(client, run_id, returncode):
    proc = MagicMock()
    proc.stdout = iter([])
    proc.wait.return_value = None
    proc.returncode = returncode
    with patch("cloud_loader.subprocess.Popen", return_value=proc):
        return cl.main(["ut", run_id, "session=2025S2"], s3_client=client)


def _pending_key(client):
    keys = [k for k in client.objects if "/_pending/" in k]
    assert len(keys) == 1, keys
    return keys[0]


def test_a_good_collect_stages_the_watermark_and_does_not_publish_it(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    assert client.objects[TS_KEY] == OLD and TS_KEY not in client.put_calls  # the published watermark did not move
    pending = _pending_key(client)
    assert pending == f"working-tier/ut/{run_id}/_pending/ut_2025S2.ts"
    assert client.objects[pending] > OLD  # a real timestamp, newer than the old one
    # staged BEFORE the manifest, so a run that has a manifest (a loadable run) always has its watermark
    assert client.put_calls.index(pending) < client.put_calls.index(f"working-tier/ut/{run_id}/_manifest.json")
    # and it is not one of the objects the loader imports
    manifest = json.loads(client.objects[f"working-tier/ut/{run_id}/_manifest.json"])
    assert pending not in manifest["objects"]


def test_a_failed_load_after_a_good_collect_leaves_the_published_watermark(env, tmp_path, monkeypatch, capsys):
    """The SYNC-226 failure case: collect ok, load fails -> the next run starts from the OLD watermark, so nothing is skipped."""
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    assert _load(client, run_id, returncode=1) == 1
    assert client.objects[TS_KEY] == OLD and TS_KEY not in client.put_calls
    # the next collect therefore reads the old watermark and goes incremental from it (one hour back), covering the failed run's window
    argv_file = tmp_path / "argv2.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    assert any(a.startswith("start=2026-08-20T23:00:00") for a in argv_file.read_text().splitlines())


def test_a_good_load_publishes_that_runs_watermark(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    staged = client.objects[_pending_key(client)]
    assert _load(client, run_id, returncode=0) == 0
    assert client.objects[TS_KEY] == staged and TS_KEY in client.put_calls
    assert "watermark promoted" in capsys.readouterr().err


def test_the_very_first_run_gets_its_watermark_only_from_the_load(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()  # no watermark at all: Minnesota's first 3-day load
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    assert TS_KEY not in client.objects
    assert _load(client, run_id, returncode=1) == 1
    assert TS_KEY not in client.objects  # a failed first load: the next run is a full walk again, not an incremental one over nothing
    assert _load(client, run_id, returncode=0) == 0
    assert TS_KEY in client.objects


def test_a_late_load_of_an_older_run_never_moves_the_watermark_back(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    client.objects[TS_KEY] = b"2099-01-01T00:00:00"  # a newer run was loaded meanwhile
    assert _load(client, run_id, returncode=0) == 0
    assert client.objects[TS_KEY] == b"2099-01-01T00:00:00"
    assert "watermark not_newer" in capsys.readouterr().err


def test_a_run_from_before_the_change_loads_as_before_and_touches_no_watermark(env, monkeypatch, capsys):
    """An old collector already published `.ts` itself and staged nothing: the new loader must neither fail nor rewrite it."""
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    client.objects["working-tier/ut/ut-old-run/_manifest.json"] = json.dumps({"run_id": "ut-old-run", "source": "ut", "objects": []}).encode()
    assert _load(client, "ut-old-run", returncode=0) == 0
    assert client.objects[TS_KEY] == OLD and TS_KEY not in client.put_calls
    assert "watermark none" in capsys.readouterr().err


def test_a_store_that_cannot_be_read_after_a_good_import_keeps_the_old_watermark_and_still_succeeds(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    run_id = _collect(tmp_path, monkeypatch, capsys, client)
    real = client.download_file

    def flaky(bucket, key, dest):
        if "/_pending/" in key:
            raise RuntimeError("throttled")  # not a 404: the store did not answer
        return real(bucket, key, dest)

    client.download_file = flaky
    assert _load(client, run_id, returncode=0) == 0  # the import itself succeeded
    assert client.objects[TS_KEY] == OLD  # safe: a larger window next run, never a skipped bill
    assert "watermark unknown" in capsys.readouterr().err


def test_an_empty_no_op_run_stages_its_watermark_too(env, tmp_path, monkeypatch, capsys):
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(
        tmp_path, exit_code=1, bill_files=0,
        stderr_text="openstates.exceptions.ScrapeError: no objects returned from FlBillScraper scrape"))
    assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    run_id = json.loads(capsys.readouterr().out.strip().splitlines()[-1])["run_id"]
    assert client.objects[TS_KEY] == OLD and TS_KEY not in client.put_calls
    staged = client.objects[_pending_key(client)]
    assert _load(client, run_id, returncode=0) == 0
    assert client.objects[TS_KEY] == staged


# ── SYNC-227: the watermark is the time the collect STARTED ─────────────────────────────────

def _clock(first):
    """time.time() that starts at `first` and jumps a day on every later call: a collect that 'takes days'."""
    state = {"n": -1}

    def fake():
        frame = sys._getframe(1)
        while frame.f_globals.get("__name__", "").startswith("unittest.mock"):  # the mock's own frames
            frame = frame.f_back
        if frame.f_globals.get("__name__") != "cloud_collector":  # pytest, boto, others: the real clock
            return _REAL_TIME()
        state["n"] += 1
        return first + 86400 * state["n"]
    return fake


T0 = 1_924_992_000  # 2031-01-01T00:00:00Z, far from today so a watermark taken 'now' cannot match by accident


def test_the_staged_watermark_is_the_collect_start_not_the_end(env, tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=2))
    client = FakeS3Client()
    with patch.object(cc.time, "time", side_effect=_clock(T0)):
        assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    capsys.readouterr()
    assert client.objects[_pending_key(client)] == b"2031-01-01T00:00:00"  # the first clock reading (run start), not a later day


def test_the_no_op_watermark_is_the_collect_start_too(env, tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(
        tmp_path, exit_code=1, bill_files=0,
        stderr_text="openstates.exceptions.ScrapeError: no objects returned from FlBillScraper scrape"))
    client = FakeS3Client()
    client.objects[TS_KEY] = OLD
    with patch.object(cc.time, "time", side_effect=_clock(T0)):
        assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    capsys.readouterr()
    assert client.objects[_pending_key(client)] == b"2031-01-01T00:00:00"


def test_an_early_bill_changed_later_in_the_walk_is_inside_the_next_window(env, tmp_path, monkeypatch, capsys):
    """The SYNC-227 failure: the walk starts at T0 and 'ends' two days later. After a good load the next run's start= is the START minus
    the one-hour overlap, so a change made on day 1 of the walk (after its bill was read) is not older than the cutoff."""
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    with patch.object(cc.time, "time", side_effect=_clock(T0)):
        run_id = _collect(tmp_path, monkeypatch, capsys, client)
    assert _load(client, run_id, returncode=0) == 0
    for key in [k for k in client.objects if k.endswith("_lock")]:  # locks the fake 2031 clock stamped: gone by the 'next week' run
        del client.objects[key]
    argv_file = tmp_path / "argv3.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    assert any(a.startswith("start=2030-12-24T23:00:00") for a in argv_file.read_text().splitlines())  # T0 minus 1 h minus the 7-day margin (OPEN-1467), not T0 + days
