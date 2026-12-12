"""
Tests for OPEN-1559: `--browser-pages` records the navigation's own answer (status, type, size, first bytes) and the request headers the
browser sent (recorded, never set), and keeps a PDF answer as raw bytes. The browser is a fake: no Chromium starts, no site is asked.
"""

import importlib.machinery
import importlib.util
import inspect
import os
import sys

import pytest

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name, file):
    loader = importlib.machinery.SourceFileLoader(name, os.path.join(_HERE, file))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    loader.exec_module(mod)
    return mod


vj = _load("verify_jurisdiction_1559", "verify-jurisdiction")

HOST = "iga.example.gov"
HOSTS = {HOST: "declared site"}
URL = f"https://{HOST}/bill.pdf"
SENT = {"accept": "text/html,*/*", "user-agent": "HeadlessChrome/120", "accept-language": "en-US"}
PDF = b"%PDF-1.7\n" + b"x" * 5000
SHELL = b"<!doctype html><html><body>You need to enable JavaScript to run this app.</body></html>"


def answer(status, ctype, body, extra=None):
    """What playwright_page_opener's open_page returns: response headers already filtered by allowed_headers, request headers already
    reduced to the three recorded ones (the real opener does both; tests/secret check below feed it raw headers through allowed_headers)."""
    headers = vj.allowed_headers({"content-type": ctype, "content-length": str(len(body)), **(extra or {})})
    html = body.decode("latin-1") if ctype.startswith("text/") else ""
    return {"status": status, "final_url": URL, "title": "", "html": html, "text": "", "headers": headers, "body": body,
            "request_headers": dict(SENT)}


def run(tmp_path, got):
    return vj.save_browser_pages(lambda url, timeout_ms=None: dict(got), [URL], HOSTS, str(tmp_path / "b"), sleep=lambda s: None)


def lines(summary):
    return "\n".join(vj.browser_report_lines(summary))


def test_a_pdf_answer_shows_its_type_size_first_bytes_and_request_headers_and_is_saved_raw(tmp_path):
    summary = run(tmp_path, answer(200, "application/pdf", PDF))
    a = summary["pages"][0]["answer"]
    assert (a["type"], a["bytes"], a["first_bytes"], a["kind"]) == ("application/pdf", len(PDF), "%PDF-1.7.xxxxxxx", "pdf")
    assert a["request_headers"] == SENT and summary["stopped"] is None
    saved = summary["saved"][0]["file"]
    assert saved.endswith(".pdf") and (tmp_path / "b" / saved).read_bytes() == PDF
    text = lines(summary)
    assert "type application/pdf" in text and "first bytes '%PDF-1.7.xxxxxxx'" in text and "user-agent HeadlessChrome/120" in text
    assert "accept text/html,*/*" in text and "accept-language en-US" in text


def test_an_html_shell_answer_is_told_apart_from_a_pdf(tmp_path):
    summary = run(tmp_path, answer(200, "text/html; charset=utf-8", SHELL))
    a = summary["pages"][0]["answer"]
    assert a["kind"] == "html" and a["bytes"] == len(SHELL) and a["first_bytes"] == "<!doctype html><"
    assert summary["saved"][0]["file"].endswith(".html")
    assert "type text/html; charset=utf-8" in lines(summary) and "kind html" in lines(summary)


def test_a_403_answer_is_recorded_and_stops_the_run(tmp_path):
    body = b"<html>Forbidden</html>"
    summary = run(tmp_path, answer(403, "text/html", body, {"server": "nginx"}))
    assert summary["stopped"].startswith("answered 403") and summary["pages"][0]["answer"]["bytes"] == len(body)
    assert "answer status 403" in lines(summary) and summary["pages"][0]["answer"]["headers"]["Server"] == "nginx"


def test_a_pdf_body_typed_octet_stream_is_still_a_pdf(tmp_path):
    assert run(tmp_path, answer(200, "application/octet-stream", PDF))["pages"][0]["answer"]["kind"] == "pdf"


def test_a_pdf_that_contains_challenge_wording_is_not_a_challenge_page(tmp_path):
    got = answer(200, "application/pdf", PDF + b" captcha just a moment ")
    got["html"] = "<embed>captcha, just a moment</embed>"  # what page.content() can hold for a PDF viewer
    summary = run(tmp_path, got)
    assert summary["pages"][0]["challenge"] is None and summary["stopped"] is None


def test_a_pdf_is_not_saved_from_another_host_or_past_the_cap(tmp_path):
    other = answer(200, "application/pdf", PDF)
    other["final_url"] = "https://elsewhere.example.org/x.pdf"
    assert run(tmp_path, other)["saved"] == []
    big = answer(200, "application/pdf", b"%PDF-" + b"x" * vj.MAX_BROWSER_HTML_BYTES)
    assert run(tmp_path, big)["saved"] == []


