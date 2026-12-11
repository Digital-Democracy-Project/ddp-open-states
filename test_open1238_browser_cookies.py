"""
Tests for OPEN-1238: `--browser-cookies` (verify-jurisdiction) and its launcher option (probe-on-fargate). The cookie file here is a FAKE one
(made-up values in a temp dir): no real cookie exists yet, no Chromium starts and no site is asked.
"""

import importlib.machinery
import importlib.util
import json
import os
import sys
import types
from unittest.mock import patch

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, file):
    loader = importlib.machinery.SourceFileLoader(name, os.path.join(_HERE, file))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    loader.exec_module(mod)
    return mod


vj = _load("verify_jurisdiction_1238", "verify-jurisdiction")
pof = _load("probe_on_fargate_1238", "probe-on-fargate")

HOST = "www.kslegislature.gov"
HOME = f"https://{HOST}/"
NOW = 1_800_000_000
UA = "Mozilla/5.0 (Macintosh) Chrome/999 FAKE"


def write_cookie_file(tmp_path, cookies=None, user_agent=UA):
    data = {"cf_clearance": {"value": "FAKE-VALUE-1", "expires": NOW + 86400}} if cookies is None else cookies
    if user_agent:
        data["_meta"] = {"user_agent": user_agent}
    path = tmp_path / "ks_waf_cookies.json"
    path.write_text(json.dumps(data))
    return str(path)


def test_a_fake_cookie_file_becomes_playwright_cookies_for_the_declared_host_only(tmp_path):
    path = write_cookie_file(tmp_path, {"cf_clearance": {"value": "FAKE-VALUE-1", "expires": NOW + 86400},
                                        "__cf_bm": {"value": "FAKE-VALUE-2", "expires": 0}})
    cookies, ua, summary = vj.load_browser_cookies(path, {HOST}, now=NOW)
    assert ua == UA and summary["user_agent_recorded"] is True and summary["error"] is None
    assert [(c["name"], c["value"], c["url"]) for c in cookies] == [("cf_clearance", "FAKE-VALUE-1", HOME), ("__cf_bm", "FAKE-VALUE-2", HOME)]
    assert cookies[0]["expires"] == NOW + 86400 and "expires" not in cookies[1]  # a session cookie keeps no expiry
    assert summary["loaded"] == ["cf_clearance", "__cf_bm"] and summary["hosts"] == [HOST]
    assert "FAKE-VALUE" not in json.dumps(summary)  # names and counts only, never a value


def test_an_expired_missing_or_broken_file_gives_no_cookies_and_a_reason(tmp_path):
    expired = write_cookie_file(tmp_path, {"cf_clearance": {"value": "FAKE", "expires": NOW - 5}})
    cookies, _ua, summary = vj.load_browser_cookies(expired, {HOST}, now=NOW)
    assert cookies == [] and summary["expired"] == ["cf_clearance"] and "no unexpired cookie" in summary["error"]
    cookies, _ua, summary = vj.load_browser_cookies(str(tmp_path / "absent.json"), {HOST}, now=NOW)
    assert cookies == [] and "could not be read" in summary["error"]
    bad = tmp_path / "bad.json"
    bad.write_text("[1, 2]")
    assert vj.load_browser_cookies(str(bad), {HOST}, now=NOW)[0] == []


def test_no_recorded_user_agent_is_reported_not_invented(tmp_path):
    _cookies, ua, summary = vj.load_browser_cookies(write_cookie_file(tmp_path, user_agent=None), {HOST}, now=NOW)
    assert ua is None and summary["user_agent_recorded"] is False


class FakeMemory:
    def __init__(self, files):
        self.files, self.asked = files, []

    def hydrate_cache(self, source, cache_dir, glob):
        self.asked.append((source, glob))
        os.makedirs(cache_dir, exist_ok=True)
        for name, text in self.files.items():
            if name == glob:
                with open(os.path.join(cache_dir, name), "w") as f:
                    f.write(text)
        return [n for n in self.files if n == glob]


