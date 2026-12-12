"""
Tests for OPEN-1634: the probe's opt-in headed browser (`--browser-headed`) and the cookie NAMES / failed sub-resource count it reports.
Everything is mocked: no Chromium starts, no Xvfb runs, no site is asked. The cookie values here are FAKE.
"""

import importlib.machinery
import importlib.util
import json
import os
import subprocess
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


vj = _load("verify_jurisdiction_1634", "verify-jurisdiction")
pof = _load("probe_on_fargate_1634", "probe-on-fargate")

HOST = "www.legislature.mi.gov"
HOME = f"https://{HOST}/"


def _fake_playwright(seen, cookies=(("x-bni-fpc", "FAKE-VALUE-1"), ("x-bni-rncf", "FAKE-VALUE-2")), cookies_error=False, failed_n=2):
    handlers = {}

    class Req:
        def __init__(self, nav):
            self.nav = nav

        def is_navigation_request(self):
            return self.nav

        def all_headers(self):
            return {}

    class Resp:
        url = HOME
        status = 200
        headers = {"Content-Type": "text/html"}
        request = Req(True)
        frame = "main"

        def body(self):
            return b"<html>ok</html>"

    class Page:
        url = HOME
        main_frame = "main"

        def on(self, name, fn):
            handlers[name] = fn

        def goto(self, *a, **k):
            for _ in range(failed_n):
                handlers["requestfailed"](Req(False))  # sub-resources that failed
            handlers["requestfailed"](Req(True))  # a failed navigation is not a sub-resource
            return Resp()

        def title(self):
            return "Michigan Legislature"

        def content(self):
            return "<html>ok</html>"

        def inner_text(self, *a, **k):
            return "ok"

    class Ctx:
        def new_page(self):
            return Page()

        def cookies(self):
            if cookies_error:
                raise RuntimeError("boom")
            return [{"name": n, "value": v, "domain": HOST} for n, v in cookies]

    class Browser:
        def new_context(self, **kw):
            seen["context_kw"] = kw
            return Ctx()

        def close(self):
            seen["closed"] = True

    def launch(**kw):
        seen["launch_kw"] = kw
        return Browser()

    class PW:
        chromium = types.SimpleNamespace(launch=staticmethod(launch))

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    fake_sync = types.ModuleType("playwright.sync_api")
    fake_sync.sync_playwright = lambda: PW()
    return patch.dict(sys.modules, {"playwright": types.ModuleType("playwright"), "playwright.sync_api": fake_sync})


def test_default_launch_is_the_same_headless_one():
    seen = {}
    with _fake_playwright(seen):
        with vj.playwright_page_opener():
            pass
    assert seen["launch_kw"] == {"args": ["--headless=new"]}


def test_headed_launches_with_a_window_when_there_is_a_display(monkeypatch):
    monkeypatch.setenv("DISPLAY", ":99")
    seen = {}
    with _fake_playwright(seen):
        with vj.playwright_page_opener(headed=True):
            pass
    assert seen["launch_kw"] == {"headless": False} and seen["closed"]


def test_headed_without_a_display_is_a_recorded_refusal_not_a_launch(monkeypatch):
    monkeypatch.delenv("DISPLAY", raising=False)
    seen = {}
    with _fake_playwright(seen):
        with pytest.raises(RuntimeError, match="needs a display"):
            with vj.playwright_page_opener(headed=True):
                pass
    assert "launch_kw" not in seen


def test_the_opener_returns_cookie_names_only_and_the_failed_subresource_count():
    seen = {}
    with _fake_playwright(seen):
        with vj.playwright_page_opener() as open_page:
            got = open_page(HOME)
    assert got["cookie_names"] == ["x-bni-fpc", "x-bni-rncf"] and got["failed_requests"] == 2
    assert "FAKE-VALUE" not in repr(got)


def test_a_failing_cookie_read_does_not_cost_the_page_answer():
    seen = {}
    with _fake_playwright(seen, cookies_error=True):
        with vj.playwright_page_opener() as open_page:
            got = open_page(HOME)
    assert got["cookie_names"] is None and got["status"] == 200 and got["title"] == "Michigan Legislature"