def test_response_headers_outside_the_allow_list_are_dropped():
    raw = {"Content-Type": "application/pdf", "Set-Cookie": "session=SECRET1", "Authorization": "Bearer SECRET2", "x-api-key": "SECRET3",
           "Location": "https://h.example/p?token=SECRET4#f"}
    kept = vj.allowed_headers(raw)
    assert set(kept) <= set(vj.ERROR_HEADER_ALLOW_LIST) and "SECRET" not in repr(kept)
    assert kept["Location"] == "https://h.example/p"


def test_the_report_never_prints_a_cookie_token_or_other_header(tmp_path):
    got = answer(200, "application/pdf", PDF, {"set-cookie": "session=SECRET1", "authorization": "Bearer SECRET2", "x-api-key": "SECRET3"})
    got["request_headers"] = {**SENT, "cookie": "a=SECRET4"}  # even if an opener leaked one, only the three recorded names print
    summary = run(tmp_path, got)
    text = lines(summary)
    assert "SECRET1" not in text and "SECRET2" not in text and "SECRET3" not in text and "SECRET4" not in text
    assert "SECRET1" not in repr(summary["pages"][0]["answer"]["headers"])


def test_the_real_opener_reads_only_the_three_request_headers_and_allow_listed_response_headers():
    src = inspect.getsource(vj.playwright_page_opener)
    assert "k.lower() in BROWSER_REQUEST_HEADERS" in src and "allowed_headers(answer.headers)" in src
    assert vj.BROWSER_REQUEST_HEADERS == ("accept", "user-agent", "accept-language")


def test_request_headers_are_recorded_not_set():
    src = inspect.getsource(vj.playwright_page_opener) + inspect.getsource(vj.save_browser_pages)
    for banned in ("set_extra_http_headers", "extra_http_headers", "route(", "add_init_script", "set_user_agent", "extra_headers", "Accept-Language",
                   'page.on("request"'):
        assert banned not in src, banned
    assert src.count("new_context(") == 1 and 'new_context(**({"user_agent": user_agent} if user_agent else {}))' in src


def test_pages_with_no_answer_data_keep_the_old_lines(tmp_path):
    html = "<html>normal</html>"
    summary = run(tmp_path, {"status": 200, "final_url": URL, "title": "Home", "html": html, "text": ""})
    assert "answer" not in summary["pages"][0] and "answer status" not in lines(summary)
    assert f"status 200, title 'Home', size {len(html)} bytes, challenge wording: none" in lines(summary)


def _fake_playwright(response_headers, request_headers, body, goto_error=None, download_bytes=None, tmp=None, signed=False):
    handlers = {}

    class Req:
        def is_navigation_request(self):
            return True

        def all_headers(self):
            return request_headers

    class Resp:
        url = URL
        status = 200
        headers = response_headers
        request = Req()
        frame = "main"

        def body(self):
            return body

    resp = Resp()

    class Download:
        url = URL + "?X-Signature=SECRET5"

        def path(self):
            return str(tmp)

    class FakePage:
        url = URL
        main_frame = "main"

        def on(self, name, fn):
            handlers[name] = fn

        def goto(self, *a, **k):
            if goto_error:
                handlers["response"](resp)
                handlers["download"](Download())
                raise goto_error
            return resp

        def title(self):
            return "T"

        def content(self):
            return body.decode("latin-1")

        def inner_text(self, *a, **k):
            if "application/pdf" in str(response_headers):
                raise AssertionError("an inline PDF has no page text to read")
            return ""

    class FakeBrowser:
        def new_context(self, **kw):
            return type("C", (), {"new_page": staticmethod(lambda: FakePage())})()

        def close(self):
            pass

    class FakeP:
        chromium = type("Ch", (), {"launch": staticmethod(lambda **k: FakeBrowser())})()

    class FakeCtx:
        def __enter__(self):
            return FakeP()

        def __exit__(self, *a):
            return False

    mod = type(sys)("playwright.sync_api")
    mod.sync_playwright = lambda: FakeCtx()
    return {"playwright": type(sys)("playwright"), "playwright.sync_api": mod}


