"""
Tests for cloud_archiver.py (OPEN-192, Phase 3 of the scraper-execution migration).

Reuses `FakeS3Client` from test_cloud_collector.py rather than reimplementing it -- same
in-memory S3 stand-in, same reasoning for why it exists (S3Memory/SourceLock call boto3's
high-level methods, not the raw operations botocore.stub.Stubber matches).
"""

import json
import os
import stat
import sys
import time

import pytest
from botocore.exceptions import ClientError

sys.path.insert(0, os.path.dirname(__file__))
import cloud_archiver as ca
from test_cloud_collector import _RDS_SECRET, _RDS_SECRET_URL, FakeS3Client


# ── parse_summary_line: the one place this file reads the archiver's own output ────────────

def test_parse_summary_line_extracts_all_counts():
    output = (
        "some log noise\n"
        "fl: 12 bills checked | fetched=8 skipped=4 archived=8 fetch_errors=0 blocked=0 "
        "extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=8 s3_unverified=0 "
        "persist_errors=0\n"
    )
    counts = ca.parse_summary_line(output)
    assert counts == {
        "state": "fl", "checked": 12, "fetched": 8, "skipped": 4, "archived": 8,
        "fetch_errors": 0, "blocked": 0, "extract_errors": 0, "conflicts": 0,
        "concurrent_writes": 0, "s3_verified": 8, "s3_unverified": 0,
        "persist_errors": 0,
    }


def test_parse_summary_line_returns_none_when_absent():
    # e.g. a crash before the archiver printed anything, or the WAF-abort line, which has a
    # different shape ("fl: aborted -- ...") and is deliberately not matched.
    assert ca.parse_summary_line("fl: aborted -- sustained WAF block\n") is None
    assert ca.parse_summary_line("") is None


def test_parse_summary_line_extracts_persist_errors():
    """OPEN-263: persist_errors is the newest field, appended at the end -- confirms it's
    actually captured, not just tolerated as trailing text the regex ignores."""
    output = (
        "mi: 3 bills checked | fetched=3 skipped=0 archived=0 fetch_errors=0 blocked=0 "
        "extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=0 s3_unverified=0 "
        "persist_errors=3\n"
    )
    assert ca.parse_summary_line(output)["persist_errors"] == 3


def test_parse_summary_line_defaults_persist_errors_to_zero_on_a_pre_open263_line():
    """OPEN-263 (review round 1): openstates-core and ddp-open-states deploy as separate
    images on their own schedules, so this runner can genuinely receive a summary line from a
    build that predates persist_errors entirely. That must parse as 0, not None (which would
    break every downstream consumer expecting an int) and not fail to match the line at all."""
    output = (
        "wa: 4 bills checked | fetched=4 skipped=0 archived=4 fetch_errors=0 blocked=0 "
        "extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=4 s3_unverified=0\n"
    )
    counts = ca.parse_summary_line(output)
    assert counts is not None
    assert counts["persist_errors"] == 0
    assert counts["archived"] == 4


def test_parse_summary_line_takes_the_last_match_if_several_appear():
    # Defensive, not expected in practice: `archive()` only ever prints one summary line per
    # invocation, but if output were ever concatenated across runs, the last one is the one
    # that actually describes what THIS process's `os-text-extract archive` call did.
    output = (
        "fl: 1 bills checked | fetched=1 skipped=0 archived=1 fetch_errors=0 blocked=0 "
        "extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=1 s3_unverified=0 "
        "persist_errors=0\n"
        "fl: 2 bills checked | fetched=2 skipped=0 archived=2 fetch_errors=0 blocked=0 "
        "extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=2 s3_unverified=0 "
        "persist_errors=0\n"
    )
    assert ca.parse_summary_line(output)["archived"] == 2


# ── main(): the end-to-end paths ────────────────────────────────────────────────────────────

