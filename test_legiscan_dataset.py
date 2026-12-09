"""OPEN-1421: the LegiScan weekly dataset fetch (legiscan_dataset.py) and its place in cloud_collector.main().

No test reaches legiscan.com: the HTTP layer is a fake (`FakeHttp`), the key is a dummy, S3 is the in-memory fake from
test_cloud_collector.
"""
import base64
import io
import json
import os
import sys
import tarfile
import zipfile

import pytest

sys.path.insert(0, os.path.dirname(__file__))
import cloud_collector as cc
import legiscan_dataset as ld
from test_cloud_collector import FakeS3Client, _fake_os_update  # noqa: F401  (autouse probe fixture is imported below)
from test_cloud_collector import _no_real_network_probe  # noqa: F401

DUMMY_KEY = "DUMMYAPIKEY0000000000000000000001"
ACCESS_KEY = "DUMMYACCESSKEY00000000000000002"
PREFIX = "dev-test"


def _zip_bytes(name="IL/2025-2026_104th_General_Assembly/bill/HB0001.json", body="{}"):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr(name, body)
    return buf.getvalue()


def _list_payload(hash_="hash-A", **over):
    entry = {"session_id": 2176, "year_start": 2025, "year_end": 2026, "special": 0, "dataset_hash": hash_,
             "dataset_date": "2026-12-06", "access_key": ACCESS_KEY}
    entry.update(over)
    return {"status": "OK", "datasetlist": [
        {"session_id": 1900, "year_start": 2023, "year_end": 2024, "special": 0, "dataset_hash": "old",
         "dataset_date": "2024-12-01", "access_key": "OLDKEY"},
        entry,
    ]}


class FakeHttp:
    """Answers by `op`. A value is (status, body-bytes) or a callable returning one, or an exception to raise."""

    def __init__(self, answers):
        self.answers = answers
        self.requests = []  # (op, params, headers)

    def __call__(self, url, headers, timeout):
        from urllib.parse import parse_qs, urlsplit
        params = {k: v[0] for k, v in parse_qs(urlsplit(url).query).items()}
        self.requests.append((params["op"], params, dict(headers)))
        answer = self.answers[params["op"]]
        if isinstance(answer, Exception):
            raise answer
        return answer() if callable(answer) else answer

    @property
    def ops(self):
        return [r[0] for r in self.requests]


def _json(payload, status=200):
    return status, json.dumps(payload).encode()


def _dataset_answer(raw=None):
    raw = _zip_bytes() if raw is None else raw
    return _json({"status": "OK", "dataset": {"zip": base64.b64encode(raw).decode()}})


def _memory(client=None):
    client = client or FakeS3Client()
    return cc.S3Memory(client, "bucket", PREFIX), client


def _fetch(tmp_path, http, memory=None, environ=None):
    memory = memory or _memory()[0]
    env = {ld.KEY_ENV: DUMMY_KEY} if environ is None else environ
    return ld.fetch_dataset("il", memory, "il", str(tmp_path), env, http_get=http)


def _everything_this_run_produced(tmp_path, client, result, capsys=None):
    """All text a run could leak into: the report, the error, every object name and body in the bucket, every file name
    and file body written to the work dir (the zip itself is the dataset, so it is checked as bytes too)."""
    parts = [result.error or "", *result.notes, *ld.report_lines("il", result)]
    parts += list(client.objects) + [v.decode("latin-1") for v in client.objects.values()]
    for name in os.listdir(tmp_path):
        parts.append(name)
        with open(tmp_path / name, "rb") as f:
            parts.append(f.read().decode("latin-1"))
    return "\n".join(parts)


# -- the happy path and the hash skip -----------------------------------------------------------------------------------

