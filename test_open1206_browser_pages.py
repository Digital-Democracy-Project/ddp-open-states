"""
Tests for OPEN-1206: `--browser-pages` (verify-jurisdiction) and its launcher option (probe-on-fargate). The browser is a fake
`open_page` function here: no Chromium starts and no site is asked.
"""

import importlib.machinery
import importlib.util
import inspect
import os
import sys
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


vj = _load("verify_jurisdiction_1206", "verify-jurisdiction")
pof = _load("probe_on_fargate_1206", "probe-on-fargate")

HOST = "www.kslegislature.gov"
HOSTS = {HOST: "declared site"}
HOME = f"https://{HOST}/"
LIST = f"https://{HOST}/b2025_26/measures/fragment/?per_page=20"
BILL = f"https://{HOST}/b2025_26/bills/SB1/"
VOTE = f"https://{HOST}/b2025_26/vote/?apn=x"
URLS = [HOME, LIST, BILL, VOTE]


class Clock:
    def __init__(self):
        self.t = 0.0
        self.sleeps = []

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.sleeps.append(s)
        self.t += s


def page(status=200, title="Kansas Legislature", html="<html>normal</html>", text="", final_url=None):
    return {"status": status, "title": title, "html": html, "text": text, "final_url": final_url}


def run(tmp_path, answers, urls=URLS, hosts=HOSTS, clock=None, **kw):
    """answers: {url: page dict or Exception}; returns (summary, the urls the fake browser was asked for)."""
    clock = clock or Clock()
    asked = []
    timeouts = []

    def open_page(url, timeout_ms=None):
        asked.append(url)
        timeouts.append(timeout_ms)
        got = answers.get(url, page())
        if isinstance(got, Exception):
            raise got
        got = dict(got)
        got["final_url"] = got["final_url"] or url
        return got

    summary = vj.save_browser_pages(open_page, urls, hosts, str(tmp_path / "browser"), clock=clock, sleep=clock.sleep, **kw)
    summary["_timeouts"] = timeouts
    return summary, asked


def test_each_url_is_loaded_once_with_a_line_per_url_and_the_first_three_good_pages_are_saved(tmp_path):
    summary, asked = run(tmp_path, {})
    assert asked == URLS and summary["loads"] == 4 and summary["stopped"] is None
    assert len(summary["saved"]) == vj.MAX_BROWSER_SAVED == 3
    assert [e["outcome"] for e in summary["pages"]][-1] == "loaded, not saved (cap)"
    assert len(os.listdir(tmp_path / "browser")) == 3


def test_a_status_403_is_recorded_with_its_title_and_stops_the_run(tmp_path):
    summary, asked = run(tmp_path, {HOME: page(403, "Just a moment...", "<html>x</html>")})
    assert asked == [HOME] and summary["stopped"].startswith("answered 403")
    assert "saved as" in summary["pages"][0]["outcome"] and len(summary["saved"]) == 1  # the evidence page is kept
    first = summary["pages"][0]
    assert first["status"] == 403 and first["title"] == "Just a moment..." and first["challenge"] == "just a moment"
    assert all(e["outcome"].startswith("not loaded") for e in summary["pages"][1:])


def test_challenge_wording_on_a_200_stops_the_run_too(tmp_path):
    summary, asked = run(tmp_path, {LIST: page(200, "Kansas", '<div class="cf-turnstile"></div>')})
    assert asked == [HOME, LIST] and "challenge" in summary["stopped"]
    assert [s["url"] for s in summary["saved"]] == [HOME, LIST]  # the page that stopped the run is kept as evidence


def test_a_load_error_stops_with_no_retry(tmp_path):
    summary, asked = run(tmp_path, {HOME: TimeoutError("Timeout 60000ms exceeded.")})
    assert asked == [HOME] and "TimeoutError" in summary["stopped"]


def test_a_redirect_to_another_host_stops_the_run(tmp_path):
    summary, asked = run(tmp_path, {HOME: page(final_url="https://other.example.org/x")})
    assert asked == [HOME] and "redirected to another host" in summary["stopped"]
    assert summary["saved"] == []


def test_a_redirect_inside_the_site_is_fine(tmp_path):
    summary, asked = run(tmp_path, {HOME: page(final_url=f"https://{HOST}/b2025_26/")})
    assert summary["stopped"] is None and len(asked) == 4


def test_a_host_that_is_not_allowed_is_refused_before_any_load(tmp_path):
    other = "https://evil.example.org/x"
    summary, asked = run(tmp_path, {}, urls=[other, HOME])
    assert asked == [HOME] and summary["pages"][0]["outcome"].startswith("refused before any load")
    summary, asked = run(tmp_path, {}, urls=[HOME, HOME])
    assert asked == [HOME] and "already asked" in summary["pages"][1]["outcome"]


def test_loads_are_at_least_ten_seconds_apart(tmp_path):
    clock = Clock()
    run(tmp_path, {}, clock=clock)
    assert clock.sleeps == [10, 10, 10]  # three gaps between four loads, the first load waits for nothing


def test_the_whole_run_stops_when_the_time_limit_is_passed(tmp_path):
    clock = Clock()

    def slow(url, timeout_ms=None):
        clock.t += 200
        return page(final_url=url)

    summary = vj.save_browser_pages(slow, URLS, HOSTS, str(tmp_path / "b"), clock=clock, sleep=clock.sleep, total_s=360)
    assert summary["loads"] == 2 and "limit" in summary["stopped"]