def test_the_real_opener_returns_the_answer_with_only_allowed_headers(tmp_path):
    from unittest.mock import patch

    mods = _fake_playwright({"Content-Type": "application/pdf", "Set-Cookie": "s=SECRET1"},
                            {"accept": "a", "user-agent": "u", "accept-language": "l", "cookie": "c=SECRET2"}, PDF)
    with patch.dict(sys.modules, mods):
        with vj.playwright_page_opener() as open_page:
            got = open_page(URL)
    assert got["body"] == PDF and got["headers"] == {"Content-Type": "application/pdf"}
    assert got["request_headers"] == {"accept": "a", "user-agent": "u", "accept-language": "l"} and "SECRET" not in repr(got)


def test_the_real_opener_reads_a_page_load_that_ends_in_a_download(tmp_path):
    from unittest.mock import patch

    f = tmp_path / "dl"
    f.write_bytes(PDF)
    mods = _fake_playwright({"Content-Type": "application/pdf"}, SENT, b"", goto_error=RuntimeError("Download is starting"), tmp=f)
    with patch.dict(sys.modules, mods):
        with vj.playwright_page_opener() as open_page:
            got = open_page(URL)
    assert got["download"] is True and got["body"] == PDF and got["html"] == ""
    summary = run(tmp_path, got)
    assert summary["pages"][0]["answer"]["kind"] == "pdf" and summary["saved"][0]["file"].endswith(".pdf")


def test_a_download_url_with_a_signed_query_is_never_recorded(tmp_path):
    from unittest.mock import patch

    f = tmp_path / "dl"
    f.write_bytes(PDF)
    mods = _fake_playwright({"Content-Type": "application/pdf"}, SENT, b"", goto_error=RuntimeError("Download is starting"), tmp=f)
    with patch.dict(sys.modules, mods):
        with vj.playwright_page_opener() as open_page:
            got = open_page(URL)
    assert "SECRET5" not in repr(got) and "SECRET5" not in lines(run(tmp_path, got))


def test_only_a_download_start_error_is_swallowed_and_an_over_cap_download_is_read_only_to_the_cap(tmp_path):
    from unittest.mock import patch
    import pytest

    f = tmp_path / "dl"
    f.write_bytes(b"%PDF-" + b"x" * (vj.MAX_BROWSER_HTML_BYTES + 10))
    mods = _fake_playwright({"Content-Type": "application/pdf"}, SENT, b"", goto_error=RuntimeError("Download is starting"), tmp=f)
    with patch.dict(sys.modules, mods):
        with vj.playwright_page_opener() as open_page:
            assert len(open_page(URL)["body"]) == vj.MAX_BROWSER_HTML_BYTES + 1
    mods = _fake_playwright({"Content-Type": "application/pdf"}, SENT, b"", goto_error=RuntimeError("Timeout 60000ms exceeded"), tmp=f)
    with patch.dict(sys.modules, mods):
        with vj.playwright_page_opener() as open_page:
            with pytest.raises(RuntimeError, match="Timeout"):
                open_page(URL)


def _playwright_like_on(registered):
    """A fake page.on that behaves like Playwright's: it sets an attribute on the handler, which a bound builtin (list.append) refuses."""
    def on(name, handler):
        handler._pw_impl_instance_ = object()
        registered.append(name)
    return on


def test_every_registered_handler_can_take_the_attribute_playwright_sets():
    from unittest.mock import patch

    registered = []

    class FakePage:
        url = URL
        main_frame = None
        on = staticmethod(_playwright_like_on(registered))

    class FakeBrowser:
        def new_context(self, **kw):
            return type("C", (), {"new_page": staticmethod(lambda: FakePage())})()

        def close(self):
            pass

    class FakeP:
        chromium = type("Ch", (), {"launch": staticmethod(lambda **k: FakeBrowser())})()

    class FakeCtx:
        def __enter__(self):
            return FakeP()

        def __exit__(self, *a):
            return False

    mod = type(sys)("playwright.sync_api")
    mod.sync_playwright = lambda: FakeCtx()
    with patch.dict(sys.modules, {"playwright": type(sys)("playwright"), "playwright.sync_api": mod}):
        with vj.playwright_page_opener():
            pass
    assert registered == ["download", "response", "requestfailed"]


def _chromium_available():
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            p.chromium.launch(args=["--headless=new"]).close()
        return True
    except Exception:
        return False


@pytest.mark.skipif(not _chromium_available(), reason="Playwright Chromium is not available here")
def test_real_chromium_opens_a_local_page_through_the_real_opener(tmp_path):
    """No network: a file:// page through the real playwright_page_opener and open_page (the handlers are registered on a real page)."""
    f = tmp_path / "p.html"
    f.write_text("<html><head><title>Local page</title></head><body>hello there</body></html>")
    with vj.playwright_page_opener() as open_page:
        got = open_page(f.as_uri())
    assert got["title"] == "Local page" and "hello there" in got["text"] and "hello there" in got["html"]
