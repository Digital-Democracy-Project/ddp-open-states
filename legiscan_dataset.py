"""
LegiScan weekly dataset fetch -- OPEN-1421 (PLAN-illinois-legiscan-named-votes.md sections 6, 7, 10; OPEN-1406).

For a state whose manifest says `votes.named_votes_source: legiscan`, cloud_collector.py calls fetch_dataset() just
before the scrape. The scrape (the state's reader in the scrapers fork, OPEN-1420) reads the zip this writes, from the
path named by `<CODE>_LEGISCAN_DATASET` (IL_LEGISCAN_DATASET for Illinois), to attach voter names to the vote events it
already makes. This module only fetches; it never reads a bill.

The rules, each with a test in test_legiscan_dataset.py:
  * at most MAX_CALLS (2) requests to LegiScan per run: `getDatasetList` (state=...), then at most one `getDataset`;
  * the list's `dataset_hash` is compared with the one kept from the last fetch; equal means no download: the zip the last
    fetch kept in the private bucket is read back instead (a fresh Fargate task has no disk), 1 call;
  * the API key (env LEGISCAN_API_KEY, put there by ECS from Secrets Manager) and the dataset's access key (returned by the
    list, used once) live in memory only. They are never written to a file, a log line, an object name, the report or an
    exception: every message this module raises or prints is built from fixed words, a status code or an exception CLASS
    name, never from a URL, a query string or a response body;
  * the client names itself (LegiScan refuses the default Python client name);
  * a refusal, any non-200, a non-JSON answer or anything unexpected ends the fetch with a plain error and the caller scrapes
    WITHOUT names (counts only). A failed fetch must never fail the scrape.

Nothing here talks to legiscan.com in a test: the HTTP layer is an argument (`http_get`) and the tests pass a fake.
The answer shapes (`datasetlist`, `dataset.zip` as base64) are from LegiScan's public API manual; no session has made a
real request, so the first bounded run (PLAN section 10, step 4) is what reads them for real.
"""
import base64
import binascii
import io
import json
import re
import urllib.error
import urllib.parse
import urllib.request
import zipfile

API_URL = "https://api.legiscan.com/"
# LegiScan refuses the default Python client name (403, PLAN section 2); this one identifies us without a contact.
USER_AGENT = "DDP-open-states-legiscan/1.0 (Digital Democracy Project)"
KEY_ENV = "LEGISCAN_API_KEY"
MAX_CALLS = 2
ZIP_NAME = "legiscan_dataset.zip"        # kept in the bucket under the state's `_cache/` (S3Memory.cache_key)
STATE_NAME = "legiscan_dataset_state.json"  # {"dataset_hash", "dataset_date", "session_id"}: no key, no access key
LIST_TIMEOUT_S = 60
DOWNLOAD_TIMEOUT_S = 600
MAX_BODY_BYTES = 256 * 1024 * 1024       # the Illinois dataset is about 38 MB (base64 in JSON: about 51 MB)


class LegiScanFetchError(Exception):
    """A fetch failure. The message is always fixed words plus a status code or an exception class name."""


class FetchResult:
    """What the fetch did, for the run report. `status`: "downloaded", "unchanged" or "failed"; `zip_path` is set unless
    failed; `dataset_date` is the list's own date text (sanitised) or None; `calls` is the number of requests made."""

    def __init__(self, status, calls, zip_path=None, dataset_date=None, error=None, notes=()):
        self.status = status
        self.calls = calls
        self.zip_path = zip_path
        self.dataset_date = dataset_date
        self.error = error
        self.notes = tuple(notes)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect is not followed: it would be a second, unchecked request (the call limit counts requests) to wherever the
    answer points, and the URL here holds the key. It comes back as the 3xx status, which fetch_dataset reports as an error."""

    def redirect_request(self, *args, **kwargs):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def urllib_get(url, headers, timeout):
    """The one real HTTP call: returns (status, body bytes). Any failure is re-raised as a LegiScanFetchError that carries
    only the exception class name, and `from None` so no traceback prints the URL (which holds the key)."""
    request = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with _OPENER.open(request, timeout=timeout) as response:
            body = response.read(MAX_BODY_BYTES + 1)
            return response.status, body
    except urllib.error.HTTPError as exc:
        return exc.code, b""
    except Exception as exc:  # URLError, timeouts, TLS and socket errors: the text can name the host or the URL
        raise LegiScanFetchError(f"could not reach LegiScan ({type(exc).__name__})") from None


class _Client:
    """Counts the calls and refuses a third. The key is held here and only here."""

    def __init__(self, api_key, http_get):
        self._api_key = api_key
        self._http_get = http_get
        self.calls = 0

    def call(self, op, timeout, **params):
        if self.calls >= MAX_CALLS:
            raise LegiScanFetchError(f"refusing a request over the {MAX_CALLS}-calls-per-run limit")
        self.calls += 1
        query = urllib.parse.urlencode({"key": self._api_key, "op": op, **params})
        status, body = self._http_get(f"{API_URL}?{query}", {"User-Agent": USER_AGENT, "Accept": "application/json"},
                                      timeout)
        if status != 200:
            raise LegiScanFetchError(f"LegiScan answered HTTP {status} to {op}")
        if len(body) > MAX_BODY_BYTES:
            raise LegiScanFetchError(f"LegiScan's answer to {op} is over {MAX_BODY_BYTES} bytes")
        try:
            payload = json.loads(body)
        except ValueError:
            raise LegiScanFetchError(f"LegiScan's answer to {op} was not JSON") from None
        if not isinstance(payload, dict) or payload.get("status") != "OK":
            # the answer's own message text is not repeated: it is the vendor's text and could echo a request value
            raise LegiScanFetchError(f"LegiScan's answer to {op} did not say status OK")
        return payload


def _text(value):
    return value if isinstance(value, str) and value.strip() else None


def pick_dataset(payload):
    """The current dataset in a getDatasetList answer: the latest regular (not special) session, by end year then session
    id. Returns the entry dict, or raises. Needs a hash and an access key and a session id."""
    entries = payload.get("datasetlist")
    if not isinstance(entries, list):
        raise LegiScanFetchError("LegiScan's dataset list had no datasetlist")

    def number(entry, field):
        try:
            return int(entry.get(field))
        except (TypeError, ValueError):
            return 0

    usable = [e for e in entries if isinstance(e, dict) and _text(e.get("dataset_hash")) and _text(e.get("access_key"))
              and number(e, "session_id") > 0 and not number(e, "special")]
    if not usable:
        raise LegiScanFetchError("LegiScan's dataset list had no usable regular-session dataset")
    return max(usable, key=lambda e: (number(e, "year_end"), number(e, "session_id")))


def _clean_date(value):
    """The list's date text for the report, kept only when it looks like a date (nothing else is ever printed)."""
    return value if isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}( [0-9:]{8})?", value) else None


