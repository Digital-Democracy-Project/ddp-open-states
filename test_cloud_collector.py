"""
Tests for cloud_collector.py (OPEN-201).

Uses a small in-memory fake S3 client rather than botocore.stub.Stubber, because S3Memory
calls the high-level `download_file`/`upload_file`/`get_paginator` methods (for the same
multipart-transfer behaviour production traffic gets), and Stubber operates one level lower,
against the raw `get_object`/`put_object` operations those methods dispatch to internally --
matching it there would test botocore's plumbing, not this file's logic. A fake client keeps
these tests fast, dependency-free (no moto), and focused on the three-way-read/ordered-write
properties OPEN-201's acceptance criteria actually name.
"""

import json
import os
import re
import stat
import sys
import time

import pytest
from botocore.exceptions import ClientError

sys.path.insert(0, os.path.dirname(__file__))
import cloud_collector as cc

_REAL_PROBE = cc.log_connection_probe


@pytest.fixture(autouse=True)
def _no_real_network_probe(monkeypatch):
    """OPEN-887: every run through main() now starts with the connection probe. A test must never reach the
    network (or a state's site), so the probe is a no-op here; the tests of the probe itself call _REAL_PROBE with
    the socket and the address lookup faked."""
    monkeypatch.setattr(cc, "log_connection_probe", lambda source, manifest_path=None: None)


class FakeS3Client:
    """In-memory stand-in for boto3's S3 client. Raises the same ClientError shapes real S3
    does for a missing key, so S3Memory's three-way matching is exercised for real."""

    def __init__(self):
        self.objects = {}  # key -> bytes
        self.etags = {}  # key -> etag, for put_object/get_object's conditional-write emulation
        self.put_calls = []  # keys, in call order -- what the ordering tests assert on
        self._etag_counter = 0

    def download_file(self, bucket, key, dest):
        if key not in self.objects:
            raise ClientError({"Error": {"Code": "404", "Message": "Not Found"}}, "HeadObject")
        with open(dest, "wb") as f:
            f.write(self.objects[key])

    def upload_file(self, local_path, bucket, key):
        with open(local_path, "rb") as f:
            self.objects[key] = f.read()
        self.put_calls.append(key)

    def put_object(self, Bucket, Key, Body, IfNoneMatch=None, IfMatch=None):
        """SourceLock's conditional writes -- real S3 semantics, not a stand-in for
        upload_file: IfNoneMatch="*" rejects an existing key, IfMatch rejects a stale one."""
        if IfNoneMatch == "*" and Key in self.objects:
            raise ClientError(
                {"Error": {"Code": "PreconditionFailed", "Message": "At least one of the "
                                                                      "pre-conditions you specified did not hold"}},
                "PutObject")
        if IfMatch is not None and self.etags.get(Key) != IfMatch:
            raise ClientError(
                {"Error": {"Code": "PreconditionFailed", "Message": "At least one of the "
                                                                      "pre-conditions you specified did not hold"}},
                "PutObject")
        self._etag_counter += 1
        etag = f'"fake-etag-{self._etag_counter}"'
        self.objects[Key] = Body if isinstance(Body, bytes) else Body.encode()
        self.etags[Key] = etag
        self.put_calls.append(Key)
        return {"ETag": etag}

    def get_object(self, Bucket, Key):
        import io
        if Key not in self.objects:
            raise ClientError({"Error": {"Code": "NoSuchKey", "Message": "Not Found"}}, "GetObject")
        return {"Body": io.BytesIO(self.objects[Key]), "ETag": self.etags[Key]}

    def get_paginator(self, op_name):
        assert op_name == "list_objects_v2"
        client = self

        class _Paginator:
            def paginate(self, Bucket, Prefix):
                keys = [k for k in client.objects if k.startswith(Prefix)]
                yield {"Contents": [{"Key": k} for k in keys]}

        return _Paginator()


class FlakyS3Client(FakeS3Client):
    """Raises an error that is NOT a 404/NoSuchKey shape -- the "could not tell" case."""

    def download_file(self, bucket, key, dest):
        raise ClientError({"Error": {"Code": "500", "Message": "Internal Error"}}, "HeadObject")

    def get_paginator(self, op_name):
        raise ClientError({"Error": {"Code": "500", "Message": "Internal Error"}}, "ListObjectsV2")


# ── S3Memory: the three-way read ─────────────────────────────────────────────────────────────

def test_fetch_absent_is_not_confused_with_unknown(tmp_path):
    mem = cc.S3Memory(FakeS3Client(), "bucket", "dev-open201")
    assert mem.fetch("prefix/nope", str(tmp_path / "out")) == "absent"


def test_fetch_found_round_trips_bytes(tmp_path):
    client = FakeS3Client()
    client.objects["dev-open201/mi/mi.ts"] = b"2026-08-28T00:00:00"
    mem = cc.S3Memory(client, "bucket", "dev-open201")
    dest = str(tmp_path / "mi.ts")
    assert mem.fetch("dev-open201/mi/mi.ts", dest) == "found"
    assert open(dest, "rb").read() == b"2026-08-28T00:00:00"


def test_fetch_unreadable_store_is_unknown_not_absent(tmp_path):
    """The OPEN-152 property: a store that did not answer must never look like an empty one."""
    mem = cc.S3Memory(FlakyS3Client(), "bucket", "dev-open201")
    assert mem.fetch("dev-open201/mi/mi.ts", str(tmp_path / "out")) == "unknown"


def test_empty_prefix_is_refused_at_construction():
    with pytest.raises(ValueError):
        cc.S3Memory(FakeS3Client(), "bucket", "")


def test_hydrate_markers_raises_on_unknown_rather_than_treating_absent(tmp_path):
    mem = cc.S3Memory(FlakyS3Client(), "bucket", "dev-open201")
    with pytest.raises(cc.MemoryUnavailable):
        mem.hydrate_markers("mi", "mi", str(tmp_path))


def test_hydrate_markers_absent_is_a_clean_full_run(tmp_path):
    mem = cc.S3Memory(FakeS3Client(), "bucket", "dev-open201")
    found = mem.hydrate_markers("ut", "ut_session_2025S2", str(tmp_path))
    assert found is False


# ── Publish ordering -- the safety property scraper-memory.sh established ──────────────────────

def test_persist_markers_writes_watermark_last(tmp_path):
    client = FakeS3Client()
    mem = cc.S3Memory(client, "bucket", "dev-open201")
    for name in ("ut_session.count", "ut_session.imported", "ut_session.ts"):
        (tmp_path / name).write_text("x")
    mem.persist_markers("ut", "ut_session", str(tmp_path))
    assert client.put_calls[-1].endswith(".ts"), (
        "the watermark must be the last object published -- a partial publish must never "
        "leave a fresh cutoff sitting beside stale reporting markers"
    )


def test_hydrate_cache_only_fetches_matching_glob(tmp_path):
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/unrelated.txt"] = b"ignore me"
    mem = cc.S3Memory(client, "bucket", "dev-open201")
    fetched = mem.hydrate_cache("mi", str(tmp_path), "mi_last_actions_*.json")
    assert fetched == ["mi_last_actions_2025-2026.json"]
    assert not (tmp_path / "unrelated.txt").exists()


# ── The unreachable-site matcher -- sourced from import-summary.sh, not reimplemented ──────────

def test_unreachable_matcher_fires_on_waf_marker(tmp_path):
    out = tmp_path / "scrape_output.log"
    out.write_text("some ordinary log line\nWAF block detected on request 3\n")
    assert cc.scrape_output_shows_unreachable_site(str(out)) is True


def test_unreachable_matcher_does_not_fire_on_ordinary_output(tmp_path):
    out = tmp_path / "scrape_output.log"
    out.write_text("scraped 5 bills\nno objects returned from BillScraper\n")
    assert cc.scrape_output_shows_unreachable_site(str(out)) is False


def test_unreachable_matcher_respects_negation(tmp_path):
    out = tmp_path / "scrape_output.log"
    out.write_text("no WAF block detected this run\n")
    assert cc.scrape_output_shows_unreachable_site(str(out)) is False


# ── main(): the end-to-end paths ────────────────────────────────────────────────────────────

def _fake_os_update(tmp_path, *, exit_code=0, stderr_text="", bill_files=1, argv_file=None,
                    other_files=()):
    """A stand-in for the real os-update binary, matching run-scrape.sh's own
    OS_UPDATE_OVERRIDE convention for driving this script without the real toolchain.

    When `argv_file` is given, records the exact argv this invocation received -- one per
    line -- so a test can assert on the command cloud_collector actually built rather than
    only on its externally-visible effects.
    """
    script = tmp_path / "fake_os_update.sh"
    lines = ["#!/usr/bin/env bash", "set -e"]
    if argv_file:
        lines.append(f'printf "%s\\n" "$@" > {str(argv_file)!r}')
    if stderr_text:
        lines.append(f"echo {stderr_text!r} 1>&2")
    # `--datadir DIR` is always the last two arguments in cloud_collector's invocation.
    # `${!#}` (indirect expansion on $#) rather than `${@: -1}` -- LESSONS.md SS7: this Mac's
    # bash is 3.2.57 and negative-offset parameter slicing needs bash 4.3+.
    lines.append('DATADIR="${!#}"')
    lines.append("mkdir -p \"$DATADIR/bills\"")
    for i in range(bill_files):
        lines.append(f'echo "{{}}" > "$DATADIR/bills/bill_{i}.json"')
    for name in other_files:
        lines.append(f'echo "{{}}" > "$DATADIR/bills/{name}"')
    lines.append(f"exit {exit_code}")
    script.write_text("\n".join(lines) + "\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script)


def test_main_full_run_ok(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=3))
    client = FakeS3Client()

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 0

    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"
    assert record["mode"] == "full"
    assert record["found"] == 3
    assert "new" not in record and "updated" not in record and "noop" not in record

    manifest_key = [k for k in client.put_calls if k.endswith("_manifest.json")]
    assert manifest_key, "a successful run must publish a completion marker"
    watermark_keys = [k for k in client.put_calls if k.endswith(".ts")]
    assert watermark_keys, "a successful run must publish its watermark"