def test_first_fetch_lists_then_downloads_and_keeps_zip_then_hash(tmp_path):
    memory, client = _memory()
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    result = _fetch(tmp_path, http, memory)
    assert (result.status, result.calls, result.dataset_date) == ("downloaded", 2, "2026-12-06")
    assert http.ops == ["getDatasetList", "getDataset"]
    assert http.requests[0][1]["state"] == "IL"
    assert http.requests[1][1]["id"] == "2176" and http.requests[1][1]["access_key"] == ACCESS_KEY
    assert zipfile.is_zipfile(result.zip_path)
    # zip first, hash after: a hash is only ever kept for a zip that is there
    assert client.put_calls == [f"{PREFIX}/il/_cache/{ld.ZIP_NAME}", f"{PREFIX}/il/_cache/{ld.STATE_NAME}"]
    assert json.loads(client.objects[f"{PREFIX}/il/_cache/{ld.STATE_NAME}"]) == {
        "dataset_hash": "hash-A", "dataset_date": "2026-12-06", "session_id": 2176}


def test_same_hash_skips_the_download_and_reads_the_kept_zip_back(tmp_path):
    memory, client = _memory()
    _fetch(tmp_path, FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()}), memory)
    second_dir = tmp_path / "second"
    second_dir.mkdir()
    http = FakeHttp({"getDatasetList": _json(_list_payload())})  # a getDataset would be a KeyError
    result = _fetch(second_dir, http, memory)
    assert (result.status, result.calls) == ("unchanged", 1)
    assert http.ops == ["getDatasetList"]
    assert zipfile.is_zipfile(result.zip_path)  # a fresh task has no disk: it came back from the bucket


def test_changed_hash_downloads_again(tmp_path):
    memory, client = _memory()
    _fetch(tmp_path, FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()}), memory)
    http = FakeHttp({"getDatasetList": _json(_list_payload("hash-B")), "getDataset": _dataset_answer()})
    result = _fetch(tmp_path, http, memory)
    assert (result.status, result.calls) == ("downloaded", 2)
    assert json.loads(client.objects[f"{PREFIX}/il/_cache/{ld.STATE_NAME}"])["dataset_hash"] == "hash-B"


def test_same_hash_but_kept_zip_missing_downloads_it_again(tmp_path):
    memory, client = _memory()
    _fetch(tmp_path, FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()}), memory)
    del client.objects[f"{PREFIX}/il/_cache/{ld.ZIP_NAME}"]
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    result = _fetch(tmp_path, http, memory)
    assert (result.status, result.calls) == ("downloaded", 2)
    assert any("downloaded again" in n for n in result.notes)


def test_the_current_dataset_is_the_latest_regular_session(tmp_path):
    payload = _list_payload()
    payload["datasetlist"].append({"session_id": 9999, "year_end": 2026, "special": 1, "dataset_hash": "special",
                                   "access_key": "SPECIALKEY"})
    http = FakeHttp({"getDatasetList": _json(payload), "getDataset": _dataset_answer()})
    _fetch(tmp_path, http)
    assert http.requests[1][1]["id"] == "2176"


def test_client_names_itself_and_never_the_default_python_name(tmp_path):
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    _fetch(tmp_path, http)
    for _, _, headers in http.requests:
        assert headers["User-Agent"] == "DDP-open-states-legiscan/1.0 (Digital Democracy Project)"


# -- failures: a plain error, nothing leaked ----------------------------------------------------------------------------

@pytest.mark.parametrize("answers,expect", [
    ({"getDatasetList": (403, b"<html>blocked</html>")}, "HTTP 403 to getDatasetList"),
    ({"getDatasetList": (500, b"")}, "HTTP 500 to getDatasetList"),
    ({"getDatasetList": (200, b"<html>not json</html>")}, "was not JSON"),
    ({"getDatasetList": _json({"status": "ERROR", "alert": {"message": "Invalid API key " + DUMMY_KEY}})},
     "did not say status OK"),
    ({"getDatasetList": _json({"status": "OK", "datasetlist": []})}, "no usable regular-session dataset"),
    ({"getDatasetList": _json(_list_payload()), "getDataset": (403, b"")}, "HTTP 403 to getDataset"),
    ({"getDatasetList": _json(_list_payload()), "getDataset": (200, b"not json")}, "was not JSON"),
    ({"getDatasetList": _json(_list_payload()), "getDataset": _json({"status": "OK", "dataset": {}})}, "had no zip"),
    ({"getDatasetList": _json(_list_payload()), "getDataset": _json({"status": "OK", "dataset": {"zip": "!!!"}})},
     "not valid base64"),
    ({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer(b"this is not a zip")}, "not a zip file"),
])
def test_a_bad_answer_ends_the_fetch_with_a_clear_error_and_leaks_nothing(tmp_path, answers, expect):
    memory, client = _memory()
    result = _fetch(tmp_path, FakeHttp(answers), memory)
    assert result.status == "failed" and result.zip_path is None
    assert expect in result.error
    text = _everything_this_run_produced(tmp_path, client, result)
    assert DUMMY_KEY not in text and ACCESS_KEY not in text
    assert client.put_calls == []  # a failed fetch keeps nothing