def test_the_cookie_file_is_read_from_this_runs_own_prefix_and_state(tmp_path):
    mem = FakeMemory({"ks_waf_cookies.json": "{}"})
    path, reason = vj.hydrate_browser_cookie_file("ks", "bucket", "dev-probe-ks-20261204", str(tmp_path), memory_factory=lambda: mem)
    assert reason is None and path == str(tmp_path / "ks_waf_cookies.json") and mem.asked == [("ks", "ks_waf_cookies.json")]
    other = FakeMemory({"mi_waf_cookies.json": "{}"})  # another state's file is never picked up
    path, reason = vj.hydrate_browser_cookie_file("ks", "bucket", "dev-probe-ks-20261204", str(tmp_path / "x"), memory_factory=lambda: other)
    assert path is None and reason == "no published cookie file at dev-probe-ks-20261204/ks/_cache/ks_waf_cookies.json"

    def boom():
        raise RuntimeError("secret detail")

    path, reason = vj.hydrate_browser_cookie_file("ks", "bucket", "p", str(tmp_path / "y"), memory_factory=boom)
    assert path is None and reason == "the memory store could not be read (RuntimeError)"  # the type only


def test_the_browser_context_gets_the_cookies_and_keeps_its_own_user_agent(tmp_path):
    seen = {}

    class Ctx:
        def add_cookies(self, cookies):
            seen["cookies"] = cookies

        def new_page(self):
            return types.SimpleNamespace(url="", goto=None, on=lambda *a: None, main_frame=None)

    class Browser:
        def new_context(self, **kw):
            seen["context_kw"] = kw
            return Ctx()

        def close(self):
            seen["closed"] = True

    class PW:
        chromium = types.SimpleNamespace(launch=lambda args=None: Browser())

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    fake_sync = types.ModuleType("playwright.sync_api")
    fake_sync.sync_playwright = lambda: PW()
    cookies, ua, _ = vj.load_browser_cookies(write_cookie_file(tmp_path), {HOST}, now=NOW)
    with patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": fake_sync}):
        with vj.playwright_page_opener(cookies):
            pass
        assert seen["context_kw"] == {} and seen["cookies"] == cookies and seen["closed"] is True  # no user_agent set (OPEN-1206 stealth rule)
        seen.clear()
        with vj.playwright_page_opener():  # without --browser-cookies: the plain launch is unchanged
            pass
        assert seen["context_kw"] == {} and "cookies" not in seen


def test_the_report_names_cookies_but_never_values(tmp_path):
    _c, _ua, summary = vj.load_browser_cookies(write_cookie_file(tmp_path), {HOST}, now=NOW)
    lines = vj.browser_report_lines({"loads": 0, "requested": 1, "saved": [], "pages": [], "stopped": None, "allowed_hosts": {HOST: "declared site"},
                                     "cookies": summary})
    text = "\n".join(lines)
    assert "cookies loaded for www.kslegislature.gov: cf_clearance" in text and "not presented" in text
    assert "FAKE-VALUE" not in text and UA not in text


def test_option_rules_and_the_launcher_passes_the_flag_only_when_asked_for():
    with pytest.raises(SystemExit):
        vj.main(["ks", "--fargate", "--browser-cookies"])  # needs --browser-pages
    base = ["ks", "--fargate", "--sample-bills", "10", "--max-objects", "200"]
    assert pof.task_command("ks", 10, 200, browser_pages=[HOME]) == base + ["--browser-pages", HOME]
    assert pof.task_command("ks", 10, 200, browser_pages=[HOME], browser_cookies=True) == base + ["--browser-pages", HOME, "--browser-cookies"]
    assert pof.task_command("ks", 10, 200, browser_cookies=True) == base  # the flag rides on --browser-pages only
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        with pytest.raises(SystemExit):
            pof.main(["ks", "--dry-run", "--browser-cookies"])
        assert pof.main(["ks", "--dry-run", "--browser-pages", HOME, "--browser-cookies"]) == 0