def test_main_second_run_is_incremental(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["mode"] == "incremental"

    # pm-review: an "incremental" label with no effect on the scraper is not incremental --
    # confirm the actual argv includes both the derived start= cutoff and a --cachedir so
    # mi/bills.py-style per-jurisdiction cache reads have somewhere real to look.
    argv = argv_file.read_text().splitlines()
    assert any(a.startswith("start=2026-08-20T23:00:00") for a in argv), argv
    assert "--cachedir" in argv, argv


# ── SYNC-181: full=true is a full collection of the session, watermark or not ─────────────────

def test_main_full_true_runs_full_with_no_start_and_keeps_the_sessions_own_key(tmp_path, monkeypatch, capsys):
    """A re-import: a watermark exists, but `full=true` runs full, hands the scraper no `start=` and not `full=`,
    and publishes the watermark under the session's ordinary key, so the next nightly continues from it."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=2, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["ut", "session=2025S2", "full=true"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert (record["status"], record["mode"], record["found"]) == ("ok", "full", 2)
    argv = argv_file.read_text().splitlines()
    assert argv == ["ut", "--scrape", "bills", "session=2025S2", "--cachedir", argv[5], "--datadir", argv[7]], argv
    # SYNC-226: the session's own watermark is staged with the run; cloud_loader.py publishes it after a good import
    assert "dev-open201/ut/ut_2025S2/ut_2025S2.ts" not in client.put_calls
    assert any(k.startswith("working-tier/ut/") and k.endswith("/_pending/ut_2025S2.ts") for k in client.put_calls)


def test_main_full_with_any_other_value_is_refused_before_scraping(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, argv_file=argv_file))
    for value in ("false", "1", "yes", ""):
        rc = cc.main(["ut", "session=2025S2", f"full={value}"], s3_client=FakeS3Client())
        assert rc == 1, value
        assert not argv_file.exists(), value
    assert "full must be 'true'" in capsys.readouterr().err


# ── OPEN-501: scrape.start_filter from the manifest decides whether start= is passed ─────────

def test_main_start_filter_false_runs_full_without_start(tmp_path, monkeypatch, capsys):
    """nc's manifest entry says start_filter: false. A watermark is present, so before OPEN-501
    this run would have handed the scraper start= (Pennsylvania's crash). It must run full,
    pass no start=, and still publish its watermark."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/nc/nc_2025/nc_2025.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["nc", "session=2025"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"
    assert record["mode"] == "full"
    argv = argv_file.read_text().splitlines()
    assert not any(a.startswith("start=") for a in argv), argv
    assert any(k.endswith("nc_2025.ts") for k in client.put_calls), "the watermark is still written"


def test_main_usa_reads_the_us_manifest_entry(tmp_path, monkeypatch, capsys):
    """The scraper is "usa", the manifest code is "us" (start_filter: true): still incremental."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/usa/usa_119_lower/usa_119_lower.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["usa", "session=119", "chamber=lower"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["mode"] == "incremental"
    assert any(a.startswith("start=") for a in argv_file.read_text().splitlines())


def test_main_unreadable_manifest_refuses_before_scraping(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    bad = tmp_path / "jurisdictions.yaml"
    bad.write_text("ut: [not, a, mapping\n")
    real = cc.scraper_takes_start
    monkeypatch.setattr(cc, "scraper_takes_start", lambda source: real(source, manifest_path=str(bad)))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"
    assert not argv_file.exists(), "the scraper must not run"
    assert not any(k.endswith(".ts") for k in client.put_calls)


def test_scraper_takes_start_reads_the_real_manifest():
    assert cc.scraper_takes_start("ut") is True
    assert cc.scraper_takes_start("nc") is False
    # OPEN-609: MA takes start= since the manifest flip (the catch-up record is read and saved only on a run given start=)
    assert cc.scraper_takes_start("ma") is True
    assert cc.scraper_takes_start("usa") is True
    # absent from the manifest (a brand-new probe candidate): today's behaviour
    assert cc.scraper_takes_start("zz") is True


def test_scraper_takes_start_maps_usa_to_us(tmp_path):
    """"usa" must read the "us" entry, not fall through to the absent-state default."""
    real = open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")).read()
    us_block = real.index("\nus:\n")
    flipped = real[:us_block] + real[us_block:].replace("start_filter: true", "start_filter: false", 1)
    path = tmp_path / "jurisdictions.yaml"
    path.write_text(flipped)
    assert cc.scraper_takes_start("usa", manifest_path=str(path)) is False


# --- OPEN-592: a state's SEPARATE votes scraper (manifest scrape.votes_scraper) ------------------

def _real_manifest_without_oregon():
    """The real manifest's text with its "or" entry taken out. Oregon got a real entry on
    2026-11-16 (OPEN-589), so these tests build the Oregon they need instead of depending on the
    real manifest having none (they began failing then; CI did not run this file until OPEN-501)."""
    real = open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")).read()
    if "\nor:\n" not in real:
        return real
    start = real.index("\nor:\n")
    nxt = re.search(r"\n[a-z]{2,3}:\n", real[start + 1:])
    return real[:start + 1] + (real[start + 1 + nxt.start() + 1:] if nxt else "")


def _manifest_without_oregon(tmp_path):
    path = tmp_path / "jurisdictions-no-or.yaml"
    path.write_text(_real_manifest_without_oregon())
    return str(path)


def _manifest_with_oregon(tmp_path, *, votes_scraper):
    """The real manifest (its own "or" entry taken out) plus an "or" entry copied from Utah's
    (start_filter: true), with votes_scraper set as asked -- Oregon's shape (probe gate B: votes
    scraper registered)."""
    real = _real_manifest_without_oregon()
    start, end = real.index("\nut:\n"), real.index("\naz:\n")
    block = real[start:end].replace("\nut:\n", "\nor:\n", 1)
    block = block.replace("scraper_module: ut", "scraper_module: or", 1)  # OPEN-555: one entry per module
    assert "    votes_scraper: false" in block
    block = block.replace("    votes_scraper: false",
                          f"    votes_scraper: {'true' if votes_scraper else 'false'}", 1)
    path = tmp_path / "jurisdictions.yaml"
    path.write_text(real + block)
    return str(path)


def _point_manifest_at(monkeypatch, path):
    real = cc._manifest_scrape_entry
    monkeypatch.setattr(cc, "_manifest_scrape_entry",
                        lambda source, manifest_path=None: real(source, manifest_path=path))


def _run_oregon(tmp_path, monkeypatch, capsys, *, manifest, watermark, args=("session=2025R1",),
                client=None, **fake):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    fake.setdefault("bill_files", 1)
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, argv_file=argv_file, **fake))
    if manifest is not None:
        _point_manifest_at(monkeypatch, manifest)
    client = client if client is not None else FakeS3Client()
    if watermark:
        client.objects["dev-open201/or/or_2025R1/or_2025R1.ts"] = b"2026-08-28T00:00:00"
    rc = cc.main(["or", *args], s3_client=client)
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    argv = argv_file.read_text().splitlines() if argv_file.exists() else None
    return rc, record, argv


def test_main_votes_scraper_true_appends_votes_after_bills_args(tmp_path, monkeypatch, capsys):
    rc, record, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=True,
                                   manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0 and record["mode"] == "incremental"
    assert argv == ["or", "--scrape", "bills", "session=2025R1", "start=2026-08-20T23:00:00",
                    "votes", "session=2025R1", "--cachedir", argv[8], "--datadir", argv[10]], argv


def test_main_votes_scraper_true_full_run(tmp_path, monkeypatch, capsys):
    rc, record, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=False,
                                   manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0 and record["mode"] == "full"
    assert argv[:6] == ["or", "--scrape", "bills", "session=2025R1", "votes", "session=2025R1"], argv
    assert argv[6] == "--cachedir"


def test_main_start_is_never_after_votes(tmp_path, monkeypatch, capsys):
    """os-update hands each k=v to the scraper named just before it: `start=` after `votes`
    would go to the votes scraper (which takes none) and come off `bills`."""
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=True,
                              manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0
    votes_at = argv.index("votes")
    assert [a for a in argv[votes_at + 1:] if "=" in a] == ["session=2025R1"], argv
    assert argv.index("bills") < [i for i, a in enumerate(argv) if a.startswith("start=")][0] < votes_at


def test_main_votes_scraper_gets_the_runs_own_session(tmp_path, monkeypatch, capsys):
    """OPEN-592 review finding 2: os-update gives k=v only to the scraper named before it, so
    without its own session= the votes scraper falls back to every ACTIVE session -- a
    backfill of an older session would collect the current session's votes."""
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=False,
                              args=("session=2023R1",),
                              manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0
    assert argv[:6] == ["or", "--scrape", "bills", "session=2023R1", "votes", "session=2023R1"], argv


def test_main_votes_scraper_gets_only_session_not_other_params(tmp_path, monkeypatch, capsys):
    """Only session= is copied to votes -- other bills arguments (usa's chamber=, say) and
    start= stay on bills."""
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=True,
                              args=("session=2025R1", "chamber=upper"),
                              manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0
    votes_at = argv.index("votes")
    assert "chamber=upper" in argv[:votes_at]
    assert [a for a in argv[votes_at + 1:] if "=" in a] == ["session=2025R1"], argv


def test_main_votes_scraper_no_session_given_votes_gets_none(tmp_path, monkeypatch, capsys):
    """No session for the run: neither scraper gets one (os-update's active-session fallback,
    unchanged)."""
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=False, args=(),
                              manifest=_manifest_with_oregon(tmp_path, votes_scraper=True))
    assert rc == 0
    assert argv[:4] == ["or", "--scrape", "bills", "votes"], argv
    assert argv[4] == "--cachedir"


def test_main_empty_votes_after_bills_is_not_a_no_op(tmp_path, monkeypatch, capsys):
    """OPEN-592 review finding 1: bills wrote files, then the votes scraper returned nothing
    (core raises 'no objects returned from ORVoteScraper scrape', os-update exits 1). That must
    NOT take the OPEN-244 no-op path -- which would advance the watermark past these bills and
    publish an empty manifest, losing them. It fails instead: watermark and manifest untouched,
    so the next run collects the same bills again."""
    client = FakeS3Client()
    rc, record, _ = _run_oregon(
        tmp_path, monkeypatch, capsys, watermark=True, client=client,
        manifest=_manifest_with_oregon(tmp_path, votes_scraper=True),
        exit_code=1, bill_files=3,
        other_files=("jurisdiction_x.json", "organization_y.json"),
        stderr_text="openstates.exceptions.ScrapeError: no objects returned from ORVoteScraper scrape")
    assert rc == 1
    assert record["status"] == "failed"
    assert not any(k.endswith(".ts") for k in client.put_calls), client.put_calls
    assert not any(k.endswith("_manifest.json") for k in client.put_calls), client.put_calls
    assert client.objects["dev-open201/or/or_2025R1/or_2025R1.ts"] == b"2026-08-28T00:00:00"


def test_main_empty_bills_with_only_jurisdiction_files_is_still_a_no_op(tmp_path, monkeypatch,
                                                                        capsys):
    """The real os-update always writes the jurisdiction and its organizations before any
    scraper runs; those alone must not stop a genuine no-op (bills empty, so os-update stopped
    before votes ever ran)."""
    client = FakeS3Client()
    rc, record, _ = _run_oregon(
        tmp_path, monkeypatch, capsys, watermark=True, client=client,
        manifest=_manifest_with_oregon(tmp_path, votes_scraper=True),
        exit_code=1, bill_files=0,
        other_files=("jurisdiction_x.json", "organization_y.json"),
        stderr_text="openstates.exceptions.ScrapeError: no objects returned from ORBillScraper scrape")
    assert rc == 0
    assert record["status"] == "ok" and record["found"] == 0
    assert any(k.endswith(".ts") for k in client.put_calls)


def test_main_votes_scraper_false_no_votes(tmp_path, monkeypatch, capsys):
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=True,
                              manifest=_manifest_with_oregon(tmp_path, votes_scraper=False))
    assert rc == 0
    assert "votes" not in argv, argv


def test_main_state_absent_from_manifest_no_votes(tmp_path, monkeypatch, capsys):
    """A state with no manifest entry: bills only, exactly as before OPEN-592."""
    rc, _, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=False,
                              manifest=_manifest_without_oregon(tmp_path))
    assert rc == 0
    assert "votes" not in argv, argv


