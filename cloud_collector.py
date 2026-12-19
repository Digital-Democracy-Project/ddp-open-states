#!/usr/bin/env python3
"""
Cloud collection runner -- OPEN-201.

A from-scratch, infrastructure-agnostic replacement for run-scrape.sh's collection half,
built to run inside a disposable container rather than on this Mac. It does only what
collection needs: read memory, decide full versus incremental, invoke `os-update --scrape`,
classify the outcome, write memory back, upload the run's output, and emit the contract's
completion record. It does NOT import -- that is a separate invocation (OPEN-190), against
a separate exclusion mechanism (OPEN-203) that does not exist yet.

Deliberately reuses rather than reimplements two decisions that already live in this repo's
bash tooling (PLAN-scraper-execution-migration.md's rule 1 for this rebuild):
  * the unreachable-site matcher in import-summary.sh (`scrape_output_shows_unreachable_site`)
  * scraper-memory.sh's exact object layout, three-way read semantics, and publish ordering

Usage:
    python3 cloud_collector.py <source-id> [key=value ...]
    python3 cloud_collector.py mi session=2025-2026
    python3 cloud_collector.py ut session=2025S2 bill_no=HB123
    python3 cloud_collector.py usa session=118 chamber=lower full=true   # SYNC-181: no start= cutoff

Environment:
    MEMORY_BUCKET          S3 bucket for memory and the working tier (required)
    MEMORY_PREFIX          Object-key namespace, e.g. "prod" or "dev-open201" (required --
                           no default; see scraper-memory.sh's OPEN-159/172 note for why)
    WORKING_TIER_PREFIX    Prefix for raw output within MEMORY_BUCKET (default "working-tier")
    OS_UPDATE              The os-update binary to invoke (default "os-update"; overridable
                           for tests, matching run-scrape.sh's OS_UPDATE_OVERRIDE convention)
    RUN_ID                 Supplied by the caller, or generated here (contract SS1)
    DO_NOT_RETRY_FLAG      Path to touch when this run should not be retried (contract SS3)

Credentials come from boto3's default chain -- an env-var access key here, an ECS task role
in the cloud. That is the whole point of "role-based": this file never branches on where its
credentials came from.
"""

import datetime
import hashlib
import ipaddress
import json
import math
import os
import re
import socket
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import uuid
from urllib.parse import urlsplit
from pathlib import Path

import boto3
from botocore.exceptions import ClientError

import legiscan_dataset

REPO_ROOT = Path(__file__).resolve().parent

# Contract SS3's retry signal, identical to run-scrape.sh's EXIT_DO_NOT_RETRY. Kept as the same
# value on purpose -- a caller that already knows this code from the existing runner should not
# have to learn a second one.
EXIT_DO_NOT_RETRY = 90

# The one jurisdiction that must never run a bare full walk when its baseline is missing.
# LESSONS.md SS5: "a full collection is expensive or block-sensitive" is Michigan's case exactly
# -- ~3,900 requests against a 10/minute cap -- so refusing is the correct behaviour, not a
# degradation. Read from the same cache-file convention scraper-memory.sh uses, rather than a
# second hard-coded name, so the two cannot drift on what "Michigan's baseline" means.
_MI_BASELINE_GLOB = "mi_last_actions_*.json"

# OPEN-189/OPEN-188's "publish, do not call in" cookie design, exercised for the first time
# here: this file never mints a Michigan cookie itself (no CAPTCHA-solving, no Playwright
# import at all unless this fetch comes up empty and openstates-core falls back on its own).
# It only reads whatever the Mac's real ScrapeBot mint already published to this same memory
# store -- the same fetch mechanism as the last-action baseline, a different filename.
# CookieProvider._read_cache() (openstates-core) reads this exact filename from --cachedir and,
# if it validates, never touches Playwright at all -- cookies and user_agent travel as one
# unit (OPEN-23), which is why this is a plain file fetch and not two separate values.
_MI_WAF_COOKIE_GLOB = "mi_waf_cookies.json"

# OPEN-188's own gated half, cleared 2026-08-29 (OPEN-200 answered the runtime question this
# was waiting on). How much life a published cookie must still have left before this runner
# will trust it -- not a guess at the mac's own publish cadence (mi_cookie_publish.py,
# ddp-sync, default every 6h), just a floor against a cookie that is technically not-yet-
# expired but only by seconds. A cookie expiring mid-scrape is a separate problem this value
# does not claim to solve -- Michigan's existing resilience/retry path is what handles a
# cookie going bad partway through a run; this only gates whether to START one at all.
_MI_WAF_COOKIE_MIN_FRESHNESS_SECONDS = int(
    os.environ.get("MI_WAF_COOKIE_MIN_FRESHNESS_SECONDS", 600)
)


def _catchup_glob(source):
    """OPEN-609: the file a scraper keeps between catch-up runs, in its cache directory (ma/catchup.py writes
    ma_catchup_<session>.json). Fetched before the scrape like Michigan's baseline; saved last, after a successful run's
    watermark and completion marker. Named by the source, so no state list here: a source whose scraper keeps none has nothing to carry."""
    return f"{source}_catchup_*.json"


def _mi_waf_cookies_are_fresh(cache_dir, filename, now, min_remaining_seconds):
    """OPEN-188 acceptance criterion: "stale-beyond-threshold produces a loud skip." Refuses
    -- returns False -- on anything short of a parsed file naming at least one cookie whose
    `expires` is still `min_remaining_seconds` or more in the future: missing file,
    unparsable JSON, an empty cookie set, or a malformed/missing `expires` on any entry all
    count as not fresh. This is a shape check on write_cookie_cache's own format
    (scrapebot_client.py, ddp-sync): `{cookie_name: {value, expires}, "_meta": {...}}`.
    """
    path = os.path.join(cache_dir, filename)
    try:
        with open(path) as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return False
    if not isinstance(data, dict):
        return False
    cookies = {k: v for k, v in data.items() if k != "_meta"}
    if not cookies:
        return False
    for entry in cookies.values():
        if not isinstance(entry, dict):
            return False
        expires = entry.get("expires")
        # pm-review: json.loads accepts the non-standard `NaN`/`Infinity` literals, and
        # `float("nan") < x` is always False -- so a NaN expires would have passed this
        # check silently without math.isfinite() ruling it out explicitly first.
        if (
            not isinstance(expires, (int, float))
            or isinstance(expires, bool)
            or not math.isfinite(expires)
            or expires < now + min_remaining_seconds
        ):
            return False
    return True


def _mi_waf_cookie_minted_age_seconds(cache_dir, filename, now):
    """OPEN-232: how long ago the published cookie set was minted, from `_meta.minted_at`
    (written by ddp-sync's write_cookie_cache), or None when it is not recorded -- a file
    published before OPEN-232 has none, and so does anything malformed. Informational only:
    a real Michigan cookie's `expires` is about a year out, so `_mi_waf_cookies_are_fresh()`
    cannot say how old a cookie is, and nothing refuses on this value (whether the site still
    honours the cookie is what `mi_waf_get()`'s own rejection handling finds out)."""
    try:
        with open(os.path.join(cache_dir, filename)) as f:
            minted_at = json.load(f)["_meta"]["minted_at"]
    except (OSError, ValueError, KeyError, TypeError):
        return None
    if isinstance(minted_at, bool) or not isinstance(minted_at, (int, float)) or not math.isfinite(minted_at):
        return None
    return now - minted_at


class MemoryUnavailable(Exception):
    """The store could not be read (found/absent could not be determined). Never guess."""