def test_the_summary_and_report_carry_cookie_names_and_failed_count(tmp_path):
    def open_page(url, timeout_ms=None):
        return {"status": 200, "final_url": url, "title": "T", "html": "<html>ok</html>", "text": "ok",
                "cookie_names": ["x-bni-rncf", "x-bni-fpc"], "failed_requests": 3}

    summary = vj.save_browser_pages(open_page, [HOME], {HOST: "declared site"}, str(tmp_path), min_gap=0)
    entry = summary["pages"][0]
    assert entry["cookie_names"] == ["x-bni-fpc", "x-bni-rncf"] and entry["failed_requests"] == 3
    summary["headed"] = True
    text = "\n".join(vj.browser_report_lines(summary))
    assert "cookies in the browser after the load (whole browser, all pages so far): x-bni-fpc, x-bni-rncf; failed sub-resource requests: 3" in text
    assert "browser: headed (under xvfb)" in text
    assert "cookie_names" in json.dumps(summary)  # lands in result.json through the same summary


def test_no_cookies_and_unreadable_cookies_read_differently(tmp_path):
    def mk(names):
        return lambda url, timeout_ms=None: {"status": 200, "final_url": url, "title": "T", "html": "<html>ok</html>", "text": "ok",
                                             "cookie_names": names, "failed_requests": 0}

    text = "\n".join(vj.browser_report_lines(vj.save_browser_pages(mk([]), [HOME], {HOST: "x"}, str(tmp_path), min_gap=0)))
    assert "so far): none; failed sub-resource requests: 0" in text and "headed" not in text
    text = "\n".join(vj.browser_report_lines(vj.save_browser_pages(mk(None), [HOME], {HOST: "x"}, str(tmp_path / "b"), min_gap=0)))
    assert "so far): not read;" in text


def test_an_opener_that_gives_no_cookie_data_keeps_the_old_report(tmp_path):
    def open_page(url, timeout_ms=None):
        return {"status": 200, "final_url": url, "title": "T", "html": "<html>ok</html>", "text": "ok"}

    text = "\n".join(vj.browser_report_lines(vj.save_browser_pages(open_page, [HOME], {HOST: "x"}, str(tmp_path), min_gap=0)))
    assert "cookies in the browser" not in text


def test_the_report_never_prints_a_cookie_value(tmp_path):
    seen = {}
    with _fake_playwright(seen):
        with vj.playwright_page_opener() as open_page:
            summary = vj.save_browser_pages(open_page, [HOME], {HOST: "x"}, str(tmp_path), min_gap=0)
    assert "FAKE-VALUE" not in "\n".join(vj.browser_report_lines(summary)) + json.dumps(summary)


# ---- flag parsing and pass-through -----------------------------------------------------------------------------------------------------

def test_probe_on_fargate_passes_the_flag_only_when_asked_for():
    base = pof.task_command("mi", 10, 200, browser_pages=[HOME])
    assert "--browser-headed" not in base  # default command unchanged
    assert pof.task_command("mi", 10, 200, browser_pages=[HOME], browser_headed=True) == base + ["--browser-headed"]
    assert pof.task_command("mi", 10, 200, browser_headed=True) == pof.task_command("mi", 10, 200)  # rides on --browser-pages only


def test_the_flag_reaches_every_launch_layer():
    captured = {}

    class Ecs:
        def run_task(self, **kw):
            captured.setdefault("cmds", []).append(kw["overrides"]["containerOverrides"][0]["command"])
            return {"tasks": [{"taskArn": "arn/x", "taskDefinitionArn": "arn:1"}], "failures": []}

    pof.launch_one(Ecs(), "mi", "r", "p", 10, 200, browser_pages=[HOME], browser_headed=True)
    pof.launch_all(Ecs(), ["mi"], "20261212", "p", 10, 200, 1, 0, browser_pages=[HOME], browser_headed=True)
    assert all(c[-1] == "--browser-headed" for c in captured["cmds"]) and len(captured["cmds"]) == 2


def test_both_cli_parsers_refuse_the_flag_without_browser_pages(monkeypatch, capsys):
    for mod, argv in ((pof, ["probe-on-fargate", "mi", "--browser-headed", "--dry-run"]),
                      (vj, ["verify-jurisdiction", "mi", "--fargate", "--browser-headed"])):
        monkeypatch.setattr(sys, "argv", argv)
        with pytest.raises(SystemExit) as exc:
            mod.main()
        assert exc.value.code == 2
        assert "--browser-headed needs --browser-pages" in capsys.readouterr().err


def test_gate_d_passes_headed_to_the_opener_only_when_asked(tmp_path):
    juris = type("J", (), {"scrapers": {"bills": type("S", (), {"__init__": lambda self, j, d, strict_validation=False: setattr(self, "scrape", lambda session=None: iter([])),
                                                                    "do_scrape": lambda self, **k: {}})}, "url": HOME})()
    calls = []

    class Opener:
        def __init__(self, cookies=None, **kw):
            calls.append(kw)

        def __enter__(self):
            return lambda url, timeout_ms=None: {"status": 200, "final_url": url, "title": "T", "html": "<html>ok</html>", "text": "ok"}

        def __exit__(self, *a):
            return False

    for headed in (False, True):
        summary = {}
        with patch.object(vj, "playwright_page_opener", Opener), patch.object(vj, "BROWSER_PAGE_GAP_SECONDS", 0):
            vj.run_gate_d(juris, "mi", "2025", 1, str(tmp_path), browser_pages_urls=[HOME], browser_summary=summary,
                          **({"browser_headed": True} if headed else {}))
        assert bool(summary.get("headed")) is headed
    assert calls == [{}, {"headed": True}]