def test_main_invalid_manifest_stops_before_scraping_for_votes(tmp_path, monkeypatch, capsys):
    """scraper_has_votes() on its own (scraper_takes_start stubbed to succeed) must still stop
    the run when the manifest does not validate."""
    bad = tmp_path / "jurisdictions.yaml"
    bad.write_text("or: [not, a, mapping\n")
    monkeypatch.setattr(cc, "scraper_takes_start", lambda source: True)
    real = cc.scraper_has_votes
    monkeypatch.setattr(cc, "scraper_has_votes", lambda source: real(source, manifest_path=str(bad)))
    rc, record, argv = _run_oregon(tmp_path, monkeypatch, capsys, watermark=False, manifest=None)
    assert rc == 1
    assert record["status"] == "failed"
    assert argv is None, "the scraper must not run"


def test_main_massachusetts_command_gets_start_and_stays_bills_only(tmp_path, monkeypatch, capsys):
    """OPEN-592 + OPEN-609: MA's routine command stays bills-only (its votes come from ma/bills.py; Ramon, 2026-11-16:
    MAVoteScraper stays off) but, since the manifest says `scrape.start_filter: true` (OPEN-609), an incremental MA run
    is handed `start=<watermark - margin>` like any other start-taking state (the catch-up record is read and saved only
    on a run given `start=`). Intentionally changed from the OPEN-592 'unchanged' test: the flip changes the MA command."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/ma/ma_194th/ma_194th.ts"] = b"2026-08-28T00:00:00"
    rc = cc.main(["ma", "session=194th"], s3_client=client)
    assert rc == 0
    argv = argv_file.read_text().splitlines()
    assert argv == ["ma", "--scrape", "bills", "session=194th", "start=2026-08-20T23:00:00",
                    "--cachedir", argv[6], "--datadir", argv[8]], argv


def test_main_plain_state_command_unchanged(tmp_path, monkeypatch, capsys):
    """OPEN-592: a plain state (votes_scraper false) keeps today's exact command, incremental."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"
    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 0
    argv = argv_file.read_text().splitlines()
    assert argv == ["ut", "--scrape", "bills", "session=2025S2", "start=2026-08-20T23:00:00",
                    "--cachedir", argv[6], "--datadir", argv[8]], argv


def test_scraper_has_votes_reads_the_real_manifest():
    for code in ("usa", "fl", "wa", "va", "mi", "ut", "az", "ma", "nc", "al", "pa", "ne", "la"):
        assert cc.scraper_has_votes(code) is False, code
    assert cc.scraper_has_votes("zz") is False


def test_main_same_session_different_chamber_does_not_share_a_watermark(tmp_path, monkeypatch, capsys):
    """The real OPEN-191 bug: a same-session second chamber run must be its own `full` run, not
    silently inherit the first chamber's watermark and go "incremental" against a cutoff from a
    chamber it never actually collected."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    # Only the lower chamber has ever been collected -- its watermark exists under its own key.
    client.objects["dev-open201/usa/usa_119_lower/usa_119_lower.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["usa", "session=119", "chamber=upper"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["mode"] == "full"


def test_main_mode_requires_ts_specifically_not_any_marker(tmp_path, monkeypatch, capsys):
    """pm-review's sharpest correctness finding: a `.count` present without a `.ts` must
    still be a full run. `.ts` is published last precisely so a partial publish leaves it
    absent -- reading "any marker present" as "incremental" defeats that on the way back in.
    """
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    # .count and .imported exist (a prior partial publish); .ts does not.
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.count"] = b"5:full"
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.imported"] = b"ok:5:0:0:full"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["mode"] == "full"


def test_main_drops_stale_imported_marker_from_a_collect_only_run(tmp_path, monkeypatch):
    """A collect-only run must never republish someone else's `.imported` -- it describes a
    LOAD outcome this runner did not produce."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.imported"] = b"ok:1:0:0:full"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)
    assert rc == 0
    assert not any(k.endswith(".imported") for k in client.put_calls), client.put_calls


def test_main_michigan_baseline_vanishing_between_list_and_fetch_still_refuses(tmp_path, monkeypatch, capsys):
    """pm-review's race: the object is listed but gone by download time. Must refuse exactly
    as if it had never been listed at all -- not treated as present."""
    class VanishingClient(FakeS3Client):
        def download_file(self, bucket, key, dest):
            raise ClientError({"Error": {"Code": "404", "Message": "Not Found"}}, "GetObject")

    client = VanishingClient()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))

    rc = cc.main(["mi"], s3_client=client)

    assert rc == cc.EXIT_DO_NOT_RETRY
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_manifest_not_published_if_memory_persist_fails(tmp_path, monkeypatch):
    """The completion marker must not become visible while memory publication can still
    fail -- pm-review's ordering finding. A loader must never see a run as complete while
    the watermark that run should have advanced might not have."""
    class FailsOnWatermark(FakeS3Client):
        def upload_file(self, local_path, bucket, key):
            if key.endswith(".ts"):
                raise RuntimeError("simulated S3 outage")
            super().upload_file(local_path, bucket, key)

    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FailsOnWatermark()

    with pytest.raises(RuntimeError):
        cc.main(["ut", "session=2025S2"], s3_client=client)

    assert not any(k.endswith("_manifest.json") for k in client.put_calls), (
        "a run whose watermark failed to publish must not leave a completion marker behind"
    )


def test_main_unexpected_exception_still_emits_a_completion_record(tmp_path, monkeypatch, capsys):
    """Contract SS2: only a killed process may emit no record at all. An unhandled exception
    with no more specific handler -- here, an upload failure for the raw scraped output,
    which nothing in _collect wraps -- must still report `failed` before it propagates."""
    class ExplodesOnUpload(FakeS3Client):
        def upload_file(self, local_path, bucket, key):
            raise RuntimeError("boom")

    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))

    with pytest.raises(RuntimeError):
        cc.main(["ut", "session=2025S2"], s3_client=ExplodesOnUpload())

    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_michigan_refuses_without_baseline(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    flag = tmp_path / "do-not-retry"
    monkeypatch.setenv("DO_NOT_RETRY_FLAG", str(flag))

    rc = cc.main(["mi"], s3_client=FakeS3Client())

    assert rc == cc.EXIT_DO_NOT_RETRY
    assert flag.exists(), "a refusal to run must signal do-not-retry, not just a nonzero exit"
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def _fresh_mi_cookie_body(now=None, expires_in=7200):
    now = now if now is not None else time.time()
    return json.dumps({
        "x-bni-fpc": {"value": "fake-cookie-value", "expires": now + expires_in},
        "_meta": {"user_agent": "fake-ua"},
    }).encode()


def test_main_michigan_proceeds_with_baseline_and_fresh_cookie_present(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=2))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = _fresh_mi_cookie_body()

    rc = cc.main(["mi"], s3_client=client)
    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"


def test_main_michigan_logs_the_cookie_age_from_minted_at(tmp_path, monkeypatch, capsys):
    """OPEN-232: a real cookie's `expires` is ~1 year out, so the run says how old the mint is."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    body = json.loads(_fresh_mi_cookie_body())
    body["_meta"]["minted_at"] = time.time() - 5.5 * 3600
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = json.dumps(body).encode()

    assert cc.main(["mi"], s3_client=client) == 0
    assert "Michigan WAF cookie: minted 5.5 h ago" in capsys.readouterr().err


def test_main_michigan_says_so_when_the_cookie_has_no_minted_at(tmp_path, monkeypatch, capsys):
    """A cookie published before OPEN-232 (the one in S3 today) still runs; the log says the age is unknown."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = _fresh_mi_cookie_body()

    assert cc.main(["mi"], s3_client=client) == 0
    assert "no minted_at recorded" in capsys.readouterr().err


@pytest.mark.parametrize("meta", [
    {"user_agent": "ua"},                         # published before OPEN-232
    {"user_agent": "ua", "minted_at": True},      # a bool is not a timestamp
    {"user_agent": "ua", "minted_at": "today"},
    {"user_agent": "ua", "minted_at": float("nan")},
    {"user_agent": "ua", "minted_at": float("inf")},
])
def test_mi_waf_cookie_minted_age_is_none_unless_a_real_timestamp(tmp_path, meta):
    (tmp_path / "mi_waf_cookies.json").write_text(json.dumps({"x-bni-fpc": {"value": "v", "expires": 1}, "_meta": meta}))
    assert cc._mi_waf_cookie_minted_age_seconds(str(tmp_path), "mi_waf_cookies.json", 1000.0) is None


def test_mi_waf_cookie_minted_age_is_none_for_a_missing_or_unparsable_file(tmp_path):
    assert cc._mi_waf_cookie_minted_age_seconds(str(tmp_path), "mi_waf_cookies.json", 1000.0) is None
    (tmp_path / "mi_waf_cookies.json").write_text("not json")
    assert cc._mi_waf_cookie_minted_age_seconds(str(tmp_path), "mi_waf_cookies.json", 1000.0) is None


def test_mi_waf_cookie_minted_age_is_now_minus_minted_at(tmp_path):
    (tmp_path / "mi_waf_cookies.json").write_text(json.dumps({"_meta": {"user_agent": "ua", "minted_at": 400.0}}))
    assert cc._mi_waf_cookie_minted_age_seconds(str(tmp_path), "mi_waf_cookies.json", 1000.0) == 600.0