class S3Memory:
    """Contract SS4's store: keyed by source + scrape key, three-way reads, ordered writes.

    Mirrors scraper-memory.sh's functions one-for-one so the two clients agree on shape even
    though this one uses boto3/task-role credentials rather than the sudo-gated wrapper.
    """

    def __init__(self, client, bucket, prefix):
        if not prefix:
            raise ValueError(
                "MEMORY_PREFIX is required -- an unnamespaced key would let this run "
                "overwrite another environment's memory (OPEN-159/172)"
            )
        self.client = client
        self.bucket = bucket
        self.prefix = prefix

    def key(self, source, scrape_key, filename):
        return f"{self.prefix}/{source}/{scrape_key}/{filename}"

    def cache_key(self, source, filename):
        return f"{self.prefix}/{source}/_cache/{filename}"

    def fetch(self, key, dest):
        """Returns "found", "absent", or "unknown". Never raises for a missing key.

        Absence is matched positively on the shapes S3 actually emits for a missing object --
        a 404 or NoSuchKey ClientError -- exactly as scraper-memory.sh matches on the wrapper's
        "(404)"/NoSuchKey text. Anything else (throttling, a credential problem, a timeout)
        falls through to "unknown", because collapsing that into "absent" is precisely the
        OPEN-152 mistake: a store that did not answer is not a store that said no.
        """
        tmp = f"{dest}.fetch.{os.getpid()}"
        try:
            self.client.download_file(self.bucket, key, tmp)
        except ClientError as e:
            code = e.response.get("Error", {}).get("Code", "")
            if code in ("404", "NoSuchKey"):
                return "absent"
            return "unknown"
        except Exception:
            return "unknown"
        os.replace(tmp, dest)
        return "found"

    def store(self, local_path, key):
        """Raises on failure -- the caller decides what a failed publish means."""
        self.client.upload_file(local_path, self.bucket, key)

    def list(self, prefix):
        """Returns a list of keys, or None if the listing could not be trusted."""
        try:
            paginator = self.client.get_paginator("list_objects_v2")
            keys = []
            for page in paginator.paginate(Bucket=self.bucket, Prefix=prefix):
                keys.extend(o["Key"] for o in page.get("Contents", []))
            return keys
        except Exception:
            return None

    def hydrate_markers(self, source, scrape_key, local_dir):
        """Fetches .ts/.count/.imported; raises MemoryUnavailable on the first "unknown".
        Returns whether **`.ts` specifically** was found -- not whether any of the three was.

        `.ts` is the authorising object (scraper-memory.sh's own term for it): it is published
        LAST, after the two reporting markers, precisely so a partial publish leaves it absent.
        pm-review caught that an earlier version of this method treated "found .count but not
        .ts" as incremental -- exactly the half-published state watermark-last ordering exists
        to make safe, undone by reading the wrong signal on the way back in.
        """
        outcomes = {}
        for name in (f"{scrape_key}.ts", f"{scrape_key}.count", f"{scrape_key}.imported"):
            outcome = self.fetch(self.key(source, scrape_key, name), os.path.join(local_dir, name))
            if outcome == "unknown":
                raise MemoryUnavailable(f"could not read {name} from the memory store")
            outcomes[name] = outcome
        return outcomes[f"{scrape_key}.ts"] == "found"

    def hydrate_cache(self, source, cache_dir, glob):
        """As scraper-memory.sh: only fetches objects matching `glob`, leaves everything else.

        pm-review caught a real race here: a listing can name a key that is gone by the time
        we download it (deleted between `list` and `fetch`). Only "found" counts as present --
        "absent" must NOT be appended to the result, or a vanished-between-list-and-fetch
        object would look identical to a present one to the caller, defeating Michigan's
        refuse-without-baseline check on exactly the object it exists to protect.
        """
        import fnmatch

        keys = self.list(self.cache_key(source, ""))
        if keys is None:
            raise MemoryUnavailable(f"could not list {source}'s cache memory")
        os.makedirs(cache_dir, exist_ok=True)
        fetched = []
        for key in keys:
            base = os.path.basename(key)
            if not fnmatch.fnmatch(base, glob):
                continue
            outcome = self.fetch(key, os.path.join(cache_dir, base))
            if outcome == "unknown":
                raise MemoryUnavailable(f"could not read {key} from the memory store")
            if outcome == "found":
                fetched.append(base)
        return fetched

    def persist_cache(self, source, cache_dir, glob):
        import glob as globmod

        for path in globmod.glob(os.path.join(cache_dir, glob)):
            self.store(path, self.cache_key(source, os.path.basename(path)))

    def persist_markers(self, source, scrape_key, local_dir, include_ts=True):
        """Watermark (.ts) LAST, after the reporting markers -- see scraper-memory.sh's own
        comment for why this ordering, not atomicity, is the safety property here.

        SYNC-226: the cloud collector passes include_ts=False. Its new watermark is staged with the run
        (stage_watermark) and only cloud_loader.py publishes it, after a good import (promote_watermark)."""
        names = (f"{scrape_key}.count", f"{scrape_key}.imported") + ((f"{scrape_key}.ts",) if include_ts else ())
        for name in names:
            path = os.path.join(local_dir, name)
            if os.path.isfile(path):
                self.store(path, self.key(source, scrape_key, name))

    def pending_watermark_key(self, work_prefix, source, run_id, scrape_key):
        """Where one run keeps the watermark it would set. Outside the manifest's objects, so the loader never imports it."""
        return f"{work_prefix}/{source}/{run_id}/_pending/{scrape_key}.ts"

    def stage_watermark(self, work_prefix, source, run_id, scrape_key, value, tmp_dir):
        """SYNC-226: store the watermark this run WOULD set, with the run, instead of publishing it as `.ts`. Raises on failure
        (the caller treats that like any failed publish). Called before the run's manifest, so a run that has a manifest has this."""
        os.makedirs(tmp_dir, exist_ok=True)
        path = os.path.join(tmp_dir, f"{scrape_key}.ts")
        with open(path, "w") as f:
            f.write(value)
        self.store(path, self.pending_watermark_key(work_prefix, source, run_id, scrape_key))

    def promote_watermark(self, work_prefix, source, run_id, scrape_key, tmp_dir):
        """SYNC-226: after a GOOD import of `run_id`, publish its staged watermark as the real `.ts`, unless the published one is
        already the same or newer (a late manual load of an older run never moves the watermark back; the format sorts as text).
        Returns "promoted", "none" (this run staged none: a run from before SYNC-226, whose collector already published `.ts`),
        "not_newer", or "unknown" (the store did not answer: the watermark stays where it was, which only means a larger
        window next run, never a skipped bill). Never raises for a missing object."""
        os.makedirs(tmp_dir, exist_ok=True)
        pending = os.path.join(tmp_dir, f"{scrape_key}.ts.pending")
        got = self.fetch(self.pending_watermark_key(work_prefix, source, run_id, scrape_key), pending)
        if got == "absent":
            return "none"
        if got != "found":
            return "unknown"
        current = os.path.join(tmp_dir, f"{scrape_key}.ts.current")
        have = self.fetch(self.key(source, scrape_key, f"{scrape_key}.ts"), current)
        if have == "unknown":
            return "unknown"
        with open(pending) as f:
            new_value = f.read().strip()
        if have == "found":
            with open(current) as f:
                if f.read().strip() >= new_value:
                    return "not_newer"
        final = os.path.join(tmp_dir, f"{scrape_key}.ts")
        with open(final, "w") as f:
            f.write(new_value)
        self.store(final, self.key(source, scrape_key, f"{scrape_key}.ts"))
        return "promoted"


class LockUnavailable(Exception):
    """The lock's held/free state could not be determined -- never guessed (same discipline
    as MemoryUnavailable). A lock this process cannot confirm is free is not one it should
    treat as free."""