def _fake_os_text_extract(tmp_path, *, exit_code=0, state="fl", archived=3,
                           expect_env_var=None, env_var_file=None):
    """A stand-in for the real os-text-extract binary, matching cloud_collector.py's own
    OS_UPDATE_OVERRIDE-style convention (here, OS_TEXT_EXTRACT) for driving this script
    without the real toolchain.

    `expect_env_var`/`env_var_file`, when given, records that environment variable's value as
    the fake process actually saw it -- so a test can assert cloud_archiver.py really set
    ARCHIVE_S3_MODE=direct in the subprocess's own environment, not just intended to.
    """
    script = tmp_path / "fake_os_text_extract.sh"
    lines = ["#!/usr/bin/env bash", "set -e"]
    if expect_env_var and env_var_file:
        lines.append(f'printf "%s" "${expect_env_var}" > {str(env_var_file)!r}')
    lines.append(
        f'echo "{state}: 5 bills checked | fetched={archived} skipped=2 archived={archived} '
        f'fetch_errors=0 blocked=0 extract_errors=0 conflicts=0 concurrent_writes=0 '
        f's3_verified={archived} s3_unverified=0 persist_errors=0"'
    )
    lines.append(f"exit {exit_code}")
    script.write_text("\n".join(lines) + "\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script)


def test_main_full_run_ok(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    # Proves the variable isn't required any more by explicitly deleting it, rather than
    # relying on a clean test environment to happen not to have it set.
    monkeypatch.delenv("WORKING_TIER_S3_BUCKET", raising=False)
    env_var_file = tmp_path / "seen_mode.txt"
    monkeypatch.setenv(
        "OS_TEXT_EXTRACT",
        _fake_os_text_extract(tmp_path, archived=3, expect_env_var="ARCHIVE_S3_MODE",
                               env_var_file=env_var_file),
    )
    client = FakeS3Client()

    rc = ca.main(["fl", "session=2026E"], s3_client=client)

    assert rc == 0
    assert env_var_file.read_text() == "direct"  # the subprocess really saw it, not just us
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"
    assert record["source"] == "fl"
    assert record["session"] == "2026E"
    assert record["archived"] == 3
    assert "run_id" in record


def test_main_zero_exit_with_no_parseable_summary_is_reported_as_a_failure(
    tmp_path, monkeypatch, capsys
):
    """A run whose outcome can't be confirmed (e.g. output-format drift, or the deploy-ordering
    mistake this file's own module docstring warns about) must fail loud on exit code, not just
    in a completion-record status string -- cron/orchestration typically acts on exit code
    alone, so a 0 here would still read as success to anything not parsing the record body."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    script = tmp_path / "fake_os_text_extract_no_summary.sh"
    script.write_text("#!/usr/bin/env bash\necho 'some unrelated output'\nexit 0\n")
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("OS_TEXT_EXTRACT", str(script))
    client = FakeS3Client()

    rc = ca.main(["fl"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "unparsed"
    assert "archived" not in record  # no counts were parsed at all


def test_main_lock_held_by_another_run_refuses(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path))
    client = FakeS3Client()
    # Pre-seed a live lock, exactly as test_cloud_collector.py's own equivalent test does.
    other = ca.SourceLock(client, "bucket", "dev-open192", holder="someone-else",
                           suffix="_archive_lock")
    assert other.acquire("fl") is True

    rc = ca.main(["fl"], s3_client=client)

    assert rc == ca.EXIT_DO_NOT_RETRY
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_archive_lock_and_collection_lock_are_independent_keys(tmp_path, monkeypatch):
    """The exact hazard this third lock exists to name: an archive run and a collection run of
    the SAME jurisdiction must not exclude each other -- only two archive runs (or two
    collection runs) of the same jurisdiction should."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path))
    client = FakeS3Client()
    collection_lock = ca.SourceLock(client, "bucket", "dev-open192", holder="collector",
                                     suffix="_lock")
    assert collection_lock.acquire("fl") is True  # collection is running fl right now

    rc = ca.main(["fl"], s3_client=client)  # archiving fl should not be blocked by that

    assert rc == 0


def test_main_archive_failure_still_emits_a_completion_record_with_parsed_counts(
    tmp_path, monkeypatch, capsys
):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv(
        "OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, exit_code=1, archived=0)
    )
    client = FakeS3Client()

    rc = ca.main(["fl"], s3_client=client)

    assert rc == 1
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"
    assert record["archived"] == 0  # the summary line was still parsed even on failure


def test_main_michigan_refuses_without_a_fresh_published_cookie(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="mi"))
    client = FakeS3Client()  # no cookie ever published to it

    rc = ca.main(["mi"], s3_client=client)

    assert rc == 1  # retryable -- not EXIT_DO_NOT_RETRY, self-heals at the next publish tick
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"


def test_main_michigan_proceeds_with_a_fresh_published_cookie(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="mi"))
    client = FakeS3Client()
    fresh_cookie = {
        "x-bni-fpc": {"value": "abc", "expires": time.time() + 3600},
        "_meta": {"minted_at": time.time()},
    }
    client.objects["dev-open192/mi/_cache/mi_waf_cookies.json"] = json.dumps(
        fresh_cookie
    ).encode()

    rc = ca.main(["mi"], s3_client=client)

    assert rc == 0
    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "ok"