def _read_state(memory, source, work_dir):
    """The last fetch's {"dataset_hash", ...}, or None (nothing kept, unreadable, or the store did not answer: the safe
    reading of all three is "download")."""
    path = f"{work_dir}/{STATE_NAME}"
    if memory.fetch(memory.cache_key(source, STATE_NAME), path) != "found":
        return None
    try:
        with open(path) as f:
            state = json.load(f)
    except (OSError, ValueError):
        return None
    return state if isinstance(state, dict) else None


def fetch_dataset(state_code, memory, source, work_dir, environ, http_get=None):
    """Fetch (or reuse) the state's current LegiScan dataset into `work_dir`/legiscan_dataset.zip. Never raises: every
    failure comes back as FetchResult(status="failed", error=...)."""
    api_key = environ.get(KEY_ENV)
    if not api_key:
        return FetchResult("failed", 0, error=f"{KEY_ENV} is not set in the task's environment")
    client = _Client(api_key, http_get or urllib_get)
    zip_path = f"{work_dir}/{ZIP_NAME}"
    notes = []
    try:
        listing = client.call("getDatasetList", LIST_TIMEOUT_S, state=state_code.upper())
        entry = pick_dataset(listing)
        date = _clean_date(entry.get("dataset_date"))
        state = _read_state(memory, source, work_dir)
        if state and state.get("dataset_hash") == entry["dataset_hash"]:
            if memory.fetch(memory.cache_key(source, ZIP_NAME), zip_path) == "found":
                return FetchResult("unchanged", client.calls, zip_path, date, notes=notes)
            notes.append("the hash is unchanged but the kept zip could not be read back, so it is downloaded again")
        dataset = client.call("getDataset", DOWNLOAD_TIMEOUT_S, id=str(int(entry["session_id"])),
                              access_key=entry["access_key"])
        inner = dataset.get("dataset")
        encoded = inner.get("zip") if isinstance(inner, dict) else None
        if not isinstance(encoded, str) or not encoded:
            raise LegiScanFetchError("LegiScan's dataset answer had no zip")
        try:
            raw = base64.b64decode(encoded, validate=True)
        except (binascii.Error, ValueError):
            raise LegiScanFetchError("LegiScan's dataset zip was not valid base64") from None
        if not zipfile.is_zipfile(io.BytesIO(raw)):
            raise LegiScanFetchError("LegiScan's dataset was not a zip file")
        with open(zip_path, "wb") as f:
            f.write(raw)
        # Keep the zip, then the hash, in that order: a hash is only ever kept for a zip that is already there.
        try:
            memory.store(zip_path, memory.cache_key(source, ZIP_NAME))
            state_path = f"{work_dir}/{STATE_NAME}"
            with open(state_path, "w") as f:
                json.dump({"dataset_hash": entry["dataset_hash"], "dataset_date": date,
                           "session_id": int(entry["session_id"])}, f)
            memory.store(state_path, memory.cache_key(source, STATE_NAME))
        except Exception as exc:
            notes.append(f"the dataset could not be kept in the bucket ({type(exc).__name__}); "
                         "the next run downloads it again")
        return FetchResult("downloaded", client.calls, zip_path, date, notes=notes)
    except LegiScanFetchError as exc:
        return FetchResult("failed", client.calls, error=str(exc), notes=notes)
    except Exception as exc:  # anything unforeseen: the class name only, never the text
        return FetchResult("failed", client.calls, error=f"unexpected {type(exc).__name__} during the fetch",
                           notes=notes)


def report_lines(state_code, result):
    """The run report's lines (printed to stderr by the collector): the dataset's date and the calls made."""
    calls = f"{result.calls} call{'s' if result.calls != 1 else ''} made"
    if result.status == "failed":
        head = (f"LegiScan named votes ({state_code}): fetch failed ({result.error}); {calls}; "
                f"scraping WITHOUT voter names (counts only)")
    else:
        head = (f"LegiScan named votes ({state_code}): {result.status}, dataset dated "
                f"{result.dataset_date or 'unknown'}; {calls}")
    return [head] + [f"LegiScan named votes ({state_code}): {n}" for n in result.notes]