class SourceLock:
    """Cross-machine mutual exclusion for one jurisdiction's collection (OPEN-187), backed by
    S3 conditional writes rather than run-scrape.sh's local `mkdir` (OPEN-154) -- a directory
    on one machine's /tmp is invisible to a Fargate task and vice versa, so the two runners
    coexisting (OPEN-201) silently stopped protecting against a double collection the moment
    either one could run somewhere the other couldn't see.

    Keyed on SOURCE ALONE, not the scrape key -- matching OPEN-154's own reasoning exactly:
    the hazard is the shared data directory openstates-core wipes at scrape start, and FL's
    eight sessions share one, so a per-scrape-key lock would let them race each other.

    `suffix` (default `_lock`) is what OPEN-190's loader overrides to `_import_lock` when
    reusing this same class for the cross-machine IMPORT lock -- exactly the reuse this
    class's own key-binding comment above anticipated. It must produce
    `f"{prefix}/{key}/_import_lock"` to land on the identical S3 object
    `scraper_memory_import_lock_key` (scraper-memory.sh, OPEN-203) computes for the same
    jurisdiction's import, since a mac-side `run-scrape.sh` import and a cloud-side loader
    import only exclude each other if both name the same key.

    Age-based expiry only, not liveness. run-scrape.sh's local lock can ask the OS "is this
    pid still alive" (`kill -0`) because a dead local process and a live one are both visible
    to it; nothing here is comparably checkable across a Mac and a Fargate task, so "the
    holder is gone" can only ever mean "past its own stated expiry". LOCK_TTL_SECONDS matches
    the local lock's existing 24h dead-holder threshold for the same reason it was chosen
    there: deliberately far longer than any real scrape (MA's full walk measured 8.2h) so
    reclaiming can only ever fire on a genuinely abandoned lock, never a slow, healthy one.

    Release marks the lock immediately expired rather than deleting it, so this never needs
    s3:DeleteObject at all -- the next acquire() sees an expired lock and reclaims it exactly
    as it would after a real timeout. A release that fails to land (a dead network on the way
    out, say) costs nothing beyond the lock living out its TTL, the same outcome as today's
    genuinely-abandoned case.
    """

    LOCK_TTL_SECONDS = 24 * 60 * 60

    def __init__(self, client, bucket, prefix, holder, suffix="_lock"):
        self.client = client
        self.bucket = bucket
        self.prefix = prefix
        self.holder = holder
        self.suffix = suffix
        # Set together, only on a successful acquire/reclaim, and checked together in
        # release() -- a second pm-review round on this same design (in scraper-memory.sh,
        # its bash counterpart) caught that an etag alone is not bound to which key it was
        # acquired for. Not yet reachable through this class's own current caller (main()
        # constructs one SourceLock per run and always acquires/releases the same source), but
        # OPEN-203 is expected to reuse this exact class for an import lock, and a caller that
        # acquires one lock, then attempts (and fails) to acquire a second, must not have the
        # second's release silently reuse the first's leftover etag.
        #
        # One held lock at a time per instance -- a SUCCESSFUL second acquire (a different key,
        # or the same one renewed) still replaces this tracking, by design: this class does not
        # support one instance holding two locks concurrently. A caller needing two concurrent
        # locks (a scrape lock and an import lock, say) uses two instances, each with its own
        # independent _key/_etag -- not one instance juggling both.
        self._key = None
        self._etag = None

    def key(self, source):
        return f"{self.prefix}/{source}/{self.suffix}"

    def _lock_body(self, now):
        return json.dumps({
            "holder": self.holder,
            "acquired_at": now,
            "expires_at": now + self.LOCK_TTL_SECONDS,
        }).encode()

    def acquire(self, source):
        """True if acquired (including reclaiming a stale lock), False if another live holder
        has it. Raises LockUnavailable if the held/free state could not be determined at all
        (a credential problem, a timeout) -- distinct from False, which means "asked, and the
        answer was no"."""
        key = self.key(source)
        # pm-review round 3: an earlier version of this fix cleared _key/_etag unconditionally
        # here, reasoning that stale state should never survive into a new attempt. That was
        # an over-correction with its own real bug: a failed acquire(B) would wipe out a
        # still-valid, still-held lock A's state, leaving A unreleasable (and therefore alive
        # for its full 24h TTL) even though this process legitimately still holds it. Not
        # needed anyway -- _key/_etag are only ever written by a SUCCESSFUL put_object below,
        # so a failed attempt already leaves whatever this instance previously held
        # untouched, and release()'s own key-match check (not this clearing) is what actually
        # closes round 2's cross-key finding.
        for _attempt in range(2):
            now = time.time()
            try:
                resp = self.client.put_object(Bucket=self.bucket, Key=key,
                                               Body=self._lock_body(now), IfNoneMatch="*")
                self._key = key
                self._etag = resp["ETag"]
                return True
            except ClientError as e:
                if e.response.get("Error", {}).get("Code") not in ("PreconditionFailed", "412"):
                    raise LockUnavailable(f"could not acquire {source}'s lock: {e}")

            try:
                existing = self.client.get_object(Bucket=self.bucket, Key=key)
                etag = existing["ETag"]
            except ClientError as e:
                code = e.response.get("Error", {}).get("Code", "")
                if code in ("404", "NoSuchKey"):
                    continue  # raced a release/expiry between the PUT and this GET -- retry
                raise LockUnavailable(f"could not read {source}'s lock: {e}")

            # pm-review: a lock body this process cannot parse at all (malformed, truncated,
            # or some future shape neither client writes today) must not be treated as "not
            # live" and reclaimed -- json.JSONDecodeError/AttributeError/TypeError (and, for
            # invalid UTF-8 bytes specifically, UnicodeDecodeError -- a second pm-review round
            # caught this one wasn't covered) are not ClientErrors, so without this they would
            # propagate as a raw, uncaught exception out of acquire() entirely, past the
            # LockUnavailable handling in main() and past contract SS2's "every setup failure
            # still emits a completion record" guarantee.
            try:
                data = json.loads(existing["Body"].read())
                expires_at = data["expires_at"]
                is_live = now <= expires_at
            except (json.JSONDecodeError, KeyError, TypeError, AttributeError,
                     UnicodeDecodeError) as e:
                raise LockUnavailable(f"could not parse {source}'s lock contents: {e}")

            if is_live:
                return False  # a live holder

            try:
                resp = self.client.put_object(Bucket=self.bucket, Key=key,
                                               Body=self._lock_body(now), IfMatch=etag)
                self._key = key
                self._etag = resp["ETag"]
                return True
            except ClientError as e:
                if e.response.get("Error", {}).get("Code") in ("PreconditionFailed", "412"):
                    return False  # someone else reclaimed it first
                raise LockUnavailable(f"could not reclaim {source}'s lock: {e}")
        return False

    def release(self, source):
        """Refuses unless self._key matches this call's key -- a caller that acquired one
        lock, then attempted (and failed) a second, must not have the second's release
        silently reuse the first's leftover etag against the wrong key. See __init__."""
        key = self.key(source)
        if self._etag is None or self._key != key:
            return
        try:
            now = time.time()
            body = json.dumps({
                "holder": self.holder, "acquired_at": now, "expires_at": now - 1,
            }).encode()
            self.client.put_object(Bucket=self.bucket, Key=key, Body=body, IfMatch=self._etag)
        except ClientError:
            pass
        self._key = None
        self._etag = None