def test_main_michigan_refuses_without_a_published_cookie(tmp_path, monkeypatch, capsys):
    """OPEN-188: a bare run (baseline present, but no published cookie at all) must be
    impossible by construction -- exactly the OPEN-152/153 mistake."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    # deliberately no mi_waf_cookies.json object at all

    rc = cc.main(["mi"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_michigan_refuses_with_a_stale_cookie(tmp_path, monkeypatch, capsys):
    """A cookie that technically parses but is expired (or expiring within the freshness
    floor) must refuse exactly as if it were missing -- OPEN-188's "stale beyond threshold"
    criterion."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = _fresh_mi_cookie_body(
        expires_in=-60  # already expired
    )

    rc = cc.main(["mi"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_michigan_refuses_with_an_unparsable_cookie_file(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = b"not json"

    rc = cc.main(["mi"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_michigan_cookie_refusal_is_retryable_not_do_not_retry(tmp_path, monkeypatch, capsys):
    """Unlike the missing-baseline case, a missing/stale cookie is expected to self-heal at
    the mac's own next scheduled publish tick -- it must NOT set the do-not-retry flag."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    flag = tmp_path / "do-not-retry"
    monkeypatch.setenv("DO_NOT_RETRY_FLAG", str(flag))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"

    rc = cc.main(["mi"], s3_client=client)

    assert rc == 1
    assert rc != cc.EXIT_DO_NOT_RETRY
    assert not flag.exists()


def test_mi_waf_cookies_are_fresh_rejects_empty_cookie_set(tmp_path):
    path = tmp_path / "mi_waf_cookies.json"
    path.write_text(json.dumps({"_meta": {"user_agent": "ua"}}))
    assert cc._mi_waf_cookies_are_fresh(str(tmp_path), "mi_waf_cookies.json", time.time(), 600) is False


def test_mi_waf_cookies_are_fresh_rejects_nan_expires(tmp_path):
    """pm-review: json.loads accepts the non-standard NaN literal, and float("nan") < x is
    always False -- so this must be checked explicitly rather than relying on the comparison
    alone to reject it."""
    path = tmp_path / "mi_waf_cookies.json"
    # json.dumps also emits NaN for float("nan") -- write the literal directly rather than
    # relying on that, so this test exercises exactly what a real (malformed) file looks like.
    path.write_text('{"x": {"value": "y", "expires": NaN}}')
    assert cc._mi_waf_cookies_are_fresh(str(tmp_path), "mi_waf_cookies.json", time.time(), 600) is False


def test_mi_waf_cookies_are_fresh_rejects_infinite_expires(tmp_path):
    path = tmp_path / "mi_waf_cookies.json"
    path.write_text('{"x": {"value": "y", "expires": Infinity}}')
    assert cc._mi_waf_cookies_are_fresh(str(tmp_path), "mi_waf_cookies.json", time.time(), 600) is False


def test_mi_waf_cookies_are_fresh_rejects_boolean_expires(tmp_path):
    """bool is a subclass of int in Python -- True/False must not be accepted as a numeric
    expires just because isinstance(x, (int, float)) is technically satisfied."""
    path = tmp_path / "mi_waf_cookies.json"
    path.write_text(json.dumps({"x": {"value": "y", "expires": True}}))
    assert cc._mi_waf_cookies_are_fresh(str(tmp_path), "mi_waf_cookies.json", time.time(), 600) is False


def test_mi_waf_cookies_are_fresh_accepts_a_genuinely_fresh_file(tmp_path):
    now = time.time()
    path = tmp_path / "mi_waf_cookies.json"
    path.write_bytes(_fresh_mi_cookie_body(now=now, expires_in=3600))
    assert cc._mi_waf_cookies_are_fresh(str(tmp_path), "mi_waf_cookies.json", now, 600) is True


def test_main_unreachable_site_is_terminal(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv(
        "OS_UPDATE",
        _fake_os_update(tmp_path, exit_code=1, stderr_text="WAF block detected"),
    )
    flag = tmp_path / "do-not-retry"
    monkeypatch.setenv("DO_NOT_RETRY_FLAG", str(flag))

    rc = cc.main(["mi_test"], s3_client=FakeS3Client())

    assert rc == cc.EXIT_DO_NOT_RETRY
    assert flag.exists()
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "unreachable"
    assert "found" not in record, "an unreachable run measured nothing and must not report a count"


def test_main_ordinary_failure_is_retryable(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, exit_code=1, stderr_text="Traceback (boom)"))

    rc = cc.main(["mi_test"], s3_client=FakeS3Client())

    assert rc == 1
    assert rc != cc.EXIT_DO_NOT_RETRY
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_incremental_no_op_is_ok_not_failed(tmp_path, monkeypatch, capsys):
    """OPEN-244/OPEN-152: 'no objects returned from' in an incremental run, with no
    unreachable-site marker present, is a genuine benign no-op -- nothing changed since the
    watermark -- and must record ok/found=0 while still advancing the watermark, not fail."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv(
        "OS_UPDATE",
        _fake_os_update(
            tmp_path, exit_code=1,
            stderr_text="openstates.exceptions.ScrapeError: no objects returned from FlBillScraper scrape",
            bill_files=0,
        ),
    )
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)

    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"
    assert record["mode"] == "incremental"
    assert record["found"] == 0

    # SYNC-226: a no-op still has a watermark to advance (OPEN-181), staged with its (empty) run; the loader publishes it
    assert "dev-open201/ut/ut_2025S2/ut_2025S2.ts" not in client.put_calls
    assert any(k.endswith("/_pending/ut_2025S2.ts") for k in client.put_calls), "a no-op must still stage its watermark"
    count_keys = [k for k in client.put_calls if k.endswith(".count")]
    assert count_keys, "a no-op must still publish its count marker"
    assert client.objects[count_keys[0]] == b"0:incremental"
    # OPEN-245: a no-op scraped nothing, but it MUST still publish a manifest -- an empty one --
    # because that's the one signal cloud_loader.py (OPEN-190) treats as authorising a load at
    # all. Without it, the loader can't tell "genuinely nothing to load" apart from "this run
    # never finished" and refuses to proceed (found live: OPEN-244 made a no-op reach the load
    # step for the first time, and cloud_loader.py had no manifest to find there).
    #
    # pm-review: pin the exact key AND payload the loader will actually look up
    # (working-tier/{source}/{run_id}/_manifest.json, matching cloud_loader.py's own
    # _fetch_manifest()), not just "some key ending in _manifest.json" -- a manifest published
    # to the wrong path or naming a different run_id would satisfy the looser check while still
    # leaving the loader unable to find it.
    expected_manifest_key = f"working-tier/ut/{record['run_id']}/_manifest.json"
    assert expected_manifest_key in client.put_calls, client.put_calls
    manifest = json.loads(client.objects[expected_manifest_key])
    assert manifest == {"run_id": record["run_id"], "source": "ut", "objects": []}


def test_main_unreachable_takes_precedence_over_no_op_when_both_markers_present(
    tmp_path, monkeypatch, capsys
):
    """OPEN-152's exact precedence, ported to cloud_collector.py: 'no objects returned from'
    is necessary but not sufficient for a no-op -- a WAF block that also happens to yield zero
    objects must still classify as unreachable, not as a benign no-op. Getting this backwards
    is what let a WAF-blocked MI run once record ok:0:0:0 and silently advance its watermark
    past a window it never actually examined."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv(
        "OS_UPDATE",
        _fake_os_update(
            tmp_path, exit_code=1,
            stderr_text="WAF block detected\nno objects returned from FlBillScraper scrape",
            bill_files=0,
        ),
    )
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)

    assert rc == cc.EXIT_DO_NOT_RETRY
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "unreachable"
    # The historically critical part (OPEN-152): an unreachable run must NOT advance the
    # watermark -- a WAF-blocked MI run once did exactly that, silently skipping a window it
    # never actually examined. Confirm no marker was published, not just the status label.
    assert not any(k.endswith((".ts", ".count")) for k in client.put_calls), client.put_calls


def test_main_full_run_no_objects_still_fails_not_a_no_op(tmp_path, monkeypatch, capsys):
    """The no-op path is gated on mode == 'incremental' specifically, matching
    run-scrape.sh's own condition -- a full run finding nothing has no watermark to have
    "advanced past", so there is no benign interpretation to fall back to."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv(
        "OS_UPDATE",
        _fake_os_update(
            tmp_path, exit_code=1,
            stderr_text="no objects returned from FlBillScraper scrape",
            bill_files=0,
        ),
    )

    client = FakeS3Client()
    rc = cc.main(["ut", "session=2025S2"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"
    assert record["mode"] == "full"
    assert not any(k.endswith((".ts", ".count")) for k in client.put_calls), client.put_calls


def test_main_rejects_malformed_params(capsys):
    rc = cc.main(["ut", "not-a-kv-pair"])
    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


# --- SourceLock (OPEN-187) -----------------------------------------------------------------


def test_lock_acquire_then_second_attempt_is_refused():
    client = FakeS3Client()
    first = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    second = cc.SourceLock(client, "bucket", "dev-open187", holder="run-b")

    assert first.acquire("mi") is True
    assert second.acquire("mi") is False


def test_lock_released_lock_can_be_reacquired():
    client = FakeS3Client()
    first = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    second = cc.SourceLock(client, "bucket", "dev-open187", holder="run-b")

    assert first.acquire("mi") is True
    first.release("mi")
    assert second.acquire("mi") is True


def test_lock_stale_lock_is_reclaimed_not_refused():
    """A holder that died leaves its lock object exactly as it wrote it -- expires_at in the
    past is the only signal that distinguishes "abandoned" from "still running", since there
    is no pid to check across machines (SourceLock's own docstring)."""
    client = FakeS3Client()
    stale = json.dumps({"holder": "dead-run", "acquired_at": 0, "expires_at": 1}).encode()
    client.put_object(Bucket="bucket", Key="dev-open187/mi/_lock", Body=stale)

    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-b")
    assert lock.acquire("mi") is True


def test_lock_live_lock_is_not_reclaimed():
    client = FakeS3Client()
    live = json.dumps({"holder": "live-run", "acquired_at": cc.time.time(),
                        "expires_at": cc.time.time() + 3600}).encode()
    client.put_object(Bucket="bucket", Key="dev-open187/mi/_lock", Body=live)

    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-b")
    assert lock.acquire("mi") is False


def test_derive_scrape_key_no_params_is_bare_source():
    assert cc.derive_scrape_key("wa", {}) == "wa"


def test_derive_scrape_key_session_only_matches_existing_persisted_format():
    """Backward compatible: FL/UT already have real S3 objects under `fl_2026`/`ut_2025S2` --
    this must keep deriving exactly that, not a new format that orphans them."""
    assert cc.derive_scrape_key("fl", {"session": "2026"}) == "fl_2026"
    assert cc.derive_scrape_key("ut", {"session": "2025S2"}) == "ut_2025S2"


def test_derive_scrape_key_distinguishes_same_session_different_chamber():
    """The actual bug found in OPEN-191's rehearsal: both USA chamber runs shared `session=119`
    and nothing else distinguished them, so upper silently hydrated lower's watermark and
    crashed running "incremental" against a chamber it had never collected."""
    lower = cc.derive_scrape_key("usa", {"session": "119", "chamber": "lower"})
    upper = cc.derive_scrape_key("usa", {"session": "119", "chamber": "upper"})
    assert lower != upper
    assert lower == "usa_119_lower"
    assert upper == "usa_119_upper"


def test_derive_scrape_key_order_independent():
    """Params arrive as whatever order the caller's key=value tokens were given in -- the key
    must not depend on that order, or the same logical target could derive two different keys
    across two runs."""
    a = cc.derive_scrape_key("usa", {"session": "119", "chamber": "upper"})
    b = cc.derive_scrape_key("usa", {"chamber": "upper", "session": "119"})
    assert a == b


def test_lock_keyed_on_source_not_scrape_key():
    """FL's eight sessions share one data directory -- OPEN-154's own reasoning for keying the
    local lock on $STATE rather than the scrape key applies identically here."""
    client = FakeS3Client()
    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    assert lock.key("fl") == "dev-open187/fl/_lock"


def test_lock_unavailable_is_not_the_same_as_refused():
    """A credential/network problem must not be read as "someone else holds it" -- that would
    silently convert an S3 blip into every jurisdiction refusing to run at once."""
    class ExplodingClient(FakeS3Client):
        def put_object(self, **kwargs):
            raise ClientError({"Error": {"Code": "AccessDenied", "Message": "nope"}}, "PutObject")

    lock = cc.SourceLock(ExplodingClient(), "bucket", "dev-open187", holder="run-a")
    with pytest.raises(cc.LockUnavailable):
        lock.acquire("mi")


def test_lock_release_without_acquire_is_a_noop():
    client = FakeS3Client()
    cc.SourceLock(client, "bucket", "dev-open187", holder="run-a").release("mi")
    assert client.objects == {}


def test_lock_malformed_body_is_unavailable_not_reclaimed():
    """pm-review's finding: json.JSONDecodeError/TypeError are not ClientErrors, so without
    converting them, a lock body this process can't parse would propagate as a raw, uncaught
    exception out of acquire() -- past LockUnavailable's handling in main(), past contract
    SS2's "every setup failure still emits a completion record" guarantee -- rather than being
    treated as "could not tell", which is the only safe reading of a body it cannot verify as
    either live or expired."""
    client = FakeS3Client()
    client.put_object(Bucket="bucket", Key="dev-open187/mi/_lock", Body=b"not valid json")

    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    with pytest.raises(cc.LockUnavailable):
        lock.acquire("mi")


def test_lock_leftover_etag_not_reused_across_a_second_failed_acquire():
    """Second pm-review round's finding: an etag alone is not bound to which key it was
    acquired for -- release("fl") must not reuse "mi"'s leftover etag against "fl"'s key.

    Third round's finding, on the first fix attempt: clearing _key/_etag unconditionally at
    the top of every acquire() call over-corrected this into a NEW bug -- a failed second
    acquire would wipe out a still-valid, still-held first lock, leaving it unreleasable (and
    therefore alive for its full TTL) even though this process legitimately still holds it.
    The correct fix needs no clearing at all: _key/_etag are only ever written by a
    SUCCESSFUL put_object, so a failed acquire("fl") already leaves "mi"'s state exactly as
    it was, and it's release()'s own key-match check that prevents the cross-key reuse."""
    client = FakeS3Client()
    other_holder = cc.SourceLock(client, "bucket", "dev-open187", holder="run-other")
    assert other_holder.acquire("fl") is True  # someone else already holds "fl" live

    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    assert lock.acquire("mi") is True
    mi_body_before = client.objects["dev-open187/mi/_lock"]

    assert lock.acquire("fl") is False  # "fl" is live-held by someone else -- refused

    fl_body_before = client.objects["dev-open187/fl/_lock"]
    lock.release("fl")  # must be a no-op: this instance never actually held "fl"
    assert client.objects["dev-open187/fl/_lock"] == fl_body_before

    # THE regression: "mi" must still be releasable -- the failed "fl" attempt must not have
    # cost this process its own, still-legitimately-held lock.
    lock.release("mi")
    mi_data = json.loads(client.objects["dev-open187/mi/_lock"])
    assert mi_data["expires_at"] < cc.time.time()


def test_lock_failed_reacquire_of_the_same_key_does_not_lose_the_original_release():
    """pm-review round 3's specific additional ask: the same-key case, not just cross-key.
    A single instance acquires "mi", then calls acquire("mi") again on itself -- since the key
    now exists (its own prior write) and hasn't expired, this second call is correctly refused
    (False). That refusal must not cost the instance its own, still-legitimately-held lock."""
    client = FakeS3Client()
    lock = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    assert lock.acquire("mi") is True

    assert lock.acquire("mi") is False  # the key it itself wrote is live, so this refuses

    lock.release("mi")
    mi_data = json.loads(client.objects["dev-open187/mi/_lock"])
    assert mi_data["expires_at"] < cc.time.time()


def test_lock_stale_owner_release_does_not_clobber_a_reclaimed_lock():
    """THE regression for pm-review's core finding, on the Python side (which was already
    correct): if A's lock expires, B reclaims it, and A then releases using the ETag captured
    at A's OWN acquisition -- never a fresh read -- A's conditional write must fail harmlessly
    against B's current (different) ETag rather than overwriting B's live lock."""
    client = FakeS3Client()
    a = cc.SourceLock(client, "bucket", "dev-open187", holder="run-a")
    stale = json.dumps({"holder": "run-a", "acquired_at": 0, "expires_at": 1}).encode()
    client.put_object(Bucket="bucket", Key="dev-open187/mi/_lock", Body=stale)
    # Simulates A having acquired this exact write -- both _key and _etag, matching what a
    # real acquire() sets, so this actually exercises the etag-mismatch conditional-write path
    # rather than short-circuiting on release()'s separate key-match check.
    a._key = "dev-open187/mi/_lock"
    a._etag = client.etags["dev-open187/mi/_lock"]

    b = cc.SourceLock(client, "bucket", "dev-open187", holder="run-b")
    assert b.acquire("mi") is True  # B reclaims the expired lock for real
    b_body_before = client.objects["dev-open187/mi/_lock"]

    a.release("mi")  # A releases using the etag it originally held, not a fresh read

    assert client.objects["dev-open187/mi/_lock"] == b_body_before


# --- OPEN-203: the import lock, as a second independent SourceLock instance ----------------
#
# There is no separate "ImportLock" class -- SourceLock is already generic (it just needs a
# distinct key string), and OPEN-190's future loader is expected to hold a scrape lock and an
# import lock in the SAME process at once (mirroring what run-scrape.sh already does). The
# pattern that makes that safe is simply: use a SEPARATE instance per lock, never one instance
# for both. Proven directly here rather than left implicit.


def test_lock_scrape_and_import_locks_coexist_as_separate_instances():
    client = FakeS3Client()
    scrape_lock = cc.SourceLock(client, "bucket", "dev-open201", holder="run-a")
    import_lock = cc.SourceLock(client, "bucket", "dev-open201", holder="run-a")

    assert scrape_lock.acquire("mi") is True
    assert import_lock.acquire("mi_2025-2026-import") is True

    # Acquiring the import lock must not have disturbed the scrape lock's own tracked state --
    # each instance's _key/_etag are its own, never shared globals like the bash equivalent
    # (which is exactly why OPEN-203 gave that side its own separate variable pair).
    scrape_lock.release("mi")
    import_lock.release("mi_2025-2026-import")

    scrape_data = json.loads(client.objects["dev-open201/mi/_lock"])
    import_data = json.loads(client.objects["dev-open201/mi_2025-2026-import/_lock"])
    assert scrape_data["expires_at"] < cc.time.time()
    assert import_data["expires_at"] < cc.time.time()


# --- SourceLock integrated into main() -----------------------------------------------------


def test_main_refuses_when_another_run_holds_the_lock(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=3))
    client = FakeS3Client()
    live = json.dumps({"holder": "other-run", "acquired_at": cc.time.time(),
                        "expires_at": cc.time.time() + 3600}).encode()
    client.put_object(Bucket="bucket", Key="dev-open201/ut/_lock", Body=live)

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)

    assert rc == cc.EXIT_DO_NOT_RETRY
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"
    # The source was never asked -- OPEN-187's acceptance criterion, mirroring OPEN-154's own.
    assert "os-update" not in " ".join(client.put_calls)  # nothing scraped, nothing to publish
    assert not any(k.endswith(".ts") for k in client.put_calls)


def test_main_reclaims_stale_lock_and_proceeds(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=3))
    client = FakeS3Client()
    stale = json.dumps({"holder": "dead-run", "acquired_at": 0, "expires_at": 1}).encode()
    client.put_object(Bucket="bucket", Key="dev-open201/ut/_lock", Body=stale)

    rc = cc.main(["ut", "session=2025S2"], s3_client=client)

    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"


def test_main_releases_lock_after_a_successful_run(tmp_path, monkeypatch):
    """Released, not deleted (SourceLock avoids needing s3:DeleteObject) -- so a successful
    run must leave the lock object present but already expired, immediately reclaimable."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=3))
    client = FakeS3Client()

    cc.main(["ut", "session=2025S2"], s3_client=client)

    lock_data = json.loads(client.objects["dev-open201/ut/_lock"])
    assert lock_data["expires_at"] < cc.time.time()


def test_main_releases_lock_even_when_the_run_fails(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, exit_code=1, stderr_text="boom"))
    client = FakeS3Client()

    cc.main(["mi_test"], s3_client=client)

    lock_data = json.loads(client.objects["dev-open201/mi_test/_lock"])
    assert lock_data["expires_at"] < cc.time.time()


# ── OPEN-609: a scraper's catch-up record is carried between runs ──────────────────────────────

CATCHUP_KEY = "dev-open201/ma/_cache/ma_catchup_194.json"


def _catchup_os_update(tmp_path, *, exit_code=0):
    """A stand-in for os-update that, like ma/bills.py, reads ma_catchup_194.json from --cachedir (recording what it
    found) and writes the new one, then exits `exit_code`."""
    script = tmp_path / "fake_os_update.sh"
    seen = tmp_path / "seen.txt"
    script.write_text("\n".join([
        "#!/usr/bin/env bash",
        "set -e",
        'while [ $# -gt 2 ]; do if [ "$1" = "--cachedir" ]; then CACHEDIR="$2"; fi; shift; done',
        'DATADIR="$2"',
        f'cat "$CACHEDIR/ma_catchup_194.json" > {str(seen)!r} 2>/dev/null || echo absent > {str(seen)!r}',
        'echo \'{"bills": ["H 2"]}\' > "$CACHEDIR/ma_catchup_194.json"',
        'mkdir -p "$DATADIR/bills" && echo "{}" > "$DATADIR/bills/bill_1.json"',
        f"exit {exit_code}",
    ]) + "\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script), seen


def _ma_incremental(monkeypatch, client, script):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", script)
    monkeypatch.setattr(cc, "scraper_takes_start", lambda source: True)  # as after ma's start_filter flip
    monkeypatch.setattr(cc, "scraper_has_votes", lambda source: False)
    client.objects["dev-open201/ma/ma_194th/ma_194th.ts"] = b"2026-11-09T00:00:00"
    return cc.main(["ma", "session=194th"], s3_client=client)


def test_the_catch_up_record_is_handed_to_the_scraper_and_the_new_one_kept(tmp_path, monkeypatch):
    script, seen = _catchup_os_update(tmp_path)
    client = FakeS3Client()
    client.objects[CATCHUP_KEY] = b'{"bills": ["H 1"]}'
    assert _ma_incremental(monkeypatch, client, script) == 0
    assert seen.read_text().strip() == '{"bills": ["H 1"]}'
    assert client.objects[CATCHUP_KEY].strip() == b'{"bills": ["H 2"]}'
    # saved LAST: after the watermark and after the completion marker (review 21038)
    marker = next(k for k in client.put_calls if k.endswith("/_manifest.json"))
    pending = next(k for k in client.put_calls if k.endswith("/_pending/ma_194th.ts"))  # SYNC-226: staged, published by the loader
    assert client.put_calls.index(CATCHUP_KEY) > client.put_calls.index(pending)
    assert client.put_calls.index(CATCHUP_KEY) > client.put_calls.index(marker)
    # only the lock's release comes after it
    assert [k for k in client.put_calls[client.put_calls.index(CATCHUP_KEY) + 1:]] in ([], ["dev-open201/ma/_lock"])


def test_a_record_that_cannot_be_saved_leaves_the_older_one_and_the_run_stands(tmp_path, monkeypatch, capsys):
    script, _ = _catchup_os_update(tmp_path)
    client = FakeS3Client()
    client.objects[CATCHUP_KEY] = b'{"bills": ["H 1"]}'
    real_upload = client.upload_file

    def upload_file(local_path, bucket, key):
        if key == CATCHUP_KEY:
            raise ClientError({"Error": {"Code": "500", "Message": "Internal Error"}}, "PutObject")
        real_upload(local_path, bucket, key)

    client.upload_file = upload_file
    assert _ma_incremental(monkeypatch, client, script) == 0
    assert client.objects[CATCHUP_KEY] == b'{"bills": ["H 1"]}'
    assert any(k.endswith("/_manifest.json") for k in client.put_calls)
    assert "could not save ma's catch-up record" in capsys.readouterr().err


def test_a_failed_run_does_not_keep_its_record(tmp_path, monkeypatch):
    script, _ = _catchup_os_update(tmp_path, exit_code=1)
    client = FakeS3Client()
    client.objects[CATCHUP_KEY] = b'{"bills": ["H 1"]}'
    assert _ma_incremental(monkeypatch, client, script) == 1
    assert client.objects[CATCHUP_KEY] == b'{"bills": ["H 1"]}'


def test_no_record_yet_is_a_normal_run(tmp_path, monkeypatch):
    script, seen = _catchup_os_update(tmp_path)
    client = FakeS3Client()
    assert _ma_incremental(monkeypatch, client, script) == 0
    assert seen.read_text().strip() == "absent"
    assert CATCHUP_KEY in client.objects


def test_an_unreadable_record_store_still_runs_the_scrape(tmp_path, monkeypatch, capsys):
    """The scraper then has no record and reads every bill: a full run, never a refused one."""
    script, seen = _catchup_os_update(tmp_path)
    client = FakeS3Client()
    real_list = cc.S3Memory.list
    monkeypatch.setattr(
        cc.S3Memory, "list",
        lambda self, prefix: None if prefix.endswith("/_cache/") else real_list(self, prefix),
    )
    assert _ma_incremental(monkeypatch, client, script) == 0
    assert seen.read_text().strip() == "absent"
    assert "reads every bill this run (OPEN-609)" in capsys.readouterr().err


def test_another_sources_record_is_not_fetched(tmp_path):
    client = FakeS3Client()
    client.objects["dev-open201/ut/_cache/ma_catchup_194.json"] = b"{}"
    mem = cc.S3Memory(client, "bucket", "dev-open201")
    assert mem.hydrate_cache("ut", str(tmp_path), cc._catchup_glob("ut")) == []


# ── OPEN-633 (D2): DATABASE_URL from the task definition's RDS secret ──────────────────────

_RDS_SECRET = {"RDS_USERNAME": "load@user", "RDS_PASSWORD": "p:w/d@%x",
               "RDS_HOST": "db.example.internal", "RDS_PORT": "5432", "RDS_DBNAME": "open states"}
# Written out by hand (not built by the code under test): each reserved character percent-encoded.
_RDS_SECRET_URL = "postgresql://load%40user:p%3Aw%2Fd%40%25x@db.example.internal:5432/open%20states"


def test_rds_task_secret_builds_an_encoded_database_url_when_none_is_passed():
    env = dict(_RDS_SECRET)
    assert cc.apply_rds_task_secret(env) is True
    assert env["DATABASE_URL"] == _RDS_SECRET_URL


def test_a_passed_database_url_wins_so_adding_the_secret_alone_changes_nothing():
    """pm-review: the task definition gaining the secret must not switch running archives over by itself; the switch
    is ddp-sync no longer passing DATABASE_URL (rds_from_task_secret)."""
    env = dict(_RDS_SECRET, DATABASE_URL="postgresql://passed-by-launcher/db")
    assert cc.apply_rds_task_secret(env) is False
    assert env["DATABASE_URL"] == "postgresql://passed-by-launcher/db"


def test_without_the_rds_task_secret_nothing_is_set():
    env = {"RDS_HOST": "h"}
    assert cc.apply_rds_task_secret(env) is False
    assert "DATABASE_URL" not in env


@pytest.mark.parametrize("missing", ["RDS_USERNAME", "RDS_PASSWORD", "RDS_HOST", "RDS_PORT", "RDS_DBNAME"])
def test_a_half_configured_secret_refuses_and_never_shows_the_password(missing):
    env = {k: v for k, v in _RDS_SECRET.items() if k != missing}
    with pytest.raises(ValueError) as exc:
        cc.apply_rds_task_secret(env)
    assert missing in str(exc.value)
    assert _RDS_SECRET["RDS_PASSWORD"] not in str(exc.value)
    assert "DATABASE_URL" not in env


# ---- OPEN-887: the start-of-task connection probe ------------------------------------------------------------

def _manifest_with_probe(tmp_path, urls):
    """The real manifest with Utah's probe_urls replaced (None = the field left out)."""
    import re
    text = open(cc.REPO_ROOT / "jurisdictions.yaml").read()
    start, end = text.index("\nut:\n"), text.index("\naz:\n")
    block = re.sub(r"\n    probe_urls: .*", "", text[start:end])
    if urls is not None:
        block = block.replace("\n  scrape:\n", "\n  scrape:\n    probe_urls: [" + ", ".join(urls) + "]\n", 1)
    path = tmp_path / "jurisdictions.yaml"
    path.write_text(text[:start] + block + text[end:])
    return str(path)


def _fake_network(monkeypatch, *, address="203.0.113.7", fail_hosts=(), lookup_error=None, dns_fail_hosts=()):
    """Fake the address lookup and the socket; returns the list of (host, port) the probe tried to connect to."""
    calls = []

    class _Resp:
        def __enter__(self): return self
        def __exit__(self, *a): return False
        def read(self, n): return address.encode()

    def urlopen(url, timeout=None):
        if lookup_error:
            raise lookup_error
        return _Resp()

    class _Sock:
        def close(self): pass

    def create_connection(addr, timeout=None):
        calls.append(addr)
        if addr[0] in fail_hosts:
            raise TimeoutError("timed out")
        return _Sock()

    def getaddrinfo(host, port, **kw):
        if host in dns_fail_hosts:
            raise cc.socket.gaierror(-2, "Name or service not known")
        return [(2, 1, 6, "", ("198.51.100.5", 0)), (2, 1, 6, "", ("198.51.100.6", 0)), (2, 1, 6, "", ("198.51.100.5", 0))]

    monkeypatch.setattr(cc.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(cc.socket, "create_connection", create_connection)
    monkeypatch.setattr(cc.socket, "getaddrinfo", getaddrinfo)
    return calls


def test_probe_prints_one_line_with_address_and_each_connect_result(tmp_path, monkeypatch, capsys):
    calls = _fake_network(monkeypatch)
    path = _manifest_with_probe(tmp_path, ["https://a.example.gov", "http://b.example.gov"])
    _REAL_PROBE("ut", manifest_path=path)
    err = capsys.readouterr().err.strip().splitlines()
    assert len(err) == 1, err
    assert err[0].startswith("PROBE ut: egress address 203.0.113.7; connect: a.example.gov:443 ok ")
    assert "; b.example.gov:80 ok " in err[0]
    # the first tests (one per host), then the second test (the other port) per host
    assert calls == [("a.example.gov", 443), ("b.example.gov", 80), ("a.example.gov", 80), ("b.example.gov", 443)]


def test_probe_prints_the_dns_answer_and_the_second_test_on_the_same_line(tmp_path, monkeypatch, capsys):
    """OPEN-968: the DNS answer (distinct addresses, in order) and the other-port connect come after the first tests."""
    _fake_network(monkeypatch)
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov"]))
    err = capsys.readouterr().err.strip().splitlines()
    assert len(err) == 1, err
    assert "; dns: a.example.gov -> 198.51.100.5, 198.51.100.6 (" in err[0]  # the repeated address appears once
    assert "; second test: a.example.gov:80 ok " in err[0]
    assert err[0].index("connect: a.example.gov:443") < err[0].index("; dns: ") < err[0].index("; second test: ")


def test_probe_second_test_failure_and_dns_failure_are_named_and_never_raise(tmp_path, monkeypatch, capsys):
    """A drop on port 80 only, and a name that does not resolve, each print a line; the first test still ran."""
    class _Sock:
        def close(self): pass

    calls = _fake_network(monkeypatch, dns_fail_hosts=("a.example.gov",))
    first = cc.socket.create_connection

    def drop_port_80(addr, timeout=None):
        if addr[1] == 80:
            raise TimeoutError("timed out")
        return first(addr, timeout=timeout)

    monkeypatch.setattr(cc.socket, "create_connection", drop_port_80)
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov"]))
    line = capsys.readouterr().err
    assert "connect: a.example.gov:443 ok " in line
    assert "; dns: a.example.gov FAILED gaierror after " in line
    assert "; second test: a.example.gov:80 FAILED TimeoutError after " in line


def test_probe_does_not_wait_for_a_resolver_that_never_answers(tmp_path, monkeypatch, capsys):
    """OPEN-968 (pm-review): a lookup that never returns is cut off at the second-test wait and named; the probe line
    still prints and the collection can start."""
    import threading as _t
    release = _t.Event()
    _fake_network(monkeypatch)
    monkeypatch.setattr(cc.socket, "getaddrinfo", lambda *a, **k: release.wait(30))
    monkeypatch.setattr(cc, "PROBE_SECOND_TIMEOUT_S", 0.2)
    started = cc.time.monotonic()
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov"]))
    elapsed = cc.time.monotonic() - started
    release.set()
    line = capsys.readouterr().err
    assert elapsed < 5, elapsed
    assert "; dns: a.example.gov FAILED no answer after " in line and "; second test: a.example.gov:80 ok " in line


def test_probe_second_test_uses_a_shorter_wait_and_an_http_host_gets_port_443(tmp_path, monkeypatch, capsys):
    waits = []
    _fake_network(monkeypatch)
    inner = cc.socket.create_connection

    def spy(addr, timeout=None):
        waits.append((addr[1], timeout))
        return inner(addr, timeout=timeout)

    monkeypatch.setattr(cc.socket, "create_connection", spy)
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["http://b.example.gov"]))
    assert waits == [(80, cc.PROBE_TIMEOUT_S), (443, cc.PROBE_SECOND_TIMEOUT_S)]
    assert cc.PROBE_SECOND_TIMEOUT_S < cc.PROBE_TIMEOUT_S