def test_vote_counts_are_read_from_the_visible_text():
    text = "Roll Call #0437\nYea 78, Nay 44, Absent 3, Not Voting 0, Present 0\nYea: Abbott"
    assert vj.vote_counts_shown(text) == {"Yea": 78, "Nay": 44, "Absent": 3, "Not Voting": 0, "Present": 0}
    assert vj.vote_counts_shown("Kansas Legislature home") == {}


def test_challenge_wording_detection():
    assert vj.challenge_wording("Just a moment...", "") == "just a moment"
    assert vj.challenge_wording("Kansas", "<p>Please Verify you are human</p>") == "verify you are human"
    assert vj.challenge_wording("Kansas Legislature", "<html>normal</html>") is None


def test_the_browser_code_path_never_clicks_types_or_sets_a_stealth_option():
    src = inspect.getsource(vj.playwright_page_opener) + inspect.getsource(vj.save_browser_pages)
    for banned in (".click(", ".fill(", ".type(", ".press(", "add_init_script", "set_extra_http_headers", "proxy", "webdriver",
                   "wait_for_timeout", "reload("):
        assert banned not in src, banned
    assert 'launch(args=["--headless=new"])' in src  # the same plain launch as fl_cookies.py
    # OPEN-1307: the one allowed identity setting is the explicit, opt-in user_agent of new_context (--browser-cookies-ua), and no other context option
    assert src.count("new_context(") == 1 and 'new_context(**({"user_agent": user_agent} if user_agent else {}))' in src


def test_the_browser_is_closed_when_the_page_function_raises():
    closed = []

    class FakePage:
        url = "https://x/"

        def goto(self, *a, **k):
            raise RuntimeError("boom")

    class FakeBrowser:
        def new_context(self):
            return type("C", (), {"new_page": staticmethod(lambda: FakePage())})()

        def close(self):
            closed.append(True)

    class FakeP:
        chromium = type("Ch", (), {"launch": staticmethod(lambda **k: FakeBrowser())})()

    class FakeCtx:
        def __enter__(self):
            return FakeP()

        def __exit__(self, *a):
            return False

    fake_mod = type(sys)("playwright.sync_api")
    fake_mod.sync_playwright = lambda: FakeCtx()
    with patch.dict(sys.modules, {"playwright": type(sys)("playwright"), "playwright.sync_api": fake_mod}):
        with pytest.raises(RuntimeError):
            with vj.playwright_page_opener() as open_page:
                open_page("https://x/")
    assert closed == [True]


# ── the options ──

def test_verify_jurisdiction_option_rules():
    for argv in (["ks", "--browser-pages", HOME],  # needs --fargate
                 ["ks", "--fargate", "--browser-pages", *[f"{HOME}{n}" for n in range(7)]],  # more than six
                 ["ks", "--fargate", "--browser-pages", HOME, "--save-pages", HOME]):  # not with another list
        with pytest.raises(SystemExit):
            vj.main(argv)


def test_the_launcher_passes_each_url_as_one_argument_only_when_asked_for():
    base = ["ks", "--fargate", "--sample-bills", "10", "--max-objects", "200"]
    assert pof.task_command("ks", 10, 200) == base
    assert pof.task_command("ks", 10, 200, browser_pages=URLS) == base + ["--browser-pages", *URLS]
    ecs = type("E", (), {"calls": [], "run_task": lambda self, **kw: (self.calls.append(kw) or {"tasks": [{"taskArn": "a/b", "taskDefinitionArn": "x:1"}]})})()
    pof.launch_all(ecs, ["ks"], "20261203", "dev-probe-x", 10, 200, 20, 0, sleep=lambda s: None, browser_pages=URLS)
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-5:] == ["--browser-pages", *URLS]


def test_the_launcher_refuses_before_aws_what_cannot_run(tmp_path):
    seven = [f"https://{HOST}/{n}" for n in range(7)]
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        # OPEN-1238: ks is fargate_safe: false, so every ks call carries --browser-cookies (the one way past the refusal); without it
        # each of these would exit on that refusal and never reach the rule the line is there to test
        for argv in (["ks", "--dry-run", "--browser-cookies", "--browser-pages", *seven], ["--all", "--dry-run", "--browser-pages", HOME],
                     ["ks", "oh", "--dry-run", "--browser-cookies", "--browser-pages", HOME],
                     ["ks", "--dry-run", "--browser-cookies", "--browser-pages", HOME, "--save-pages", HOME]):
            with pytest.raises(SystemExit):
                pof.main(argv)
        assert pof.main(["ks", "--dry-run", "--browser-cookies", "--browser-pages", *URLS]) == 0


def test_no_page_gets_more_than_the_page_limit_or_what_is_left_of_the_run_limit(tmp_path):
    clock = Clock()
    seen = []

    def open_page(url, timeout_ms=None):
        seen.append(timeout_ms)
        clock.t += 160  # each page uses 160 s
        return page(final_url=url)

    vj.save_browser_pages(open_page, URLS, HOSTS, str(tmp_path / "b"), clock=clock, sleep=clock.sleep, total_s=360)
    assert seen[0] == vj.BROWSER_PAGE_TIMEOUT_MS == 60_000  # the page limit
    assert seen[1] == 60_000  # 160 s in, 200 s left: still the page limit
    assert len(seen) == 3 and seen[2] == 40_000  # 320 s in at the third page: 40 s of the run left  