def scrape_output_shows_unreachable_site(output_path):
    """Shells out to import-summary.sh's own matcher rather than re-deriving the marker list
    in Python -- PLAN-scraper-execution-migration.md's rule 1: a judgement call lives in one
    place, sourced, not copied twice where it can drift.

    pm-review's point stands and is only partially answered here: a missing bash, a missing
    or broken import-summary.sh, and a genuine "no marker found" all produce the same nonzero
    exit from this `&&` chain. Fully distinguishing them needs a change to import-summary.sh's
    own contract (a distinct exit code for "could not even check"), which is out of scope for
    this PR -- that file is shared with run-scrape.sh and changing its contract belongs with
    whoever owns it. The proportionate fix here is to stop swallowing the difference silently:
    surface stderr when the exit was nonzero, so a broken environment is visible in the log
    even though it is still classified as "not unreachable" today.
    """
    result = subprocess.run(
        ["bash", "-c", 'source "$1"/import-summary.sh && scrape_output_shows_unreachable_site "$2"',
         "_", str(REPO_ROOT), output_path],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0 and result.stderr.strip():
        print(f"WARNING: unreachable-site check exited {result.returncode}: {result.stderr.strip()}",
              file=sys.stderr)
    return result.returncode == 0


def _scrape_output_shows_no_op(output_path):
    """OPEN-244/OPEN-152: 'no objects returned from' is what openstates-core raises whenever a
    scraper yields nothing at all, which covers both "nothing changed since the incremental
    cutoff" (benign) and "the site could not be read" (a real failure) -- so this alone is
    necessary but not sufficient to call a run a no-op. The caller must also confirm
    scrape_output_shows_unreachable_site() is False first, exactly mirroring run-scrape.sh's
    own precedence (run-scrape.sh:1030-1039) -- that ordering is what OPEN-152 exists to
    enforce, after a WAF-blocked MI run once recorded `ok:0:0:0` and silently advanced its
    watermark past a window it never actually examined."""
    with open(output_path, encoding="utf-8", errors="replace") as f:
        return "no objects returned from" in f.read()


# What openstates-core's JurisdictionScraper writes on EVERY run before any named scraper
# (cli/update.py do_scrape; scrape/jurisdiction.py): the jurisdiction and its organizations.
# They are present even when the bills scraper returned nothing, so they are not "data".
_ALWAYS_WRITTEN_PREFIXES = ("jurisdiction_", "organization_")


def _scrape_wrote_data(out_dir):
    """OPEN-592: whether this scrape wrote any object file beyond the jurisdiction/organization
    files os-update always writes -- i.e. a named scraper (bills, votes) produced something."""
    return any(p.is_file() and not p.name.startswith(_ALWAYS_WRITTEN_PREFIXES)
               for p in Path(out_dir).rglob("*"))


def parse_kv_args(argv):
    """`key=value` pairs, order-independent, per contract SS1. Anything without an "=" is a
    parse error -- this runner does not guess a caller's positional intent."""
    params = {}
    for arg in argv:
        if "=" not in arg:
            raise ValueError(f"expected key=value, got {arg!r}")
        k, v = arg.split("=", 1)
        params[k] = v
    return params


def emit_completion_record(*, status, mode, source, run_id, session=None, found=None,
                            duration_s=None):
    """Contract SS2's one JSON line. Deliberately omits new/updated/noop even on `ok` --
    those are what the LOAD measured, and this runner never loads (OPEN-201's own scope:
    "No load"). Contract SS2 itself anticipates the split: "found is not required to equal
    new + updated + noop -- the first counts what was collected, the others what the load
    made of it." A collect-only completion record is the case that clause was written for;
    it is called out explicitly in this ticket's PR rather than assumed, since SS2's "required
    when ok" line was written before the collect/load split existed."""
    record = {"source": source, "run_id": run_id, "mode": mode, "status": status}
    if session:
        record["session"] = session
    if found is not None:
        record["found"] = found
    if duration_s is not None:
        record["duration_s"] = duration_s
    print(json.dumps(record))


def touch_do_not_retry():
    flag = os.environ.get("DO_NOT_RETRY_FLAG")
    if flag:
        Path(flag).touch()


_RDS_SECRET_ENV = ("RDS_USERNAME", "RDS_PASSWORD")
_RDS_ADDRESS_ENV = ("RDS_HOST", "RDS_PORT", "RDS_DBNAME")


def apply_rds_task_secret(environ=None):
    """OPEN-633 (D2): builds DATABASE_URL from the task definition's own RDS secret, so ddp-sync
    no longer has to pass the full connection string (password included) as a launch variable,
    where it sits in ECS's task start records. The task definition's `secrets` inject
    RDS_USERNAME/RDS_PASSWORD from the RDS-managed secret (ECS reads it at each task start, so a
    rotation is picked up by the next task); its `environment` carries the fixed
    RDS_HOST/RDS_PORT/RDS_DBNAME -- the same split, and the same URL encoding, as ddp-sync's
    rds_credentials.resolve_rds_database_url() (the secret holds only username/password).

    A DATABASE_URL the launcher passed always wins, and then the secret is not even looked at:
    the switch is ddp-sync's `cloud_path.fargate.rds_from_task_secret`, which stops passing it.
    So giving the task definition the secret changes nothing by itself (pm-review: a bad secret
    must not break running archives before that switch is turned). Returns True when DATABASE_URL
    was built from the secret, False when one was passed or there is no secret. Raises ValueError
    (naming only the missing variables, never a value) for a half-configured secret or address
    with no passed DATABASE_URL -- that must fail loudly, not connect somewhere unintended."""
    from urllib.parse import quote

    env = os.environ if environ is None else environ
    if env.get("DATABASE_URL"):
        return False
    present = [k for k in _RDS_SECRET_ENV if env.get(k)]
    if not present:
        return False
    missing = [k for k in _RDS_SECRET_ENV + _RDS_ADDRESS_ENV if not env.get(k)]
    if missing:
        raise ValueError(f"RDS secret is set but {'/'.join(missing)} is not -- the task "
                         f"definition must carry all of {'/'.join(_RDS_SECRET_ENV + _RDS_ADDRESS_ENV)}")
    env["DATABASE_URL"] = (
        f"postgresql://{quote(env['RDS_USERNAME'], safe='')}:{quote(env['RDS_PASSWORD'], safe='')}"
        f"@{env['RDS_HOST']}:{env['RDS_PORT']}/{quote(env['RDS_DBNAME'], safe='')}"
    )
    return True


# OPEN-1467: how many days before the previous run's watermark a `start=` run still re-reads bills. A scraper that
# compares a bill's OWN last-action date with `start=` (fl, va, ut, az, wa, ok, wy, ak) skips a bill whose last action
# is older than the cutoff, but the legislature's list can show a bill days AFTER that action (Florida: filed 12-04,
# listed 12-06..12-09), so with only a 1-hour overlap a bill first listed after a later run's cutoff was skipped on
# every following run. 7 days covers the longest lag seen (Florida, about 5 days) and costs about half of 14
# (measured in the PR). A state overrides it with the optional `scrape.start_margin_days`; no key = this default.
DEFAULT_START_MARGIN_DAYS = 7
MAX_START_MARGIN_DAYS = 60  # the validator's bound; a bigger value is a typo (the full walk is the end of the scale)


def _valid_margin_days(value):
    """True for a whole number of days from 1 to MAX_START_MARGIN_DAYS (a bool is not one)."""
    return type(value) is int and 1 <= value <= MAX_START_MARGIN_DAYS


def _incremental_start_arg(ts_path, margin_days=DEFAULT_START_MARGIN_DAYS):
    """Reads a hydrated `.ts` file and returns a `start=<cutoff>` scrape parameter: the recorded
    watermark minus run-scrape.sh's one hour of overlap (run-scrape.sh:235-245), minus `margin_days`
    more (OPEN-1467), same format. Returns None if the file is absent or unparsable, in which case
    the caller falls back to a full run rather than guessing. A margin that is not a whole number of
    days from 1 to MAX_START_MARGIN_DAYS is never used as 0: it falls back to the default.
    """
    import datetime

    if not os.path.isfile(ts_path):
        return None
    if not _valid_margin_days(margin_days):
        print(f"WARNING: start margin {margin_days!r} is not a whole number of days from 1 to "
              f"{MAX_START_MARGIN_DAYS}; using {DEFAULT_START_MARGIN_DAYS} (OPEN-1467)", file=sys.stderr)
        margin_days = DEFAULT_START_MARGIN_DAYS
    try:
        last_run = open(ts_path).read().strip()
        dt = datetime.datetime.strptime(last_run, "%Y-%m-%dT%H:%M:%S")
        start = (dt - datetime.timedelta(hours=1, days=margin_days)).strftime("%Y-%m-%dT%H:%M:%S")
        return f"start={start}"
    except Exception:
        return None


# OPEN-501: the scraper module is "usa", the manifest's short code is "us" (the same override
# verify-jurisdiction's SCRAPER_MODULE_OVERRIDES and check-jurisdiction-drift.py's SYNC_SCRAPE_CODE carry).
_MANIFEST_CODE_FOR_SOURCE = {"usa": "us"}


def _manifest_code_and_entry(source, manifest_path=None):
    """(manifest code, the source's whole entry or None when it has none: a brand-new onboarding candidate).
    A manifest that does not load or validate raises -- never guess, for any state."""
    from validate_jurisdictions import code_for_scraper_module, load_and_validate

    path = manifest_path or str(REPO_ROOT / "jurisdictions.yaml")
    manifest, problems = load_and_validate(path)
    if problems:
        raise RuntimeError(f"the jurisdiction manifest ({path}) does not validate, so "
                           f"its scrape settings cannot be read: {problems[0]}")
    # OPEN-555: the entry whose scraper_module is this source; the table above is the fallback until step 4.
    code = code_for_scraper_module(source, manifest, _MANIFEST_CODE_FOR_SOURCE)
    return code, manifest.get(code)


def _manifest_scrape_entry(source, manifest_path=None):
    """The source's `scrape:` block from the manifest, or None when the source has no entry (a
    brand-new onboarding candidate). A manifest that does not load or validate raises -- never
    guess, for any state. Shared by scraper_takes_start() and scraper_has_votes()."""
    entry = _manifest_code_and_entry(source, manifest_path)[1]
    return None if entry is None else entry["scrape"]


def named_votes_source(source, manifest_path=None):
    """OPEN-1421: (manifest code, `votes.named_votes_source`) -- "legiscan" when this state's voter names come from
    LegiScan's weekly dataset (the fetch step runs before its scrape), else None. Read ONLY here, by the ETL
    (PLAN-state-specific-handling's binding rule: no downstream repo reads this key). A source with no entry, or an
    entry without the key, is None; a manifest that does not validate raises."""
    code, entry = _manifest_code_and_entry(source, manifest_path)
    return code, (entry or {}).get("votes", {}).get("named_votes_source")


def download_named_votes_people(code, staging, opener=urllib.request.urlopen):
    """OPEN-1457: the public people repo for the named-votes reader (`<CODE>_PEOPLE_DIR`), by the weekly refresh's own helper
    (cloud_people_refresh.download_people: plain HTTPS tarball, no credential, no git in the image). The reader needs the
    state's `legislature/` AND `retired/` folders (the seat-and-date lookup), so a tarball without both is a failure here, not a
    half-set directory. Returns the checkout root; raises on any problem."""
    import cloud_people_refresh  # lazy: it imports this module
    root, _commit = cloud_people_refresh.download_people(
        os.environ.get("PEOPLE_REPO", "Digital-Democracy-Project/people"), os.environ.get("PEOPLE_REF", "main"),
        os.path.join(staging, "people"), opener)
    for folder in ("legislature", "retired"):
        if not os.path.isdir(os.path.join(root, "data", code, folder)):
            raise FileNotFoundError(f"data/{code}/{folder}")
    return root


def fetch_named_votes_dataset(code, source, memory, staging, scrape_env, people_opener=urllib.request.urlopen):
    """OPEN-1421: the LegiScan fetch before the scrape (legiscan_dataset.py has the rules). Returns the environment the
    scraper runs with: `<CODE>_LEGISCAN_DATASET` names the zip and `<CODE>_PEOPLE_DIR` the people checkout, both or neither
    (OPEN-1457: the reader refuses a dataset without the checkout, which would end the scrape). The checkout is fetched first,
    so a failure there costs no LegiScan call. A failed fetch or download only costs the names: any failure anywhere in this
    step is reported by class name and the scrape runs without them, never failing the run."""
    scrape_env = dict(scrape_env)
    prefix = code.upper()
    # scrape_env starts as a copy of the task's own environment: a value an operator left there must not survive a failure
    scrape_env.pop(f"{prefix}_LEGISCAN_DATASET", None)
    scrape_env.pop(f"{prefix}_PEOPLE_DIR", None)
    try:
        try:
            people_dir = download_named_votes_people(code, staging, people_opener)
        except Exception as exc:
            print(f"LegiScan named votes ({code}): the people files could not be fetched ({type(exc).__name__}); scraping "
                  f"WITHOUT voter names (counts only) (OPEN-1457)", file=sys.stderr)
            return scrape_env
        result = legiscan_dataset.fetch_dataset(code, memory, source, staging, os.environ)
        for line in legiscan_dataset.report_lines(code, result):
            print(f"{line} (OPEN-1421)", file=sys.stderr)
        if result.status != "failed":
            scrape_env[f"{prefix}_LEGISCAN_DATASET"] = result.zip_path
            scrape_env[f"{prefix}_PEOPLE_DIR"] = people_dir
    except Exception as exc:  # fetch_dataset does not raise; a belt for the one rule that matters
        scrape_env.pop(f"{prefix}_LEGISCAN_DATASET", None)
        scrape_env.pop(f"{prefix}_PEOPLE_DIR", None)
        try:
            print(f"LegiScan named votes ({code}): fetch failed (unexpected {type(exc).__name__}); scraping WITHOUT "
                  f"voter names (counts only) (OPEN-1421)", file=sys.stderr)
        except Exception:
            pass
    return scrape_env


def scraper_takes_start(source, manifest_path=None):
    """OPEN-501: whether this source's bills scraper may be handed `start=`, read from the
    manifest's `scrape.start_filter` (probe gate B records it for every new state). A scraper
    without a start parameter crashes on the "unexpected keyword argument 'start'" that hit
    Pennsylvania's second run (OPEN-500), so a `false` here makes every run an honest full one.

    A source absent from the manifest keeps today's behaviour (True), the same rule as
    verify-jurisdiction's fargate_refusal(): a brand-new onboarding candidate has no entry yet.
    A manifest that does not load or validate raises -- never guess, for any state.
    """
    scrape = _manifest_scrape_entry(source, manifest_path)
    return True if scrape is None else scrape["start_filter"]


def scraper_start_margin_days(source, manifest_path=None):
    """OPEN-1467: how many days before the watermark this source's incremental run starts, from the
    manifest's optional `scrape.start_margin_days`; DEFAULT_START_MARGIN_DAYS when the source has no
    entry or no such key. The validator refuses a bad value, but this never trusts it: a value that is
    not a whole number of days from 1 to MAX_START_MARGIN_DAYS also gives the default, never 0.
    A manifest that does not load or validate raises, as for the other readers."""
    scrape = _manifest_scrape_entry(source, manifest_path)
    value = None if scrape is None else scrape.get("start_margin_days")
    return DEFAULT_START_MARGIN_DAYS if not _valid_margin_days(value) else value


def scraper_has_votes(source, manifest_path=None):
    """OPEN-592: whether to ask os-update for this source's SEPARATE `votes` scraper too, read
    from the manifest's `scrape.votes_scraper` (probe gate B records it; Oregon's votes come
    only from scrapers/or/votes.py). run-scrape.sh auto-detected this on the Mac (OPEN-50);
    without it every cloud run of such a state collects no votes at all.

    A source absent from the manifest keeps today's behaviour (False: bills only). Asking for
    `votes` from a state that registers none fails the whole run ("no such scraper"), so this
    never guesses True. A manifest that does not load or validate raises.
    """
    scrape = _manifest_scrape_entry(source, manifest_path)
    return False if scrape is None else scrape["votes_scraper"]


# OPEN-887: a plain-text lookup that answers with the caller's own address (the same service OPEN-892 uses for Oklahoma)
EGRESS_LOOKUP_URL = "https://api.ipify.org"
PROBE_TIMEOUT_S = 10


def _egress_address(timeout=PROBE_TIMEOUT_S):
    """The public address this task's requests leave from, as a lookup service sees it; "unknown (<ErrorName>)" when
    it cannot be read."""
    try:
        with urllib.request.urlopen(EGRESS_LOOKUP_URL, timeout=timeout) as resp:
            address = resp.read(64).decode().strip()
        ipaddress.ip_address(address)
        return address
    except Exception as e:  # a lookup is information, never a reason to stop
        return f"unknown ({type(e).__name__})"


def _connect_result(url, timeout=PROBE_TIMEOUT_S):
    """One connect test: open a TCP connection to the url's host and close it again (no request is sent). Returns
    "host:port ok 0.21s" or "host:port FAILED TimeoutError after 10.0s"."""
    parts = urlsplit(url)
    port = parts.port or (80 if parts.scheme == "http" else 443)
    started = time.monotonic()
    try:
        socket.create_connection((parts.hostname, port), timeout=timeout).close()
    except Exception as e:
        return f"{parts.hostname}:{port} FAILED {type(e).__name__} after {time.monotonic() - started:.1f}s"
    return f"{parts.hostname}:{port} ok {time.monotonic() - started:.2f}s"


PROBE_SECOND_TIMEOUT_S = 5


def _dns_result(url):
    """OPEN-968: what the task's resolver answers for the url's host: "host -> a, b (0.01s)" (up to four distinct
    addresses), "host FAILED gaierror after 0.0s", or "host FAILED no answer after 5s". One lookup, no request. The
    lookup runs in a daemon thread that is given PROBE_SECOND_TIMEOUT_S, so a stalled resolver cannot hold up the start
    of the collection (a lookup has no timeout of its own); the stuck thread is left behind and dies with the task."""
    host = urlsplit(url).hostname
    started = time.monotonic()
    box = {}

    def lookup():
        try:
            box["infos"] = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
        except Exception as e:
            box["error"] = e

    thread = threading.Thread(target=lookup, daemon=True)
    thread.start()
    thread.join(PROBE_SECOND_TIMEOUT_S)
    took = time.monotonic() - started
    if thread.is_alive():
        return f"{host} FAILED no answer after {took:.0f}s"
    if "error" in box:
        return f"{host} FAILED {type(box['error']).__name__} after {took:.1f}s"
    addresses = list(dict.fromkeys(info[4][0] for info in box["infos"]))[:4]
    return f"{host} -> {', '.join(addresses)} ({took:.2f}s)"


def _second_connect_result(url):
    """OPEN-968: the second, different connect test: the same host on the other well-known port (80 for an https
    host, 443 for an http one), so a drop on one port only (or a slow first connect) shows. One attempt, shorter wait
    (socket.create_connection applies that wait to EACH address the host resolves to, as the first test does)."""
    parts = urlsplit(url)
    other = 443 if parts.scheme == "http" else 80
    return _connect_result(f"{'https' if other == 443 else 'http'}://{parts.hostname}", PROBE_SECOND_TIMEOUT_S)


def log_connection_probe(source, manifest_path=None):
    """OPEN-887: at the start of a collection task, print ONE line with the public address this task leaves from and a
    connect test (with timing) to each of the state's `scrape.probe_urls` from the manifest, so a run that then times
    out says what it could see. Information only: it never raises and never changes the run (each step waits at most
    PROBE_TIMEOUT_S on the socket; a slow DNS answer can take longer, as it would for the scraper too), so a state without
    probe_urls prints just the address, and a manifest that cannot be read prints that. No rotation, no retry."""
    try:
        scrape = _manifest_scrape_entry(source, manifest_path)
        urls = (scrape or {}).get("probe_urls") or []
        tests = "; ".join(_connect_result(u) for u in urls) or "no probe_urls in the manifest"
        line = f"PROBE {source}: egress address {_egress_address()}; connect: {tests}"
        if urls:  # OPEN-968: the DNS answer and a second connect test per host (after the first tests, same one line)
            line += "; dns: " + "; ".join(_dns_result(u) for u in urls)
            line += "; second test: " + "; ".join(_second_connect_result(u) for u in urls)
    except Exception as e:
        line = f"PROBE {source}: not run ({type(e).__name__}: {e})"
    try:
        print(line, file=sys.stderr, flush=True)
    except Exception:  # even a log line that cannot be written must not stop the collection
        pass


IMAGE_COMMIT_FILES = (("scrapers", "/opt/openstates-scrapers/DDP_SCRAPERS_COMMIT"),
                      ("core", "/opt/openstates-core/DDP_CORE_COMMIT"))


def log_scraper_image(files=IMAGE_COMMIT_FILES):
    """OPEN-1478: at the start of a collection task, print ONE line naming the commits the image carries (the two files
    the Dockerfile writes), so a failed run can be tied to its image from the task's own log:
    `scraper image: scrapers=<sha> core=<sha>`. A file that is missing, unreadable or empty reads `unknown`. Information
    only: it never raises and never changes the run. No environment variable: the files are the record."""
    try:
        parts = []
        for name, path in files:
            try:
                with open(path) as f:
                    value = f.read().strip()
            except Exception:
                value = ""
            parts.append(f"{name}={value.split()[0] if value else 'unknown'}")
        print("scraper image: " + " ".join(parts), file=sys.stderr, flush=True)
    except Exception:  # even a log line that cannot be written must not stop the collection
        pass


def derive_scrape_key(source, params):
    """Distinguishes different scrape targets that share one jurisdiction so their watermarks
    and OPEN-203 import locks never collide -- found missing during OPEN-191's Fargate
    rehearsal (2026-08-29/30): USA's `session=119 chamber=lower` and `session=119 chamber=upper`
    both derived the bare `usa_119` key (session-only), so upper silently hydrated lower's
    watermark and ran "incremental" against a cutoff from a chamber it had never actually
    collected, producing zero objects and a hard `ScrapeError`. run-scrape.sh's own SCRAPE_KEY
    (run-scrape.sh:82) already folds every key=value param into the key for exactly this reason.

    Backward compatible with every key already persisted in S3: a single `session` param with
    nothing else still derives the existing `{source}_{session}` form (e.g. `fl_2026`), and no
    params at all still derives bare `source` -- neither format changes here.
    """
    session = params.get("session")
    extra = {k: v for k, v in params.items() if k != "session"}
    if not session and not extra:
        return source
    parts = [source]
    if session:
        parts.append(session)
    values = [(k, v) for k, v in sorted(extra.items())]
    plain = "_".join(parts + [v for _, v in values])
    # SYNC-275: a long `bill_no=` list (Michigan's 254-bill entries) would make the key, which is also a file name
    # (`<key>.imported` plus a download suffix, 255-byte limit) and an S3 key (1,024-byte limit), too long. Only such a
    # key changes; every key of MAX_PLAIN_KEY_LEN characters or fewer stays exactly as it always was.
    if len(plain.encode("utf-8")) > MAX_PLAIN_KEY_LEN and any(k == "bill_no" for k, _ in values):
        values = [(k, fold_bill_no(v) if k == "bill_no" else v) for k, v in values]
        return "_".join(parts + [v for _, v in values])
    return plain


# SYNC-275. The longest key (in UTF-8 bytes, the file name limit's unit) that is still used as is: 230 + `.imported` (9) + the download's temporary suffix
# (`.fetch.<pid>`, about 12) stays under the 255-byte file name limit, so any key that works today is unchanged. The
# S3 key adds `<prefix>/<source>/<key>/<key>.ts` (the key twice), about 2 x 230 + 30 = 490, under 1,024. ddp-sync's
# `loader_lock_key` (ddp_sync/pipelines/cloud_scrape_trigger.py) mirrors this function and these two numbers: change
# them together, and keep the golden table in both repos' tests equal.
MAX_PLAIN_KEY_LEN = 230


def fold_bill_no(value):
    """A long `bill_no` value as `<first>-<last>-n<count>-<12 hex>`: the first and last bill (each cut to 16 characters,
    anything outside letters, digits, `.`, `_`, `-` turned into `_`), the number of bills, and the first 12 hex digits
    of the SHA-256 of the EXACT original string (UTF-8), so the same list always gives the same key and a different
    list or order a different one. About 40 characters for any list."""
    items = [i for i in value.split(",") if i]
    clean = lambda i: re.sub(r"[^A-Za-z0-9._-]", "_", i[:16])
    first, last = (clean(items[0]), clean(items[-1])) if items else ("none", "none")
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]
    return f"{first}-{last}-n{len(items)}-{digest}"