def test_main_non_michigan_state_never_checks_for_a_cookie(tmp_path, monkeypatch):
    """Confirms the cookie gate really is Michigan-only -- a state with no cookie in the store
    at all must archive successfully, unlike mi in the test above."""
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="va"))
    client = FakeS3Client()

    rc = ca.main(["va"], s3_client=client)

    assert rc == 0


# ── OPEN-1568: the cookie gate comes from the manifest, not from `state == "mi"` ────────────

def _manifest_with_waf(tmp_path, code, **waf):
    """The real manifest with `code`'s waf block changed (an entry is added by copying mi's)."""
    import yaml
    real = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")))
    real[code]["waf"].update(waf)
    path = tmp_path / "jurisdictions.yaml"
    path.write_text(yaml.safe_dump(real, sort_keys=False))
    return str(path)


def test_cookie_gate_reads_the_real_manifest():
    # mi is gated; in (OPEN-1681) is cookie_provider but fargate_safe like fl, so it is not gated;
    # ks says none.
    assert ca._archive_needs_published_cookie("mi") is True
    for code in ("in", "fl", "ks", "va"):
        assert ca._archive_needs_published_cookie(code) is False, code


def test_indiana_real_manifest_entry_is_cookie_provider_and_fargate_safe():
    """OPEN-1681: the pin on the real entry; false here puts the published-cookie gate back on
    Indiana (the archive refuses without in_waf_cookies.json), and Michigan stays gated."""
    import yaml
    real = yaml.safe_load(open(os.path.join(os.path.dirname(__file__), "jurisdictions.yaml")))
    assert real["in"]["waf"]["profile"] == "cookie_provider"
    assert real["in"]["waf"]["fargate_safe"] is True
    assert real["mi"]["waf"]["profile"] == "cookie_provider"
    assert real["mi"]["waf"]["fargate_safe"] is False


def test_cookie_gate_needs_both_cookie_provider_and_not_fargate_safe(tmp_path):
    gated = _manifest_with_waf(tmp_path, "in", profile="cookie_provider", fargate_safe=False,
                               requests_per_minute=10, max_consecutive_blocks=3)
    assert ca._archive_needs_published_cookie("in", gated) is True
    safe = _manifest_with_waf(tmp_path, "in", profile="cookie_provider", fargate_safe=True,
                              requests_per_minute=10, max_consecutive_blocks=3)
    assert ca._archive_needs_published_cookie("in", safe) is False
    none_profile = _manifest_with_waf(tmp_path, "in", profile="none", fargate_safe=False,
                                     requests_per_minute=None, max_consecutive_blocks=None)
    assert ca._archive_needs_published_cookie("in", none_profile) is False