# ---- the entrypoint ------------------------------------------------------------------------------------------------------------------

def _run_entrypoint(tmp_path, *args):
    """docker-entrypoint.sh with stub xvfb-run and python3 that only print what they were asked to run."""
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    for name in ("xvfb-run", "python3"):
        stub = bindir / name
        stub.write_text(f'#!/bin/sh\necho "{name} $*"\n')
        stub.chmod(0o755)
    env = {"PATH": f"{bindir}:/usr/bin:/bin", "RUNNER_SCRIPT": "verify-jurisdiction"}
    return subprocess.run(["bash", os.path.join(_HERE, "docker-entrypoint.sh"), *args], env=env, capture_output=True, text=True, check=True).stdout.strip()


def test_entrypoint_runs_under_xvfb_only_with_the_flag(tmp_path):
    plain = _run_entrypoint(tmp_path, "mi", "--fargate", "--browser-pages", HOME)
    assert plain == f"python3 /app/verify-jurisdiction mi --fargate --browser-pages {HOME}"  # unchanged for every existing run
    headed = _run_entrypoint(tmp_path, "mi", "--fargate", "--browser-pages", HOME, "--browser-headed")
    assert headed == f"xvfb-run -a python3 /app/verify-jurisdiction mi --fargate --browser-pages {HOME} --browser-headed"
    assert _run_entrypoint(tmp_path) == "python3 /app/verify-jurisdiction"  # no arguments at all still works


def test_dockerfile_final_stage_installs_xvfb_and_xauth():
    text = open(os.path.join(_HERE, "Dockerfile")).read()
    final = text.split("FROM python:3.13-slim-bookworm\n")[-1]
    assert "        xvfb \\" in final and "        xauth \\" in final


def test_browser_headed_is_a_way_past_a_fargate_safe_false_refusal():
    """Michigan is fargate_safe: false; Ramon's headed-browser test is on exactly such a state (the OPEN-1238 precedent, one more flag)."""
    manifest = {"mi": {"waf": {"fargate_safe": False}}, "tx": {"waf": {"fargate_safe": True}}}
    env = {"MEMORY_BUCKET": "b", "MEMORY_PREFIX": "dev-probe-mi-20261212"}
    ns = lambda **kw: types.SimpleNamespace(do_import=False, force_import=False, browser_cookies=False, **kw)  # noqa: E731
    with patch.object(vj, "load_and_validate", return_value=(manifest, [])):
        assert "is not probed on Fargate" in vj.fargate_refusal("mi", ns(), env)
        assert vj.fargate_refusal("mi", ns(browser_headed=True), env) is None
        assert "'prod'" in vj.fargate_refusal("mi", ns(browser_headed=True), {"MEMORY_BUCKET": "b", "MEMORY_PREFIX": "prod"})  # other refusals hold


def test_the_launcher_lets_a_fargate_unsafe_state_through_with_browser_headed_only():
    manifest = {"mi": {"waf": {"fargate_safe": False}}}
    with patch.object(pof, "load_and_validate", return_value=(manifest, [])), patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run")):
        assert pof.main(["mi", "--dry-run", "--browser-pages", HOME]) != 0
        assert pof.main(["mi", "--dry-run", "--browser-pages", HOME, "--browser-headed"]) == 0


def test_cookie_names_accumulate_over_pages_and_the_line_says_so(tmp_path):
    """The names are the whole browser's: page 2 still lists what page 1 set. The report wording says 'all pages so far'."""
    seq = iter([["a"], ["a", "x-bni-fpc"]])

    def open_page(url, timeout_ms=None):
        return {"status": 200, "final_url": url, "title": "T", "html": "<html>ok</html>", "text": "ok", "cookie_names": next(seq), "failed_requests": 0}

    summary = vj.save_browser_pages(open_page, [HOME, HOME + "b"], {HOST: "x"}, str(tmp_path), min_gap=0)
    assert [p["cookie_names"] for p in summary["pages"]] == [["a"], ["a", "x-bni-fpc"]]
    assert "all pages so far" in "\n".join(vj.browser_report_lines(summary))