def main(argv, s3_client=None):
    if len(argv) < 1:
        print("usage: cloud_collector.py <source-id> [key=value ...]", file=sys.stderr)
        return 1
    source, kv_argv = argv[0], argv[1:]
    started = time.time()
    run_id = os.environ.get("RUN_ID") or f"{source}-{uuid.uuid4().hex[:12]}"

    try:
        params = parse_kv_args(kv_argv)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id)
        return 1

    # SYNC-181: `full=true` asks for a full collection (no `start=` cutoff) even when a watermark exists: the re-import
    # of a whole session (ddp-sync's `/trigger/openstates-scrape/<state>?full=true`). It is this runner's own word: it
    # is never handed to the scraper and is not part of the run's key, so the watermark the run writes is the session's
    # ordinary one and the next nightly continues from it.
    full = params.pop("full", None)
    if full not in (None, "true"):
        print(f"ERROR: full must be 'true' when given, got {full!r}", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id)
        return 1
    session = params.get("session")
    scrape_key = derive_scrape_key(source, params)

    try:
        bucket = os.environ["MEMORY_BUCKET"]
    except KeyError:
        print("ERROR: MEMORY_BUCKET is required", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                session=session)
        return 1

    client = s3_client or boto3.client("s3")
    prefix = os.environ.get("MEMORY_PREFIX", "")
    try:
        memory = S3Memory(client, bucket, prefix)
    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                session=session)
        return 1

    # OPEN-187: acquired before anything else touches memory or the source site, released in
    # `finally` regardless of how _collect() exits. Keyed on `source` alone, matching
    # run-scrape.sh's local lock (OPEN-154) -- see SourceLock's own docstring for why.
    lock = SourceLock(client, bucket, prefix, holder=run_id)
    try:
        acquired = lock.acquire(source)
    except LockUnavailable as e:
        print(f"ERROR: {e}", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                session=session)
        touch_do_not_retry()
        return EXIT_DO_NOT_RETRY
    if not acquired:
        # Same classification run-scrape.sh's local lock uses for the identical situation
        # (OPEN-154): `failed`, not `unreachable` -- the source was never asked -- and
        # EXIT_DO_NOT_RETRY so a retrying wrapper does not collide again on every attempt.
        print(f"ERROR: another run of {source} already holds the lock -- refusing to start "
              f"a second one (OPEN-187)", file=sys.stderr)
        emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                session=session)
        touch_do_not_retry()
        return EXIT_DO_NOT_RETRY

    # pm-review: every setup/publish failure must still leave a completion record, matching
    # run-scrape.sh's EXIT-trap guarantee (contract SS2 -- "no record" is reserved for the
    # runner dying outright, not an ordinary exception this process could have reported).
    # A bare `except Exception` at the top level is the Python analogue of that trap: it can
    # only fire once, after which the crash is re-raised so the exit code still reflects it.
    try:
        try:
            return _collect(source, scrape_key, session, params, run_id, started, memory, force_full=full == "true")
        except Exception:
            print(f"ERROR: unhandled exception during {source} collection", file=sys.stderr)
            emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                    session=session)
            raise
    finally:
        lock.release(source)