def test_cookie_gate_state_absent_from_the_manifest_is_not_gated():
    assert ca._archive_needs_published_cookie("zz") is False


def _gate_state_in(monkeypatch, tmp_path, code):
    real = ca._archive_needs_published_cookie
    path = _manifest_with_waf(tmp_path, code, profile="cookie_provider", fargate_safe=False,
                              requests_per_minute=10, max_consecutive_blocks=3)
    monkeypatch.setattr(ca, "_archive_needs_published_cookie",
                        lambda state, manifest_path=None: real(state, path))


def test_main_manifest_gated_state_refuses_without_a_fresh_cookie(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open1568")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="in"))
    _gate_state_in(monkeypatch, tmp_path, "in")

    rc = ca.main(["in"], s3_client=FakeS3Client())

    assert rc == 1
    captured = capsys.readouterr()
    assert json.loads(captured.out.strip().splitlines()[-1])["status"] == "failed"
    assert "IN WAF cookie" in captured.err and "Michigan" not in captured.err


def test_main_manifest_gated_state_refuses_a_stale_cookie(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open1568")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="in"))
    _gate_state_in(monkeypatch, tmp_path, "in")
    client = FakeS3Client()
    client.objects["dev-open1568/in/_cache/in_waf_cookies.json"] = json.dumps({
        "x-bni-fpc": {"value": "abc", "expires": time.time() - 3600},
        "_meta": {"minted_at": time.time() - 86400},
    }).encode()

    rc = ca.main(["in"], s3_client=client)

    assert rc == 1  # retryable, not EXIT_DO_NOT_RETRY
    assert json.loads(capsys.readouterr().out.strip().splitlines()[-1])["status"] == "failed"


def test_main_manifest_gated_state_proceeds_with_its_own_fresh_cookie(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open1568")
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state="in"))
    _gate_state_in(monkeypatch, tmp_path, "in")
    client = FakeS3Client()
    client.objects["dev-open1568/in/_cache/in_waf_cookies.json"] = json.dumps({
        "x-bni-fpc": {"value": "abc", "expires": time.time() + 3600},
        "_meta": {"minted_at": time.time()},
    }).encode()

    assert ca.main(["in"], s3_client=client) == 0
    assert json.loads(capsys.readouterr().out.strip().splitlines()[-1])["status"] == "ok"


def test_main_ks_is_not_gated_while_its_manifest_says_none(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open1568")
    for code in ("ks",):
        monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(tmp_path, state=code))
        assert ca.main([code], s3_client=FakeS3Client()) == 0, code


def test_main_unhandled_exception_still_releases_the_lock(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open192")
    # A binary that does not exist at all -- Popen itself raises, exercising main()'s bare
    # `except Exception` path (contract: still emit a record, still release the lock, then
    # re-raise so the real exit code reflects the crash).
    monkeypatch.setenv("OS_TEXT_EXTRACT", str(tmp_path / "does-not-exist"))
    client = FakeS3Client()

    with pytest.raises(FileNotFoundError):
        ca.main(["fl"], s3_client=client)

    record = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert record["status"] == "failed"
    # The lock must have been released, not left held -- a fresh attempt should succeed.
    lock = ca.SourceLock(client, "bucket", "dev-open192", holder="next-attempt",
                          suffix="_archive_lock")
    assert lock.acquire("fl") is True


# ── OPEN-633 (D2): the login comes from the task definition's RDS secret ────────────────────

def test_archive_hands_os_text_extract_the_database_url_built_from_the_task_secret(tmp_path, monkeypatch):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open633")
    monkeypatch.delenv("DATABASE_URL", raising=False)  # ddp-sync passes none (rds_from_task_secret)
    for k, v in _RDS_SECRET.items():
        monkeypatch.setenv(k, v)
    seen = tmp_path / "seen_url.txt"
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(
        tmp_path, expect_env_var="DATABASE_URL", env_var_file=seen))
    assert ca.main(["fl", "session=2026E"], s3_client=FakeS3Client()) == 0
    assert seen.read_text() == _RDS_SECRET_URL


def test_archive_refuses_when_the_task_secret_has_no_address(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open633")
    for k, v in _RDS_SECRET.items():
        monkeypatch.setenv(k, v)
    monkeypatch.delenv("RDS_DBNAME")
    monkeypatch.delenv("DATABASE_URL", raising=False)
    ran = tmp_path / "ran.txt"
    monkeypatch.setenv("OS_TEXT_EXTRACT", _fake_os_text_extract(
        tmp_path, expect_env_var="MEMORY_BUCKET", env_var_file=ran))
    assert ca.main(["fl"], s3_client=FakeS3Client()) == 1
    assert not ran.exists()
    out = capsys.readouterr()
    assert json.loads(out.out.strip().splitlines()[-1])["status"] == "failed"
    assert _RDS_SECRET["RDS_PASSWORD"] not in out.out + out.err


# ── OPEN-1682: session= and n= reach os-text-extract as --session and -n ────────────────────

def _argv_recording_os_text_extract(tmp_path, argv_file):
    """A stand-in os-text-extract that writes the arguments it was really given, one per line."""
    script = tmp_path / "recording_os_text_extract.sh"
    script.write_text(
        "#!/usr/bin/env bash\n"
        f'printf "%s\\n" "$@" > {str(argv_file)!r}\n'
        'echo "fl: 5 bills checked | fetched=3 skipped=2 archived=3 fetch_errors=0 blocked=0 extract_errors=0 '
        'conflicts=0 concurrent_writes=0 s3_verified=3 s3_unverified=0 persist_errors=0"\n'
    )
    script.chmod(script.stat().st_mode | stat.S_IEXEC)
    return str(script)


def _run_and_read_argv(tmp_path, monkeypatch, main_argv):
    monkeypatch.setenv("MEMORY_BUCKET", "bucket")
    monkeypatch.setenv("MEMORY_PREFIX", "dev-open1682")
    argv_file = tmp_path / "argv.txt"
    monkeypatch.setenv("OS_TEXT_EXTRACT", _argv_recording_os_text_extract(tmp_path, argv_file))
    rc = ca.main(main_argv, s3_client=FakeS3Client())
    return rc, (argv_file.read_text().splitlines() if argv_file.exists() else None)


def test_n_and_session_are_passed_as_options(tmp_path, monkeypatch):
    rc, argv = _run_and_read_argv(tmp_path, monkeypatch, ["fl", "session=2026E", "n=3"])
    assert rc == 0
    assert argv == ["archive", "fl", "--session", "2026E", "-n", "3"]


def test_no_n_and_no_session_keeps_the_command_exactly_as_before(tmp_path, monkeypatch):
    rc, argv = _run_and_read_argv(tmp_path, monkeypatch, ["fl"])
    assert rc == 0
    assert argv == ["archive", "fl"]


@pytest.mark.parametrize("bad", ["0", "-1", "abc", "2.5", "", "\u00b2"])  # the last: str.isdigit() is true, int() raises
def test_a_bad_n_is_refused_before_anything_runs(tmp_path, monkeypatch, bad):
    rc, argv = _run_and_read_argv(tmp_path, monkeypatch, ["fl", f"n={bad}"])
    assert rc == 1
    assert argv is None  # os-text-extract never ran


def test_the_options_are_the_ones_core_archive_declares(tmp_path, monkeypatch):
    """The fake binary cannot notice a wrong spelling (that is how bare `n 3` went unseen); core's own parser can."""
    text_extract = pytest.importorskip("openstates.cli.text_extract")
    _, argv = _run_and_read_argv(tmp_path, monkeypatch, ["fl", "session=2026E", "n=3"])
    ctx = text_extract.archive.make_context("archive", argv[1:], resilient_parsing=False)
    assert ctx.params == {"state": "fl", "session": "2026E", "n": "3"}