def test_probe_names_a_failed_connect_and_does_not_raise(tmp_path, monkeypatch, capsys):
    _fake_network(monkeypatch, fail_hosts=("a.example.gov",))
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov", "https://b.example.gov"]))
    line = capsys.readouterr().err
    assert "a.example.gov:443 FAILED TimeoutError after " in line
    assert "b.example.gov:443 ok " in line  # the second host is still tested after the first failed


def test_probe_still_tests_the_connection_when_the_address_lookup_fails(tmp_path, monkeypatch, capsys):
    import urllib.error
    calls = _fake_network(monkeypatch, lookup_error=urllib.error.URLError("no route"))
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov"]))
    line = capsys.readouterr().err
    assert "egress address unknown (URLError)" in line and "a.example.gov:443 ok" in line
    assert calls == [("a.example.gov", 443), ("a.example.gov", 80)]


def test_probe_with_no_probe_urls_prints_the_address_and_says_so(tmp_path, monkeypatch, capsys):
    calls = _fake_network(monkeypatch)
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, None))
    assert "egress address 203.0.113.7; connect: no probe_urls in the manifest" in capsys.readouterr().err
    assert calls == []


def test_probe_with_an_unreadable_manifest_says_so_and_does_not_raise(tmp_path, monkeypatch, capsys):
    _fake_network(monkeypatch)
    bad = tmp_path / "jurisdictions.yaml"
    bad.write_text("ut: {not: valid}")
    _REAL_PROBE("ut", manifest_path=str(bad))
    assert capsys.readouterr().err.startswith("PROBE ut: not run (RuntimeError")