def _watermark_text(started):
    """SYNC-227: the watermark a run sets is the time its collect STARTED (UTC, the format every writer uses), not the time it ended.
    The next incremental run covers everything from that cutoff, so a bill read early in a long walk and changed later in the same walk
    is still inside the next window. The window is larger by the length of the collect, never smaller."""
    return datetime.datetime.utcfromtimestamp(started).strftime("%Y-%m-%dT%H:%M:%S")


def _collect(source, scrape_key, session, params, run_id, started, memory, force_full=False):
    with tempfile.TemporaryDirectory() as staging:
        last_run_dir = os.path.join(staging, "last-run")
        cache_dir = os.path.join(staging, "cache")
        os.makedirs(last_run_dir, exist_ok=True)

        try:
            if source == "mi":
                fetched = memory.hydrate_cache(source, cache_dir, _MI_BASELINE_GLOB)
                if not fetched:
                    # LESSONS.md SS5: refuse rather than seed from the site. This is a hard
                    # input, not an optimisation -- see scraper-memory.sh's own header note.
                    print(
                        "ERROR: Michigan's last-action baseline is missing from the memory "
                        "store -- refusing to run incrementally rather than seeding from the "
                        "site (LESSONS.md SS5)",
                        file=sys.stderr,
                    )
                    emit_completion_record(status="failed", mode="full", source=source,
                                            run_id=run_id, session=session)
                    touch_do_not_retry()
                    return EXIT_DO_NOT_RETRY

                # OPEN-188: a bare run (no usable published cookie) must be impossible by
                # construction, not convention -- exactly what produced the block and the
                # laundered "measured zero" on 2026-08-24 (OPEN-152/OPEN-153). Refuses loudly
                # on anything short of a fresh, parsed cookie file, rather than falling
                # through to a local mint attempt (this runner deliberately never mints its
                # own -- see _MI_WAF_COOKIE_GLOB's own comment) or proceeding cookie-less.
                cookie_fetched = memory.hydrate_cache(source, cache_dir, _MI_WAF_COOKIE_GLOB)
                if not cookie_fetched or not _mi_waf_cookies_are_fresh(
                    cache_dir, _MI_WAF_COOKIE_GLOB, time.time(),
                    _MI_WAF_COOKIE_MIN_FRESHNESS_SECONDS,
                ):
                    print(
                        "ERROR: no fresh published Michigan WAF cookie in the memory store "
                        "-- refusing to attempt a bare run (OPEN-188)",
                        file=sys.stderr,
                    )
                    # `failed`, not `unreachable`: the source was never asked. Retryable
                    # (no touch_do_not_retry/EXIT_DO_NOT_RETRY) -- unlike the baseline case
                    # above, this is expected to self-heal at the mac's own next scheduled
                    # publish tick (mi_cookie_publish.py, default every 6h), not something an
                    # operator has to intervene on.
                    emit_completion_record(status="failed", mode="full", source=source,
                                            run_id=run_id, session=session)
                    return 1
                age = _mi_waf_cookie_minted_age_seconds(cache_dir, _MI_WAF_COOKIE_GLOB, time.time())
                print(
                    "Michigan WAF cookie: minted "
                    + (f"{age / 3600:.1f} h ago" if age is not None
                       else "at an unknown time (no minted_at recorded)")
                    + " (OPEN-232)",
                    file=sys.stderr,
                )

            found_watermark = memory.hydrate_markers(source, scrape_key, last_run_dir)
        except MemoryUnavailable as e:
            print(f"ERROR: {e} -- refusing to run rather than assuming a first-ever run "
                  f"(OPEN-181/contract SS4)", file=sys.stderr)
            emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                    session=session)
            return 1

        # OPEN-609: a scraper's catch-up record (Massachusetts: the last whole run's bill and hearing lists). Optional,
        # unlike Michigan's baseline: a scraper without it reads every bill, as before, so a store that cannot be read
        # here costs a full run, not the run.
        try:
            memory.hydrate_cache(source, cache_dir, _catchup_glob(source))
        except MemoryUnavailable as e:
            print(f"WARNING: {e} -- {source} reads every bill this run (OPEN-609)", file=sys.stderr)

        # OPEN-501: a scraper that takes no `start=` always runs full, watermark or not. The
        # watermark is still written below, so nothing else about the run changes.
        try:
            takes_start = scraper_takes_start(source)
            has_votes = scraper_has_votes(source)
            margin_days = scraper_start_margin_days(source)
            named_code, named_source = named_votes_source(source)
        except RuntimeError as e:
            print(f"ERROR: {e} -- not scraping {source} (OPEN-501/OPEN-592)", file=sys.stderr)
            emit_completion_record(status="failed", mode="full", source=source, run_id=run_id,
                                    session=session)
            return 1
        mode = "incremental" if found_watermark and takes_start and not force_full else "full"

        # pm-review: a hydrated `.imported` describes what the LAST *import* did. This runner
        # never imports, so it has nothing new to say about it -- carrying the stale file
        # forward and republishing it below would leave next run's `.imported` describing a
        # collection it has no relationship to. Drop it; the load step (OPEN-190/203) is what
        # writes the next real one.
        stale_imported = os.path.join(last_run_dir, f"{scrape_key}.imported")
        if os.path.isfile(stale_imported):
            os.remove(stale_imported)

        # pm-review's most substantive finding: the hydrated watermark was never actually
        # handed to the scraper, so "incremental" was a label with no effect. Mirrors
        # run-scrape.sh's own derivation (run-scrape.sh:233-245) exactly -- one hour of
        # overlap, same format -- via the *hydrated* `.ts` this process just fetched, not a
        # local file left over from some other run.
        start_arg = (_incremental_start_arg(os.path.join(last_run_dir, f"{scrape_key}.ts"), margin_days)
                     if mode == "incremental" else None)

        # OPEN-887: before the scraper starts, so a run that dies on its first request still says what it saw
        log_connection_probe(source)
        log_scraper_image()  # OPEN-1478: which image this run is

        os.makedirs(cache_dir, exist_ok=True)
        out_dir = os.path.join(staging, "scraped")
        os.makedirs(out_dir, exist_ok=True)
        scrape_output = os.path.join(staging, "scrape_output.log")

        cmd = [os.environ.get("OS_UPDATE", "os-update"), source, "--scrape", "bills"]
        for k, v in params.items():
            cmd.append(f"{k}={v}")
        if start_arg:
            cmd.append(start_arg)
        # OPEN-592: `votes` goes AFTER every k=v (session=, start=), exactly as run-scrape.sh
        # places $VOTES_SCRAPER (OPEN-50): os-update attaches each k=v to the most recently
        # named scraper (openstates-core cli/update.py), so `votes` earlier would hand `start=`
        # to the votes scraper (which takes none) and strip it off `bills`. For the same reason
        # the votes scraper gets its own `session=` (and only that: never `start=`, and no other
        # bills argument such as usa's chamber=) -- without it, it falls back to every ACTIVE
        # session, so a backfill of an older session would collect the current session's votes.
        if has_votes:
            cmd.append("votes")
            if session:
                cmd.append(f"session={session}")
        # --cachedir is what makes Michigan's hydrated baseline reachable by mi/bills.py
        # itself (run-scrape.sh's own DIR_FLAGS, run-scrape.sh:512) -- without it the baseline
        # this function just fetched from S3 sits in a directory the scraper never looks in.
        cmd += ["--cachedir", cache_dir, "--datadir", out_dir]

        # --cachedir alone does NOT make the hydrated mi_waf_cookies.json reachable by
        # MI_COOKIE_PROVIDER: that's a module-level singleton in openstates-core's
        # mi_cookies.py built as `CookieProvider(cache_path=os.path.join(settings.CACHE_DIR,
        # ...))` at *import* time, and that import happens (via get_jurisdiction()) before
        # update.py's own override_settings() context manager ever applies --cachedir's value
        # to settings.CACHE_DIR. By the time the override lands, the singleton's cache_path is
        # already baked in against the old value. settings.py's CACHE_DIR, in turn, is seeded
        # from the CACHE_DIR *environment* variable at settings-module import time -- so
        # setting it in the subprocess's own environment (rather than relying on --cachedir)
        # is what actually reaches the singleton before it's constructed. Found by tracing
        # through cookie_provider.py -> mi_cookies.py -> update.py's override_settings/
        # get_jurisdiction ordering after a real run showed _read_cache() missing a cookie
        # file that was hydrated to the right directory on disk.
        scrape_env = dict(os.environ, CACHE_DIR=cache_dir)
        # OPEN-1421: no scraper has any use for the LegiScan key (only the fetch step below reads it, from os.environ), so no
        # scraper of any state is handed it, whether or not this state fetches.
        scrape_env.pop(legiscan_dataset.KEY_ENV, None)

        # OPEN-1421: a state whose voter names come from LegiScan gets its weekly dataset fetched here, just before
        # the scrape (one run, not two passes). Its failure never fails the scrape: it only costs the names.
        if named_source == "legiscan":
            scrape_env = fetch_named_votes_dataset(named_code, source, memory, staging, scrape_env)

        # Streamed line-by-line to stderr as it's produced, not buffered to a file and only
        # printed afterward. A buffer-then-print (even one printed unconditionally rather than
        # only on failure) is still invisible to CloudWatch for a run an operator has to
        # `ecs stop-task`: SIGTERM has no handler here, so the process dies inside
        # subprocess.run() before any code after it ever executes, and everything the scraper
        # had already logged is lost with the container. Found the hard way twice in one
        # session -- once on a run that succeeded quietly (the MI cookie test: nothing but the
        # final completion record, no way to see whether the cache was actually read), once on
        # a run that had to be killed after running far longer than expected (no evidence of
        # what it had been doing at all). Streaming means whatever ran before a kill already
        # reached CloudWatch, since the awslogs driver ships stdout/stderr continuously rather
        # than only at container exit.
        with open(scrape_output, "w") as f:
            proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                     env=scrape_env, text=True, bufsize=1)
            for line in proc.stdout:
                f.write(line)
                print(line, end="", file=sys.stderr)
            proc.wait()

        duration_s = int(time.time() - started)

        if proc.returncode != 0 and scrape_output_shows_unreachable_site(scrape_output):
            # OPEN-53: retrying a block makes it worse. Terminal, not retryable.
            print(f"ERROR: {source} appears unreachable", file=sys.stderr)
            emit_completion_record(status="unreachable", mode=mode, source=source,
                                    run_id=run_id, session=session, duration_s=duration_s)
            touch_do_not_retry()
            return EXIT_DO_NOT_RETRY

        # OPEN-244: mirrors run-scrape.sh's finish_no_op() (run-scrape.sh:841-870, invoked at
        # run-scrape.sh:1030-1039). An incremental run whose scraper output shows "no objects
        # returned from" -- once the unreachable check above has already ruled out a WAF
        # block/site-down masquerading as the same message -- is a genuine, benign no-op:
        # nothing changed since the watermark, not a failure to collect. Watermark and count
        # still advance and memory still persists, exactly as a successful found=0 run would,
        # so the next incremental run doesn't re-collect a window this one already covered
        # (OPEN-181's "memory advances on every successful run" requirement).
        # OPEN-592: os-update runs `bills` before `votes` and stops at the first scraper that
        # returns nothing, so "no objects returned from" alone does not say WHICH scraper was
        # empty. If the run already wrote bill (or vote) files, the empty one was the votes
        # scraper: that is not a no-op -- treating it as one would advance the watermark past
        # bills this run collected and publish an empty manifest, losing them for good. It
        # falls through to the failure branch below instead (watermark unchanged, so the next
        # run collects the same bills again).
        if (proc.returncode != 0 and mode == "incremental"
                and _scrape_output_shows_no_op(scrape_output)
                and not _scrape_wrote_data(out_dir)):
            print(f"{source}: no new objects since cutoff (no-op)", file=sys.stderr)
            with open(os.path.join(last_run_dir, f"{scrape_key}.count"), "w") as f:
                f.write(f"0:{mode}")
            # SYNC-226: the watermark is staged with this run and published by cloud_loader.py after a good import
            work_prefix = os.environ.get("WORKING_TIER_PREFIX", "working-tier")
            memory.stage_watermark(work_prefix, source, run_id, scrape_key,
                                   _watermark_text(started), os.path.join(staging, "pending"))
            memory.persist_markers(source, scrape_key, last_run_dir, include_ts=False)

            # OPEN-245: cloud_loader.py (OPEN-190) treats the ABSENCE of a manifest as "this
            # run never finished" and refuses to load -- correct for a genuinely missing run,
            # wrong for a no-op that legitimately has nothing to load. Before this fix, a no-op
            # exited 1 here, so run_cloud_scrape() never even reached the load step; now it
            # exits 0, so the loader needs its own authorizing signal. Publishing an
            # empty-objects manifest, in the exact same shape/location the success path below
            # writes, gives it that signal for free: cloud_loader.py's existing
            # _validate_manifest()/_fetch_run_objects() already handle an empty `objects` list
            # cleanly, and os-update --import against an empty --datadir already imports zero
            # bills and exits 0 (confirmed against openstates-core: import_directory() globs
            # for files and import_data() with an empty iterable just returns a zeroed report).
            marker_path = os.path.join(staging, "manifest.json")
            with open(marker_path, "w") as f:
                json.dump({"run_id": run_id, "source": source, "objects": []}, f)
            memory.store(marker_path, f"{work_prefix}/{source}/{run_id}/_manifest.json")

            emit_completion_record(status="ok", mode=mode, source=source, run_id=run_id,
                                    session=session, found=0, duration_s=duration_s)
            return 0

        if proc.returncode != 0:
            if _scrape_output_shows_no_op(scrape_output) and _scrape_wrote_data(out_dir):
                print(f"ERROR: {source}: a scraper after bills returned no objects (os-update "
                      f"stopped there), so the bills it collected are not published and the "
                      f"watermark stays put (OPEN-592)", file=sys.stderr)
            print(f"ERROR: {source} scrape failed, exit {proc.returncode}", file=sys.stderr)
            emit_completion_record(status="failed", mode=mode, source=source, run_id=run_id,
                                    session=session, duration_s=duration_s)
            return 1

        found = sum(1 for p in Path(out_dir).rglob("*") if p.is_file())

        # Write the watermark and its count locally first, exactly as run-scrape.sh does
        # (run-scrape.sh:1181-1182) -- persist_markers only ever publishes what already
        # exists on disk, and nothing else in this collect-only run creates these files.
        # No `.imported` marker: that describes an IMPORT outcome, and this runner never
        # loads (see emit_completion_record's note on new/updated/noop).
        # SYNC-226: the watermark is NOT published here. It is staged with this run below and cloud_loader.py publishes it after a
        # good import, so a load that fails after this collect leaves the old watermark and the next run covers the same window again.
        # SYNC-227: and its value is when this collect STARTED, not now.
        watermark_value = _watermark_text(started)
        with open(os.path.join(last_run_dir, f"{scrape_key}.count"), "w") as f:
            f.write(f"{found}:{mode}")

        work_prefix = os.environ.get("WORKING_TIER_PREFIX", "working-tier")
        manifest = []
        for p in sorted(Path(out_dir).rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(out_dir)
            object_key = f"{work_prefix}/{source}/{run_id}/{rel}"
            memory.store(str(p), object_key)
            manifest.append(object_key)

        # Memory published BEFORE the completion marker -- reordered per pm-review. The marker
        # is what OPEN-190's loader treats as authorising a load; if it were visible before
        # memory finished publishing and persist_markers then failed, a loader could load this
        # run while the NEXT collection still starts from the old watermark (full, not
        # incremental) -- disagreeing with what was actually loaded. Cache-resident memory
        # first, watermark last, exactly as scraper-memory.sh established.
        memory.persist_cache(source, cache_dir, _MI_BASELINE_GLOB)
        memory.stage_watermark(work_prefix, source, run_id, scrape_key, watermark_value, os.path.join(staging, "pending"))
        memory.persist_markers(source, scrape_key, last_run_dir, include_ts=False)

        # The completion marker, written LAST of all, after every object it names -- including
        # memory -- is durable (PLAN-scraper-execution-migration.md SS3, "the handoff
        # contract"). A marker visible before that is incomplete, not small.
        marker_path = os.path.join(staging, "manifest.json")
        with open(marker_path, "w") as f:
            json.dump({"run_id": run_id, "source": source, "objects": manifest}, f)
        memory.store(marker_path, f"{work_prefix}/{source}/{run_id}/_manifest.json")

        # OPEN-609 (review 21038): the catch-up record is saved LAST, after the watermark and the completion marker.
        # A record saved ahead of a run that then fails to publish would tell the next run that bills it never
        # delivered were already seen. Saved last, a failure leaves the OLDER record, so the next run compares with
        # older lists and reads more bills, never fewer; the published run stands.
        try:
            memory.persist_cache(source, cache_dir, _catchup_glob(source))
        except Exception as e:
            print(f"WARNING: could not save {source}'s catch-up record ({e}); the next run compares with the "
                  f"older one (OPEN-609)", file=sys.stderr)

        emit_completion_record(status="ok", mode=mode, source=source, run_id=run_id,
                                session=session, found=found, duration_s=duration_s)
        return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