def test_a_browser_that_rejects_the_cookies_does_not_echo_them(tmp_path):
    """A Playwright error can quote the cookie it rejected; the opener turns it into a message with no value in it."""
    class Ctx:
        def add_cookies(self, cookies):
            raise ValueError(f"Invalid cookie fields: {cookies[0]['name']}={cookies[0]['value']}")

    class Browser:
        def new_context(self, **kw):
            return Ctx()

        def close(self):
            pass

    class PW:
        chromium = types.SimpleNamespace(launch=lambda args=None: Browser())

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    fake_sync = types.ModuleType("playwright.sync_api")
    fake_sync.sync_playwright = lambda: PW()
    cookies, _ua, _ = vj.load_browser_cookies(write_cookie_file(tmp_path), {HOST}, now=NOW)
    with patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": fake_sync}):
        with pytest.raises(RuntimeError) as err:
            with vj.playwright_page_opener(cookies):
                pass
    assert "FAKE-VALUE" not in str(err.value) and err.value.__cause__ is None and err.value.__suppress_context__


def test_hydration_reads_exactly_this_runs_prefix_with_the_real_s3_memory(tmp_path):
    """The real S3Memory (cloud_collector) with a fake client: the listing and the download both stay under <prefix>/ks/_cache/."""
    import cloud_collector

    calls = {"list": [], "download": []}

    class Pager:
        def paginate(self, Bucket, Prefix):
            calls["list"].append((Bucket, Prefix))
            return [{"Contents": [{"Key": f"{Prefix}ks_waf_cookies.json"}, {"Key": f"{Prefix}other.json"}]}]

    class Client:
        def get_paginator(self, name):
            return Pager()

        def download_file(self, bucket, key, dest):
            calls["download"].append((bucket, key))
            with open(dest, "w") as f:
                f.write("{}")

    path, reason = vj.hydrate_browser_cookie_file(
        "ks", "the-bucket", "dev-probe-ks-20261204", str(tmp_path),
        memory_factory=lambda: cloud_collector.S3Memory(Client(), "the-bucket", "dev-probe-ks-20261204"))
    assert reason is None and path.endswith("ks_waf_cookies.json")
    assert calls["list"] == [("the-bucket", "dev-probe-ks-20261204/ks/_cache/")]
    assert calls["download"] == [("the-bucket", "dev-probe-ks-20261204/ks/_cache/ks_waf_cookies.json")]  # not other.json, not prod/


def test_browser_cookies_is_the_one_way_past_a_fargate_safe_false_refusal():
    manifest = {"ks": {"waf": {"fargate_safe": False}}, "tx": {"waf": {"fargate_safe": True}}}
    env = {"MEMORY_BUCKET": "b", "MEMORY_PREFIX": "dev-probe-ks-20261204"}
    plain = types.SimpleNamespace(do_import=False, force_import=False, browser_cookies=False)
    with_cookies = types.SimpleNamespace(do_import=False, force_import=False, browser_cookies=True)
    with patch.object(vj, "load_and_validate", return_value=(manifest, [])):
        assert "is not probed on Fargate" in vj.fargate_refusal("ks", plain, env)
        assert vj.fargate_refusal("ks", with_cookies, env) is None
        assert vj.fargate_refusal("tx", plain, env) is None
        # the other refusals still hold with the flag
        assert "MEMORY_BUCKET" in vj.fargate_refusal("ks", with_cookies, {"MEMORY_PREFIX": "dev-probe-x"})
        assert "'prod'" in vj.fargate_refusal("ks", with_cookies, {"MEMORY_BUCKET": "b", "MEMORY_PREFIX": "prod"})


def test_the_launcher_lets_a_fargate_unsafe_state_through_only_with_browser_cookies(tmp_path):
    manifest = {"ks": {"waf": {"fargate_safe": False}}}
    with patch.object(pof, "load_and_validate", return_value=(manifest, [])), patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run")):
        assert pof.main(["ks", "--dry-run", "--browser-pages", HOME]) != 0  # refused: fargate_safe false
        assert pof.main(["ks", "--dry-run", "--browser-pages", HOME, "--browser-cookies"]) == 0


# ── Review Tickets' two follow-ups on #605 ─────────────────────────────────────────────────