def test_collect_runs_the_probe_before_the_scraper_starts(tmp_path, monkeypatch, capsys):
    order = []
    monkeypatch.setattr(cc, "log_connection_probe", lambda source, manifest_path=None: order.append(("probe", source)))
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    real_popen = cc.subprocess.Popen

    def popen(*a, **kw):
        order.append(("scraper", a[0][0]))
        return real_popen(*a, **kw)

    monkeypatch.setattr(cc.subprocess, "Popen", popen)
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    cc.main(["ut", "session=2025"], s3_client=FakeS3Client())
    assert order[0] == ("probe", "ut") and order[1][0] == "scraper", order


def test_scraper_image_line_has_both_commits(tmp_path, capsys):
    a, b = tmp_path / "s", tmp_path / "c"
    a.write_text("a" * 40 + "\n")
    b.write_text("b" * 40 + "\n")
    cc.log_scraper_image((("scrapers", str(a)), ("core", str(b))))
    assert capsys.readouterr().err == f"scraper image: scrapers={'a' * 40} core={'b' * 40}\n"


def test_scraper_image_line_says_unknown_for_a_missing_or_empty_file(tmp_path, capsys):
    empty = tmp_path / "c"
    empty.write_text("\n")
    cc.log_scraper_image((("scrapers", str(tmp_path / "nope")), ("core", str(empty))))
    assert capsys.readouterr().err == "scraper image: scrapers=unknown core=unknown\n"