def test_a_network_error_names_only_the_exception_class(tmp_path):
    boom = ld.LegiScanFetchError("could not reach LegiScan (URLError)")
    result = _fetch(tmp_path, FakeHttp({"getDatasetList": boom}))
    assert result.status == "failed" and "URLError" in result.error
    # and the real layer, with urlopen failing on a URL that holds the key:
    import urllib.error
    import urllib.request
    real = ld._OPENER.open

    def failing(request, timeout=None):
        raise urllib.error.URLError(f"cannot reach {request.full_url}")

    ld._OPENER.open = failing
    try:
        with pytest.raises(ld.LegiScanFetchError) as excinfo:
            ld.urllib_get(f"{ld.API_URL}?key={DUMMY_KEY}&op=x", {}, 5)
    finally:
        ld._OPENER.open = real
    assert DUMMY_KEY not in str(excinfo.value) and excinfo.value.__cause__ is None
    assert excinfo.value.__suppress_context__


def test_an_http_error_from_the_real_layer_is_a_status_not_an_exception(tmp_path, monkeypatch):
    import urllib.error
    import urllib.request

    def refusing(request, timeout=None):
        raise urllib.error.HTTPError(request.full_url, 403, "Forbidden", {}, None)

    monkeypatch.setattr(ld._OPENER, "open", refusing)
    assert ld.urllib_get(f"{ld.API_URL}?key={DUMMY_KEY}", {}, 5) == (403, b"")


def test_a_redirect_is_never_followed(monkeypatch):
    """A real local server answers 302 to a second address; the second address must never be asked."""
    import http.server
    import threading
    asked = []

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            asked.append(self.path)
            if self.path.startswith("/first"):
                self.send_response(302)
                self.send_header("Location", f"http://127.0.0.1:{self.server.server_port}/second?key=x")
                self.end_headers()
            else:
                self.send_response(200)
                self.end_headers()
                self.wfile.write(b"{}")

        def log_message(self, *a):
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        status, _ = ld.urllib_get(f"http://127.0.0.1:{server.server_port}/first?key={DUMMY_KEY}", {}, 5)
    finally:
        server.shutdown()
    assert status == 302 and len(asked) == 1 and asked[0].startswith("/first")


def test_an_unexpected_exception_is_reported_by_class_only(tmp_path):
    def raises():
        raise RuntimeError(f"surprise carrying {DUMMY_KEY} and {ACCESS_KEY}")

    result = _fetch(tmp_path, FakeHttp({"getDatasetList": raises}))
    assert result.status == "failed" and result.error == "unexpected RuntimeError during the fetch"


def test_a_missing_key_is_a_failure_with_no_request(tmp_path):
    http = FakeHttp({})
    result = _fetch(tmp_path, http, environ={})
    assert result.status == "failed" and result.calls == 0 and http.requests == []
    assert "LEGISCAN_API_KEY is not set" in result.error


def test_a_third_call_is_refused_by_the_client_itself():
    http = FakeHttp({"getDatasetList": _json({"status": "OK"})})
    client = ld._Client(DUMMY_KEY, http)
    client.call("getDatasetList", 5)
    client.call("getDatasetList", 5)
    with pytest.raises(ld.LegiScanFetchError, match="calls-per-run limit"):
        client.call("getDatasetList", 5)
    assert len(http.requests) == 2


def test_never_more_than_two_calls_on_any_path(tmp_path):
    for answers in ({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()},
                    {"getDatasetList": _json(_list_payload()), "getDataset": (403, b"")}):
        http = FakeHttp(answers)
        assert _fetch(tmp_path, http).calls <= ld.MAX_CALLS and len(http.requests) <= ld.MAX_CALLS