def test_the_default_memory_is_built_from_this_runs_own_bucket_and_prefix(tmp_path):
    """No memory_factory given: hydrate_browser_cookie_file builds cloud_collector's S3Memory itself. It must be given THIS run's
    bucket and prefix (a probe's dev-probe-...), never a hard-coded or 'prod' one."""
    import cloud_collector

    built = {}

    class SpyMemory:
        def __init__(self, client, bucket, prefix):
            built.update(client=client, bucket=bucket, prefix=prefix)

        def hydrate_cache(self, source, cache_dir, glob):
            built["asked"] = (source, glob)
            return []

    boto3 = types.ModuleType("boto3")
    boto3.client = lambda service: ("s3-client", service)
    with patch.dict(sys.modules, {"boto3": boto3}), patch.object(cloud_collector, "S3Memory", SpyMemory):
        path, reason = vj.hydrate_browser_cookie_file("ks", "the-bucket", "dev-probe-ks-20261204", str(tmp_path))
    assert (built["bucket"], built["prefix"], built["client"]) == ("the-bucket", "dev-probe-ks-20261204", ("s3-client", "s3"))
    assert built["asked"] == ("ks", "ks_waf_cookies.json") and path is None and "dev-probe-ks-20261204/ks/_cache/" in reason


class _GateDScraper:
    """A bills scraper that yields nothing: gate D then goes straight to the browser step."""

    def __init__(self, juris, datadir, strict_validation=False):
        self.datadir = datadir
        self.scrape = lambda session=None: iter([])

    def do_scrape(self, **kwargs):
        list(self.scrape(**kwargs))
        return {}


def _gate_d_with_browser(tmp_path, cookie_file):
    juris = type("J", (), {"scrapers": {"bills": _GateDScraper}, "url": f"https://{HOST}/"})()
    summary = {}
    opened = []

    class Opener:
        def __init__(self, cookies=None):
            opened.append(cookies)

        def __enter__(self):
            return lambda url, timeout_ms=None: {"status": 200, "final_url": url, "title": "Kansas Legislature", "html": "<html>ok</html>", "text": "ok"}

        def __exit__(self, *a):
            return False

    with patch.object(vj, "playwright_page_opener", Opener), patch.object(vj, "BROWSER_PAGE_GAP_SECONDS", 0):
        vj.run_gate_d(juris, "ks", "2025", 1, str(tmp_path), browser_pages_urls=[HOME], browser_summary=summary, browser_cookie_file=cookie_file)
    return summary, opened


def test_gate_d_loads_no_page_when_the_cookie_file_is_missing_or_has_nothing_usable(tmp_path):
    """--browser-cookies asked for, and the file was not fetched (""), unreadable, or all expired: the browser is never even started."""
    expired = tmp_path / "expired.json"
    expired.write_text(json.dumps({"cf_clearance": {"value": "FAKE-VALUE-9", "expires": 1}, "_meta": {"user_agent": UA}}))
    for cookie_file in ("", str(tmp_path / "absent.json"), str(expired)):
        summary, opened = _gate_d_with_browser(tmp_path, cookie_file)
        assert opened == [], cookie_file  # the opener (the browser) was never entered
        assert summary["loads"] == 0 and summary["pages"] == [] and "--browser-cookies:" in summary["stopped"] and "no page was loaded" in summary["stopped"]
        assert "FAKE-VALUE" not in json.dumps(summary)


def test_gate_d_with_a_good_cookie_file_opens_the_browser_with_the_declared_hosts_cookies_and_loads_the_page(tmp_path):
    good = write_cookie_file(tmp_path, {"cf_clearance": {"value": "FAKE-VALUE-1", "expires": 4_000_000_000}})
    summary, opened = _gate_d_with_browser(tmp_path, good)
    assert len(opened) == 1 and [(c["name"], c["url"]) for c in opened[0]] == [("cf_clearance", HOME)]
    assert summary["loads"] == 1 and summary["stopped"] is None and summary["cookies"]["loaded"] == ["cf_clearance"]
    assert "FAKE-VALUE" not in json.dumps(summary)


def test_without_browser_cookies_gate_d_opens_the_browser_as_before(tmp_path):
    summary, opened = _gate_d_with_browser(tmp_path, None)
    assert opened == [None] and summary["loads"] == 1 and "cookies" not in summary
