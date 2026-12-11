"""
Tests for OPEN-1307: `--browser-cookies-ua` (verify-jurisdiction) and its launcher option (probe-on-fargate): the browser presents the
User-Agent the cookie file records (_meta.user_agent), only when asked for. The cookie file is a FAKE one (made-up values in a temp dir):
no Chromium starts and no site is asked.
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


vj = _load("verify_jurisdiction_1307", "verify-jurisdiction")
pof = _load("probe_on_fargate_1307", "probe-on-fargate")

HOST = "www.kslegislature.gov"
HOME = f"https://{HOST}/"
UA = "Mozilla/5.0 (Macintosh) Chrome/999 FAKE-MINTING-UA"


def write_cookie_file(tmp_path, meta=None, expires=4_000_000_000):
    data = {"cf_clearance": {"value": "FAKE-VALUE-1", "expires": expires}}
    if meta is not None:
        data["_meta"] = meta
    path = tmp_path / "ks_waf_cookies.json"
    path.write_text(json.dumps(data))
    return str(path)


def _fake_playwright(seen):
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
            pass

    class PW:
        chromium = types.SimpleNamespace(launch=lambda args=None: Browser())

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    fake_sync = types.ModuleType("playwright.sync_api")
    fake_sync.sync_playwright = lambda: PW()
    return patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": fake_sync})


def test_the_opener_creates_the_context_with_exactly_the_given_user_agent_and_nothing_else():
    seen = {}
    with _fake_playwright(seen):
        with vj.playwright_page_opener([{"name": "n", "value": "v", "url": HOME}], user_agent=UA):
            pass
        assert seen["context_kw"] == {"user_agent": UA}  # no other option: no header, locale, viewport or stealth setting
        for none in (None, ""):
            seen.clear()
            with vj.playwright_page_opener([], user_agent=none):
                pass
            assert seen["context_kw"] == {}
        seen.clear()
        with vj.playwright_page_opener([]):  # the default call is unchanged
            pass
        assert seen["context_kw"] == {}


def _gate_d(tmp_path, cookie_file, ua_flag):
    class Scraper:
        def __init__(self, juris, datadir, strict_validation=False):
            self.scrape = lambda session=None: iter([])

        def do_scrape(self, **kwargs):
            return {}

    juris = type("J", (), {"scrapers": {"bills": Scraper}, "url": HOME})()
    summary, calls = {}, []

    class Opener:
        def __init__(self, cookies=None, **kw):
            calls.append(kw)

        def __enter__(self):
            return lambda url, timeout_ms=None: {"status": 200, "final_url": url, "title": "Kansas Legislature", "html": "<html>ok</html>", "text": "ok"}

        def __exit__(self, *a):
            return False

    with patch.object(vj, "playwright_page_opener", Opener), patch.object(vj, "BROWSER_PAGE_GAP_SECONDS", 0):
        vj.run_gate_d(juris, "ks", "2025", 1, str(tmp_path), browser_pages_urls=[HOME], browser_summary=summary,
                      browser_cookie_file=cookie_file, **({"browser_cookies_ua": True} if ua_flag else {}))
    return summary, calls


def test_with_the_flag_gate_d_presents_the_files_user_agent_and_the_report_says_so(tmp_path):
    summary, calls = _gate_d(tmp_path, write_cookie_file(tmp_path, {"user_agent": UA}), ua_flag=True)
    assert calls == [{"user_agent": UA}] and summary["loads"] == 1
    assert summary["cookies"]["user_agent_presented"] is True
    text = "\n".join(vj.browser_report_lines(summary))
    assert f"presented to the browser: {UA}" in text and "FAKE-VALUE" not in text and "FAKE-VALUE" not in json.dumps(summary)


def test_without_the_flag_the_user_agent_is_not_presented_even_if_the_file_records_one(tmp_path):
    summary, calls = _gate_d(tmp_path, write_cookie_file(tmp_path, {"user_agent": UA}), ua_flag=False)
    assert calls == [{}] and summary["cookies"]["user_agent_presented"] is False
    text = "\n".join(vj.browser_report_lines(summary))
    assert "recorded in the file, not presented" in text and UA not in text


def test_a_file_with_no_or_empty_user_agent_runs_as_before_and_the_report_says_not_presented(tmp_path):
    for meta in (None, {}, {"user_agent": ""}, {"user_agent": 7}):
        summary, calls = _gate_d(tmp_path, write_cookie_file(tmp_path, meta), ua_flag=True)
        assert calls == [{}] and summary["loads"] == 1 and summary["stopped"] is None, meta  # the page is still loaded, own UA
        assert summary["cookies"]["user_agent_presented"] is False
        assert "the file records none" in "\n".join(vj.browser_report_lines(summary)), meta


def test_no_usable_cookie_still_loads_no_page_and_presents_nothing(tmp_path):
    expired = write_cookie_file(tmp_path, {"user_agent": UA}, expires=1)
    for cookie_file in ("", str(tmp_path / "absent.json"), expired):
        summary, calls = _gate_d(tmp_path, cookie_file, ua_flag=True)
        assert calls == [] and summary["loads"] == 0 and "no page was loaded" in summary["stopped"], cookie_file
        assert summary["cookies"]["user_agent_presented"] is False
        assert "user_agent" not in summary["cookies"]


def test_the_task_refuses_the_flag_without_browser_cookies():
    with pytest.raises(SystemExit):
        vj.main(["ks", "--fargate", "--browser-pages", HOME, "--browser-cookies-ua"])
    with pytest.raises(SystemExit):
        vj.main(["ks", "--fargate", "--browser-cookies-ua"])


def test_the_launcher_refuses_the_flag_without_browser_cookies_and_passes_it_only_when_asked_for():
    base = ["ks", "--fargate", "--sample-bills", "10", "--max-objects", "200", "--browser-pages", HOME]
    assert pof.task_command("ks", 10, 200, browser_pages=[HOME], browser_cookies=True) == base + ["--browser-cookies"]
    assert pof.task_command("ks", 10, 200, browser_pages=[HOME], browser_cookies=True, browser_cookies_ua=True) == base + ["--browser-cookies", "--browser-cookies-ua"]
    assert pof.task_command("ks", 10, 200, browser_pages=[HOME], browser_cookies_ua=True) == base  # rides on --browser-cookies only
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        with pytest.raises(SystemExit):
            pof.main(["ks", "--dry-run", "--browser-pages", HOME, "--browser-cookies-ua"])
        assert pof.main(["ks", "--dry-run", "--browser-pages", HOME, "--browser-cookies", "--browser-cookies-ua"]) == 0


def test_the_launch_chain_carries_the_flag_into_the_task_command():
    seen = {}

    class Ecs:
        def run_task(self, **kw):
            seen["command"] = kw["overrides"]["containerOverrides"][0]["command"]
            return {"tasks": [{"taskArn": "arn/abc", "taskDefinitionArn": "td:1"}]}

    pof.launch_one(Ecs(), "ks", "r", "p", 10, 200, browser_pages=[HOME], browser_cookies=True, browser_cookies_ua=True)
    assert seen["command"][-2:] == ["--browser-cookies", "--browser-cookies-ua"]
    pof.launch_all(Ecs(), ["ks"], "20261205", "p", 10, 200, 1, 0, browser_pages=[HOME], browser_cookies=True, browser_cookies_ua=True)
    assert seen["command"][-2:] == ["--browser-cookies", "--browser-cookies-ua"]
    pof.launch_all(Ecs(), ["ks"], "20261205", "p", 10, 200, 1, 0, browser_pages=[HOME], browser_cookies=True)
    assert seen["command"][-1] == "--browser-cookies"


def test_main_hands_the_flag_to_gate_d():
    """Source-level guard (main() needs AWS and a manifest to run): the flag is passed on to run_gate_d next to the cookie file."""
    import inspect

    assert 'doc_kwargs["browser_cookies_ua"] = args.browser_cookies_ua' in inspect.getsource(vj.main)