def test_scraper_image_line_treats_each_file_on_its_own(tmp_path, capsys):
    good = tmp_path / "good"
    good.write_text("c" * 40 + "\n")
    cc.log_scraper_image((("scrapers", str(tmp_path / "nope")), ("core", str(good))))
    cc.log_scraper_image((("scrapers", str(good)), ("core", str(tmp_path))))  # a directory: reading it raises
    assert capsys.readouterr().err == (f"scraper image: scrapers=unknown core={'c' * 40}\n"
                                       f"scraper image: scrapers={'c' * 40} core=unknown\n")


def test_scraper_image_line_is_written_once_before_the_scraper_starts(tmp_path, monkeypatch, capsys):
    order = []
    monkeypatch.setattr(cc, "log_scraper_image", lambda *a, **k: order.append("image"))
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    real_popen = cc.subprocess.Popen

    def popen(*a, **kw):
        order.append("scraper")
        return real_popen(*a, **kw)

    monkeypatch.setattr(cc.subprocess, "Popen", popen)
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    cc.main(["ut", "session=2025"], s3_client=FakeS3Client())
    assert order[0] == "image" and order.count("image") == 1 and order[1] == "scraper", order


def test_a_failing_probe_cannot_fail_the_run(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cc, "log_connection_probe", _REAL_PROBE)
    monkeypatch.setattr(cc, "_manifest_scrape_entry", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom")))
    monkeypatch.setattr(cc, "scraper_takes_start", lambda *a, **k: True)
    monkeypatch.setattr(cc, "scraper_has_votes", lambda *a, **k: False)
    monkeypatch.setattr(cc, "scraper_start_margin_days", lambda *a, **k: cc.DEFAULT_START_MARGIN_DAYS)
    _fake_network(monkeypatch)
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path))
    rc = cc.main(["ut", "session=2025"], s3_client=FakeS3Client())
    assert rc == 0
    assert "PROBE ut: not run (RuntimeError: boom)" in capsys.readouterr().err


def test_every_manifest_state_has_probe_urls_and_oklahoma_and_massachusetts_name_their_hosts():
    from validate_jurisdictions import load_and_validate
    manifest, problems = load_and_validate(str(cc.REPO_ROOT / "jurisdictions.yaml"))
    assert problems == []
    assert [c for c, e in manifest.items() if not e["scrape"].get("probe_urls")] == []
    assert manifest["ok"]["scrape"]["probe_urls"] == ["https://webapps.oklegislature.gov"]
    assert manifest["ma"]["scrape"]["probe_urls"] == ["https://malegislature.gov"]


def test_a_stderr_that_cannot_be_written_does_not_stop_the_probe(tmp_path, monkeypatch):
    _fake_network(monkeypatch)

    class _BrokenStderr:
        def write(self, text): raise OSError("stderr closed")
        def flush(self): raise OSError("stderr closed")

    monkeypatch.setattr(cc.sys, "stderr", _BrokenStderr())
    _REAL_PROBE("ut", manifest_path=_manifest_with_probe(tmp_path, ["https://a.example.gov"]))  # must not raise


# ---- OPEN-1467: the central lookback margin ----------------------------------------------------------------

def _ts_file(tmp_path, stamp="2026-08-28T00:00:00"):
    path = tmp_path / "x.ts"
    path.write_text(stamp)
    return str(path)


def test_start_arg_subtracts_the_default_margin_after_the_one_hour_overlap(tmp_path):
    # watermark 08-28 00:00 -> minus 1 h -> minus 7 days
    assert cc._incremental_start_arg(_ts_file(tmp_path)) == "start=2026-08-20T23:00:00"
    assert cc.DEFAULT_START_MARGIN_DAYS == 7


def test_start_arg_uses_the_margin_it_is_given(tmp_path):
    assert cc._incremental_start_arg(_ts_file(tmp_path), 14) == "start=2026-08-13T23:00:00"
    assert cc._incremental_start_arg(_ts_file(tmp_path), 1) == "start=2026-08-26T23:00:00"


def test_start_arg_without_a_watermark_is_none_so_the_run_stays_full(tmp_path):
    assert cc._incremental_start_arg(str(tmp_path / "absent.ts")) is None
    assert cc._incremental_start_arg(_ts_file(tmp_path, "not a time")) is None


@pytest.mark.parametrize("bad", [0, -3, True, "7", 7.5, None, 61, 10**9])
def test_start_arg_with_an_invalid_margin_uses_the_default_never_zero(tmp_path, bad, capsys):
    assert cc._incremental_start_arg(_ts_file(tmp_path), bad) == "start=2026-08-20T23:00:00"
    assert "using 7" in capsys.readouterr().err


def _manifest_with(tmp_path, **scrape_extra):
    import yaml
    with open(cc.REPO_ROOT / "jurisdictions.yaml") as fh:
        data = yaml.safe_load(fh)
    data["ut"]["scrape"].update(scrape_extra)
    path = tmp_path / "m.yaml"
    path.write_text(yaml.safe_dump(data))
    return str(path)


def test_margin_reader_gives_the_default_when_the_manifest_has_no_key():
    assert cc.scraper_start_margin_days("ut") == 7
    assert cc.scraper_start_margin_days("fl") == 7
    assert cc.scraper_start_margin_days("usa") == 7   # usa reads the "us" entry
    assert cc.scraper_start_margin_days("zz") == 7    # a source with no entry


def test_margin_reader_gives_a_states_own_override(tmp_path):
    path = _manifest_with(tmp_path, start_margin_days=14)
    assert cc.scraper_start_margin_days("ut", manifest_path=path) == 14
    assert cc.scraper_start_margin_days("fl", manifest_path=path) == 7  # other states keep the default


def test_margin_reader_never_trusts_a_bad_value_the_validator_would_have_refused():
    # the reader is handed an entry the validator did not see (an old manifest with a newer key's typo)
    from unittest import mock
    for bad in (0, -1, True, "7", 61, None):
        with mock.patch.object(cc, "_manifest_scrape_entry", return_value={"start_margin_days": bad}):
            assert cc.scraper_start_margin_days("ut") == 7, bad


def test_main_hands_the_scraper_the_margin_in_start(tmp_path, monkeypatch, capsys):
    """The value the scraper sees is what its skip compares against: watermark - 1 h - margin."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    real = cc.scraper_start_margin_days
    monkeypatch.setattr(cc, "scraper_start_margin_days",
                        lambda source: real(source, manifest_path=_manifest_with(tmp_path, start_margin_days=3)))
    client = FakeS3Client()
    client.objects["dev-open201/ut/ut_2025S2/ut_2025S2.ts"] = b"2026-08-28T00:00:00"

    assert cc.main(["ut", "session=2025S2"], s3_client=client) == 0
    assert "start=2026-08-24T23:00:00" in argv_file.read_text().splitlines()


def test_main_first_run_has_no_start_whatever_the_margin(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    assert cc.main(["ut", "session=2025S2"], s3_client=FakeS3Client()) == 0
    assert not any(a.startswith("start=") for a in argv_file.read_text().splitlines())


def test_a_bill_before_the_old_cutoff_but_inside_the_margin_is_read_by_the_scrapers_rule(tmp_path):
    """The scrapers (fl, va, ut, az, wa, ok, wy, ak) skip a bill whose own last action is before `start` (scrapers/fl/bills.py
    process_item `last_action < start`, va `latest <= start_dt`, ...). Florida's 12-04 bills were listed after the 12-06 02:00
    run: against that run's old cutoff they were skipped on every later run; against the margin's cutoff they are read."""
    import datetime

    def skipped(last_action, start_arg):
        return last_action < datetime.datetime.strptime(start_arg.split("=")[1], "%Y-%m-%dT%H:%M:%S")

    bill_last_action = datetime.datetime(2026, 12, 4)
    assert skipped(bill_last_action, "start=2026-12-06T01:00:44")  # the old cutoff (watermark - 1 h): skipped
    assert not skipped(bill_last_action, cc._incremental_start_arg(_ts_file(tmp_path, "2026-12-06T02:00:44")))
    # just outside the margin is still skipped (the margin is a bound, not "read everything")
    assert skipped(datetime.datetime(2026, 11, 28), cc._incremental_start_arg(_ts_file(tmp_path, "2026-12-06T02:00:44")))


def _start_filter_sources():
    import yaml
    with open(cc.REPO_ROOT / "jurisdictions.yaml") as fh:
        data = yaml.safe_load(fh)
    # mi refuses to start without its last-action baseline and a fresh WAF cookie (tested elsewhere); its start= comes from the same line
    return sorted(e["scraper_module"] for e in data.values() if e["scrape"]["start_filter"] and e["scraper_module"] != "mi")


@pytest.mark.parametrize("source", _start_filter_sources())
def test_every_start_filter_state_gets_the_margin_in_the_start_its_scraper_compares(source, tmp_path, monkeypatch, capsys):
    """Each start_filter state's scraper takes its cutoff only from the start= it is handed, so the argument is where the
    margin must show: watermark 08-28 00:00 -> 08-20 23:00 for a state on the default."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=1, argv_file=argv_file))
    client = FakeS3Client()
    key = f"{source}_2026"
    client.objects[f"dev-open201/{source}/{key}/{key}.ts"] = b"2026-08-28T00:00:00"
    cc.main([source, "session=2026"], s3_client=client)
    assert "start=2026-08-20T23:00:00" in argv_file.read_text().splitlines()


def test_wyoming_probes_the_bill_list_service_host_as_well_as_the_site():
    """OPEN-1657: the scraper reads lsoservice.wyoleg.gov (the bill list and every bill), so a failed run's PROBE line must
    show that host, not only wyoleg.gov. Both are bare origins (the validator checks the shape)."""
    from validate_jurisdictions import load_and_validate
    manifest, problems = load_and_validate(str(cc.REPO_ROOT / "jurisdictions.yaml"))
    assert problems == []
    assert manifest["wy"]["scrape"]["probe_urls"] == ["https://wyoleg.gov", "https://lsoservice.wyoleg.gov"]