def test_a_bucket_failure_keeps_the_local_zip_and_says_so(tmp_path):
    class NoStore(FakeS3Client):
        def upload_file(self, *a):
            raise RuntimeError(f"S3 said no {DUMMY_KEY}")

    memory = cc.S3Memory(NoStore(), "bucket", PREFIX)
    result = _fetch(tmp_path, FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()}), memory)
    assert result.status == "downloaded" and zipfile.is_zipfile(result.zip_path)
    assert any("RuntimeError" in n and DUMMY_KEY not in n for n in result.notes)


def test_nothing_secret_reaches_any_output_on_the_good_path(tmp_path):
    memory, client = _memory()
    result = _fetch(tmp_path, FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()}), memory)
    text = _everything_this_run_produced(tmp_path, client, result)
    assert DUMMY_KEY not in text and ACCESS_KEY not in text


def test_the_report_says_the_date_and_the_calls():
    ok = ld.FetchResult("downloaded", 2, "/x.zip", "2026-12-06")
    assert ld.report_lines("il", ok) == ["LegiScan named votes (il): downloaded, dataset dated 2026-12-06; 2 calls made"]
    skipped = ld.FetchResult("unchanged", 1, "/x.zip", "2026-12-06")
    assert "1 call made" in ld.report_lines("il", skipped)[0]
    failed = ld.FetchResult("failed", 1, error="LegiScan answered HTTP 403 to getDatasetList")
    assert "HTTP 403" in ld.report_lines("il", failed)[0] and "WITHOUT voter names" in ld.report_lines("il", failed)[0]
    assert ld._clean_date("2026-12-06; DROP") is None  # only a date-shaped value is ever printed


# -- inside cloud_collector.main() ---------------------------------------------------------------------------------------

def _il_manifest(tmp_path, source="legiscan"):
    text = open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")).read()
    assert "    named_votes_source: legiscan" in text
    if source != "legiscan":
        text = text.replace("    named_votes_source: legiscan", f"    named_votes_source: {source}", 1)
    path = tmp_path / "jurisdictions.yaml"
    path.write_text(text)
    return str(path)


def _recording_scraper(tmp_path):
    """A fake os-update that records the two environment variables the scraper would see."""
    script = _fake_os_update(tmp_path, bill_files=2)
    body = open(script).read().replace(
        "set -e\n", 'set -e\nprintf "%s|%s|%s\\n" "${IL_LEGISCAN_DATASET:-}" "${LEGISCAN_API_KEY:-}" "${IL_PEOPLE_DIR:-}" > '
                    f'{str(tmp_path / "env.txt")!r}\n', 1)
    open(script, "w").write(body)
    return script


def _people_checkout(tmp_path, folders=("legislature", "retired")):
    root = tmp_path / "people-checkout"
    for folder in folders:
        (root / "data" / "il" / folder).mkdir(parents=True, exist_ok=True)
    return str(root)


def _run_il(tmp_path, monkeypatch, capsys, http, manifest, client=None, key=DUMMY_KEY, people="ok"):
    # OPEN-1457: no test reaches GitHub; the people download is a stand-in unless the test says it fails
    def fake_people(code, staging, opener=None):
        if people == "fail":
            raise ConnectionResetError("github down")
        return _people_checkout(tmp_path)

    monkeypatch.setattr(cc, "download_named_votes_people", fake_people)
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", PREFIX)
    monkeypatch.setenv("OS_UPDATE", _recording_scraper(tmp_path))
    if key:
        monkeypatch.setenv(ld.KEY_ENV, key)
    else:
        monkeypatch.delenv(ld.KEY_ENV, raising=False)
    real = cc._manifest_code_and_entry
    monkeypatch.setattr(cc, "_manifest_code_and_entry", lambda s, manifest_path=None: real(s, manifest_path=manifest))
    monkeypatch.setattr(ld, "urllib_get", http)
    client = client or FakeS3Client()
    rc = cc.main(["il"], s3_client=client)
    captured = capsys.readouterr()
    record = json.loads(captured.out.strip().splitlines()[-1])
    env_seen = (tmp_path / "env.txt").read_text().strip() if (tmp_path / "env.txt").exists() else None
    return rc, record, captured.err, env_seen, client