# ── SYNC-275: a long `bill_no=` list must not make the key too long for a file name or an S3 key ───────────────────

# ---- SYNC-275 golden table: IDENTICAL in ddp-open-states (test_cloud_collector.py) and ddp-sync
# (tests/test_sync_275_loader_lock_key_long_bill_no.py). A key is `<source>` + the command's `key=value` words as the
# collector receives them. The short rows are what origin/main produced before SYNC-275, byte for byte (resume records
# and the S3 memory of runs in flight use them); the long rows are the new folded form. Change both files together.
_MI_254 = (
    "HB4001,HB4002,HB4003,HB4004,HB4007,HB4010,HB4011,HB4012,HB4013,HB4014,HB4017,HB4018,"
    "HB4023,HB4024,HB4025,HB4026,HB4027,HB4028,HB4029,HB4032,HB4033,HB4034,HB4039,HB4042,"
    "HB4044,HB4045,HB4046,HB4047,HB4048,HB4052,HB4053,HB4060,HB4062,HB4063,HB4064,HB4065,"
    "HB4066,HB4071,HB4072,HB4073,HB4076,HB4077,HB4078,HB4079,HB4080,HB4081,HB4089,HB4090,"
    "HB4098,HB4099,HB4100,HB4101,HB4103,HB4104,HB4105,HB4107,HB4108,HB4113,HB4114,HB4115,"
    "HB4116,HB4118,HB4122,HB4124,HB4125,HB4126,HB4127,HB4128,HB4129,HB4135,HB4136,HB4141,"
    "HB4145,HB4147,HB4149,HB4150,HB4151,HB4153,HB4154,HB4156,HB4157,HB4158,HB4159,HB4160,"
    "HB4161,HB4162,HB4170,HB4178,HB4179,HB4180,HB4181,HB4182,HB4183,HB4184,HB4185,HB4186,"
    "HB4187,HB4189,HB4192,HB4195,HB4201,HB4203,HB4207,HB4208,HB4214,HB4218,HB4219,HB4220,"
    "HB4221,HB4222,HB4223,HB4225,HB4226,HB4229,HB4230,HB4233,HB4234,HB4235,HB4238,HB4239,"
    "HB4240,HB4241,HB4242,HB4245,HB4246,HB4255,HB4256,HB4257,HB4258,HB4259,HB4260,HB4261,"
    "HB4262,HB4263,HB4265,HB4267,HB4276,HB4277,HB4279,HB4282,HB4283,HB4284,HB4285,HB4287,"
    "HB4288,HB4301,HB4302,HB4303,HB4306,HB4307,HB4309,HB4314,HB4315,HB4328,HB4338,HB4339,"
    "HB4340,HB4341,HB4342,HB4343,HB4344,HB4345,HB4346,HB4347,HB4349,HB4350,HB4351,HB4352,"
    "HB4353,HB4354,HB4355,HB4356,HB4358,HB4359,HB4361,HB4362,HB4367,HB4369,HB4375,HB4376,"
    "HB4380,HB4390,HB4391,HB4392,HB4394,HB4395,HB4396,HB4397,HB4398,HB4401,HB4402,HB4403,"
    "HB4408,HB4412,HB4413,HB4414,HB4415,HB4417,HB4418,HB4419,HB4420,HB4421,HB4422,HB4426,"
    "HB4427,HB4434,HB4445,HB4464,HB4466,HB4467,HB4468,HB4469,HB4470,HB4471,HB4481,HB4482,"
    "HB4483,HB4484,HB4486,HB4492,HB4493,HB4506,HB4509,HB4515,HB4517,HB4518,HB4522,HB4523,"
    "HB4524,HB4530,HB4539,HB4540,HB4543,HB4549,HB4551,HB4556,HB4557,HB4572,HB4576,HB4577,"
    "HB4578,HB4579,HB4580,HB4582,HB4583,HB4584,HB4591,HB4593,HB4594,HB4595,HB4596,HB4598,"
    "HB4599,HB4602"
)
_BILLS = _MI_254.split(",")


def _bills(n):
    return ",".join(_BILLS[:n])


_MI = "session=2025-2026 bill_no="
GOLDEN_KEYS = [
    ("fl", "session=2026", "fl_2026"),
    ("ut", "session=2025S2", "ut_2025S2"),
    ("wa", "", "wa"),
    ("usa", "session=119 chamber=lower", "usa_119_lower"),
    ("usa", "chamber=upper session=119", "usa_119_upper"),
    ("ak", "session=34 bill_no=SB21", "ak_34_SB21"),
    ("mi", _MI + "HB4001", "mi_2025-2026_HB4001"),
    ("mi", _MI + "HB4001,HB4002", "mi_2025-2026_HB4001,HB4002"),
    ("mi", "session=2025-2026 bill_no=HB4001,SB21 start=2026-01-01", "mi_2025-2026_HB4001,SB21_2026-01-01"),
    ("mi", _MI + _bills(30), "mi_2025-2026_" + _bills(30)),  # 222 characters: unchanged
    ("mi", _MI + _bills(32), "mi_2025-2026_HB4001-HB4060-n32-88fed4399400"),
    ("mi", _MI + _bills(64), "mi_2025-2026_HB4001-HB4124-n64-2e323305d54e"),
    ("mi", _MI + _MI_254, "mi_2025-2026_HB4001-HB4602-n254-a356cc954e53"),
    ("mi", _MI + ",".join(reversed(_BILLS)), "mi_2025-2026_HB4602-HB4001-n254-45b1bbfdd390"),
]


def _key_of(source, arg):
    return cc.derive_scrape_key(source, cc.parse_kv_args(arg.split()))


@pytest.mark.parametrize(("source", "arg", "expected"), GOLDEN_KEYS)
def test_sync275_golden_keys(source, arg, expected):
    assert _key_of(source, arg) == expected


@pytest.mark.parametrize("n", [1, 30, 64, 254])
def test_sync275_every_file_and_s3_name_built_from_the_key_fits(tmp_path, n):
    key = _key_of("mi", _MI + _bills(n))
    # file names the run writes or downloads: `<key>.ts|.count|.imported`, `.ts.pending|.current`, `.fetch.<pid>`
    longest = f"{key}.ts.pending.fetch.1234567"
    assert len(longest.encode()) < 255
    (tmp_path / f"{key}.imported").write_text("x")  # a real file system agrees
    mem = cc.S3Memory(FakeS3Client(), "bucket", "a-realistic-memory-prefix-of-about-forty")
    assert len(mem.key("mi", key, f"{key}.imported").encode()) < 1024
    assert len(mem.pending_watermark_key("a-realistic-work-prefix/for-the-pending-files", "mi", "mi-0123456789ab", key)
               .encode()) < 1024


def test_sync275_a_254_bill_key_is_about_forty_characters_and_readable():
    key = _key_of("mi", _MI + _MI_254)
    assert key == "mi_2025-2026_HB4001-HB4602-n254-a356cc954e53" and len(key) < 50


def test_sync275_the_hash_is_the_sha256_of_the_exact_value():
    import hashlib
    digest = hashlib.sha256(_MI_254.encode("utf-8")).hexdigest()[:12]
    assert _key_of("mi", _MI + _MI_254).endswith(f"-n254-{digest}")
    assert cc.fold_bill_no(_MI_254).endswith(digest)


def test_sync275_a_different_list_or_order_is_a_different_key():
    assert _key_of("mi", _MI + _bills(253)) != _key_of("mi", _MI + _bills(254))
    assert _key_of("mi", _MI + ",".join(reversed(_BILLS))) != _key_of("mi", _MI + _MI_254)


def test_sync275_the_key_is_the_same_in_another_process_with_another_hash_seed():
    import subprocess
    code = ("import sys; sys.path.insert(0, %r); import cloud_collector as cc; "
            "print(cc.derive_scrape_key('mi', {'session': '2025-2026', 'bill_no': sys.argv[1]}))"
            % os.path.dirname(os.path.abspath(__file__)))
    outs = {subprocess.run([sys.executable, "-c", code, _MI_254], capture_output=True, text=True,
                           env={**os.environ, "PYTHONHASHSEED": seed}).stdout.strip() for seed in ("0", "1", "random")}
    assert outs == {"mi_2025-2026_HB4001-HB4602-n254-a356cc954e53"}


def test_sync275_the_threshold_is_exact_230_stays_231_folds():
    def key_with_length(n):
        # one-bill-id items of 6 characters plus commas; pad the last id to hit the exact key length
        base = "mi_2025-2026_"
        value = ",".join(["HB4001"] * ((n - len(base)) // 7))
        value += "X" * (n - len(base) - len(value))
        return value, base + value
    value, plain = key_with_length(230)
    assert len(plain) == 230 and cc.derive_scrape_key("mi", {"session": "2025-2026", "bill_no": value}) == plain
    value, plain = key_with_length(231)
    folded = cc.derive_scrape_key("mi", {"session": "2025-2026", "bill_no": value})
    assert len(plain) == 231 and folded != plain and len(folded) < 60


def test_sync275_only_bill_no_is_folded():
    long_other = "x" * 400
    assert cc.derive_scrape_key("mi", {"session": "2025-2026", "chamber": long_other}) == "mi_2025-2026_" + long_other
    # a long list next to another parameter: the other parameter's value stays as it is, in the same (sorted) place
    key = cc.derive_scrape_key("mi", {"session": "2025-2026", "bill_no": _MI_254, "chamber": "lower"})
    assert key == "mi_2025-2026_HB4001-HB4602-n254-a356cc954e53_lower"


def test_sync275_the_loader_uses_the_same_function():
    import cloud_loader
    assert cloud_loader.derive_scrape_key is cc.derive_scrape_key


def test_sync275_a_254_bill_collection_runs_and_every_name_it_writes_fits(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open201")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_UPDATE", _fake_os_update(tmp_path, bill_files=2, argv_file=argv_file))
    client = FakeS3Client()
    client.objects["dev-open201/mi/_cache/mi_last_actions_2025-2026.json"] = b"[]"
    client.objects["dev-open201/mi/_cache/mi_waf_cookies.json"] = _fresh_mi_cookie_body()
    rc = cc.main(["mi", "session=2025-2026", "bill_no=" + _MI_254], s3_client=client)
    assert rc == 0, capsys.readouterr().err
    assert client.put_calls and all(len(k.encode()) < 1024 for k in client.put_calls)
    assert all(len(k.rsplit("/", 1)[-1].encode()) < 255 for k in client.put_calls)
    assert any("mi_2025-2026_HB4001-HB4602-n254-a356cc954e53.ts" in k for k in client.put_calls)
    assert "bill_no=" + _MI_254 in argv_file.read_text().splitlines()  # the scraper still gets the whole list


def test_sync275_the_limit_counts_bytes_not_characters():
    # 120 two-byte characters in the list: 13 + 120 = 133 characters but 253 bytes -> folded
    value = "\u00e9" * 120
    assert cc.derive_scrape_key("mi", {"session": "2025-2026", "bill_no": value}).startswith("mi_2025-2026_")
    assert len(cc.derive_scrape_key("mi", {"session": "2025-2026", "bill_no": value})) < 80