def test_main_fetches_before_the_scrape_and_hands_the_zip_path_not_the_key(tmp_path, monkeypatch, capsys):
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    rc, record, err, env_seen, client = _run_il(tmp_path, monkeypatch, capsys, http, _il_manifest(tmp_path))
    assert rc == 0 and record["status"] == "ok"
    path, key, people_dir = env_seen.split("|")
    assert path.endswith(ld.ZIP_NAME) and key == ""
    assert people_dir.endswith("people-checkout")  # OPEN-1457: the reader gets the checkout with the dataset  # the scraper gets the path, never the API key
    assert "LegiScan named votes (il): downloaded, dataset dated 2026-12-06; 2 calls made" in err
    assert DUMMY_KEY not in err and ACCESS_KEY not in err
    assert not any(DUMMY_KEY in k or ACCESS_KEY in k for k in client.objects)


@pytest.mark.parametrize("answers", [
    {"getDatasetList": (403, b"blocked")},
    {"getDatasetList": (200, b"<html>")},
    {"getDatasetList": _json(_list_payload()), "getDataset": (403, b"")},
])
def test_main_scrape_proceeds_without_names_when_the_fetch_fails(tmp_path, monkeypatch, capsys, answers):
    rc, record, err, env_seen, client = _run_il(tmp_path, monkeypatch, capsys, FakeHttp(answers), _il_manifest(tmp_path))
    assert rc == 0 and record["status"] == "ok" and record["found"] == 2  # the scrape ran and published
    assert env_seen == "||"  # no dataset path: counts only
    assert "scraping WITHOUT voter names" in err and DUMMY_KEY not in err
    assert any(k.endswith("_manifest.json") for k in client.put_calls)


def test_main_a_people_download_failure_runs_counts_only_with_one_line_and_no_legiscan_call(tmp_path, monkeypatch, capsys):
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    rc, record, err, env_seen, client = _run_il(tmp_path, monkeypatch, capsys, http, _il_manifest(tmp_path), people="fail")
    assert rc == 0 and record["status"] == "ok" and record["found"] == 2
    assert env_seen == "||"  # neither variable: never a dataset without the checkout
    lines = [ln for ln in err.splitlines() if "people files could not be fetched" in ln]
    assert len(lines) == 1 and "ConnectionResetError" in lines[0] and "github down" not in err
    assert http.requests == [] and DUMMY_KEY not in err


@pytest.mark.parametrize("people,answers", [
    ("fail", {}),
    ("ok", {"getDatasetList": (403, b"blocked")}),
])
def test_stale_named_vote_variables_in_the_task_environment_never_reach_a_counts_only_scrape(
        tmp_path, monkeypatch, capsys, people, answers):
    monkeypatch.setenv("IL_LEGISCAN_DATASET", "/stale/dataset.zip")
    monkeypatch.setenv("IL_PEOPLE_DIR", "/stale/people")
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, FakeHttp(answers), _il_manifest(tmp_path),
                                           people=people)
    assert rc == 0 and env_seen == "||"


def _people_tarball(folders):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tar:
        for folder in folders:
            info = tarfile.TarInfo(f"people-main/data/il/{folder}/a.yml")
            info.size = 8
            tar.addfile(info, io.BytesIO(b"name: A\n"))
    return buf.getvalue()


class _Opener:
    def __init__(self, payload):
        self.payload, self.urls = payload, []

    def __call__(self, url, timeout=None):
        self.urls.append(url)
        resp = io.BytesIO(self.payload)
        resp.__enter__ = lambda: resp
        resp.__exit__ = lambda *a: False
        return resp


def test_the_people_download_reads_legislature_and_retired_and_names_the_public_tarball(tmp_path, monkeypatch):
    monkeypatch.delenv("PEOPLE_REPO", raising=False)
    monkeypatch.delenv("PEOPLE_REF", raising=False)
    opener = _Opener(_people_tarball(["legislature", "retired"]))
    root = cc.download_named_votes_people("il", str(tmp_path), opener)
    assert os.path.isfile(os.path.join(root, "data", "il", "retired", "a.yml"))
    assert os.path.isfile(os.path.join(root, "data", "il", "legislature", "a.yml"))
    assert opener.urls == ["https://codeload.github.com/Digital-Democracy-Project/people/tar.gz/refs/heads/main"]


def test_the_people_download_without_retired_is_a_failure_not_a_half_directory(tmp_path):
    with pytest.raises(FileNotFoundError):
        cc.download_named_votes_people("il", str(tmp_path), _Opener(_people_tarball(["legislature"])))


def test_the_people_download_feeds_the_real_reader_directory_shape(tmp_path):
    """The directory handed over is the one OPEN-1420's reader walks: <root>/data/il/{legislature,retired}."""
    root = cc.download_named_votes_people("il", str(tmp_path), _Opener(_people_tarball(["legislature", "retired"])))
    for folder in ("legislature", "retired"):
        assert os.path.isdir(os.path.join(root, "data", "il", folder))


def test_main_scrape_proceeds_without_names_when_the_key_is_missing(tmp_path, monkeypatch, capsys):
    http = FakeHttp({})
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, http, _il_manifest(tmp_path), key=None)
    assert rc == 0 and env_seen == "||" and http.requests == []
    assert "LEGISCAN_API_KEY is not set" in err


def test_main_a_state_without_the_manifest_key_makes_no_request_and_keeps_its_key_out_of_nothing(
        tmp_path, monkeypatch, capsys):
    http = FakeHttp({})
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, http, _il_manifest(tmp_path, source="null"))
    assert rc == 0 and http.requests == [] and "LegiScan" not in err
    assert env_seen.split("|")[0] == ""


def test_main_no_scraper_of_a_state_that_does_not_fetch_is_handed_the_key(tmp_path, monkeypatch, capsys):
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, FakeHttp({}), _il_manifest(tmp_path, source="null"))
    assert rc == 0 and env_seen == "||"  # the key is in the task's environment (DUMMY_KEY), the scraper does not see it


def test_main_a_report_that_raises_never_fails_the_scrape(tmp_path, monkeypatch, capsys):
    def bad_report(code, result):
        raise RuntimeError(f"report bug {DUMMY_KEY}")

    monkeypatch.setattr(ld, "report_lines", bad_report)
    http = FakeHttp({"getDatasetList": _json(_list_payload()), "getDataset": _dataset_answer()})
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, http, _il_manifest(tmp_path))
    assert rc == 0 and record["status"] == "ok" and env_seen == "||"  # no half-set dataset variable
    assert "unexpected RuntimeError" in err and DUMMY_KEY not in err


def test_main_a_fetch_that_raises_anyway_never_fails_the_scrape(tmp_path, monkeypatch, capsys):
    def explode(*a, **k):
        raise RuntimeError(f"bug carrying {DUMMY_KEY}")

    monkeypatch.setattr(ld, "fetch_dataset", explode)
    rc, record, err, env_seen, _ = _run_il(tmp_path, monkeypatch, capsys, FakeHttp({}), _il_manifest(tmp_path))
    assert rc == 0 and record["status"] == "ok" and env_seen == "||"
    assert "unexpected RuntimeError" in err and DUMMY_KEY not in err


def test_the_real_manifest_names_legiscan_for_illinois_only():
    import yaml
    with open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")) as f:
        data = yaml.safe_load(f)
    assert {c: e["votes"].get("named_votes_source") for c, e in data.items() if e["votes"].get("named_votes_source")} == {
        "il": "legiscan"}
    assert cc.named_votes_source("il") == ("il", "legiscan")
    assert cc.named_votes_source("md") == ("md", None)
    assert cc.named_votes_source("zz") == ("zz", None)


def test_the_dockerfile_copies_the_module_the_collector_imports():
    text = open(os.path.join(os.path.dirname(__file__), "Dockerfile")).read()
    assert "legiscan_dataset.py" in text.split("COPY cloud_collector.py", 1)[1].splitlines()[0]
