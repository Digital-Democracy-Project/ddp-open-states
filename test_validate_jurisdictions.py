"""
Tests for validate_jurisdictions.py (OPEN-221) and, as a live check, the real jurisdictions.yaml
this PR adds. No database, no network, no live scrape -- pure schema validation against fixture
dicts plus the actual checked-in manifest.
"""

import copy
import datetime
import os
import subprocess
import sys

import pytest
import yaml

from validate_jurisdictions import validate, load_and_validate, DEFAULT_MANIFEST_PATH, EMBEDDING_EXEMPT, MAX_START_MARGIN_DAYS


def _valid_entry():
    """A minimal, fully-valid single jurisdiction entry -- copy and mutate per test."""
    return {
        "name": "Test State",
        "status": "live",
        "scraper_module": "ts",
        "ocd_id": "ocd-jurisdiction/country:us/state:ts/government",
        "scrape": {
            "allow_duplicates": False,
            "timeout_s": 21600,
            "session_arg": None,
            "votes_scraper": False,
            "start_filter": True,
            "sweep_import": False,
            "full_walk": False,
            "retry": False,
            "cadence_escalation": True,
            "fargate_max_wait_s": None,
            "load_on_fargate": True,
            "session_list_attempts": None,
            "session_list_backoff_s": None,
        },
        "archive": {
            "enabled": True,
            "timeout_s": 14400,
        },
        "enrollment": {
            "people_refresh": True,
            "search_refresh": True,
            "embedding": True,
            "cloud_path": True,
            "api_smoke_test": True,
            "qa_sweep": True,
            "legbot_replica": True,
            "broker_bill_event_signal": False,
        },
        "waf": {
            "profile": "none",
            "fargate_safe": True,
            "scrapebot_fallback": False,
            "requests_per_minute": None,
            "max_consecutive_blocks": None,
            "max_attempts": None,
            "cooldown_after_failures": None,
            "cooldown_s": None,
        },
        "quality": {
            "diff_cleaner": "none",
        },
        "chambers": {
            "unicameral": False,
            "upper": "Senate",
            "lower": "House of Representatives",
        },
        "votes": {
            "house_speaker_by_session": None,
            "senate_president_by_session": None,
            "bare_key_session": None,
        },
        "api_keys": [],
        "onboarding": {
            "epic": None,
            "evidence": None,
        },
    }


def test_valid_entry_has_no_errors():
    data = {"ts": _valid_entry()}
    assert validate(data) == []


def test_empty_manifest_is_an_error():
    assert validate(None) != []
    assert validate({}) != []


def test_root_must_be_a_mapping():
    errors = validate(["not", "a", "mapping"])
    assert len(errors) == 1
    assert "mapping" in errors[0]


def test_missing_top_level_field_reported():
    entry = _valid_entry()
    del entry["waf"]
    errors = validate({"ts": entry})
    assert any("ts.waf: missing required field" == e for e in errors)


def test_unknown_top_level_field_reported():
    entry = _valid_entry()
    entry["walk_direction"] = "forward"  # OPEN-34: deliberately obsolete, must not be accepted
    errors = validate({"ts": entry})
    assert any("ts.walk_direction: unknown field" in e for e in errors)


def test_quality_walk_direction_field_rejected():
    """The plan's 2026-08-07 update marks quality.walk_direction obsolete -- confirm the
    validator does not quietly accept it if someone adds it back to a quality block."""
    entry = _valid_entry()
    entry["quality"]["walk_direction"] = "forward"
    errors = validate({"ts": entry})
    assert any("ts.quality.walk_direction: unknown field" in e for e in errors)


def test_missing_enrollment_block_reported():
    entry = _valid_entry()
    del entry["enrollment"]
    assert "ts.enrollment: missing required field" in validate({"ts": entry})


def test_missing_enrollment_flag_reported():
    entry = _valid_entry()
    del entry["enrollment"]["embedding"]
    assert "ts.enrollment.embedding: missing required field" in validate({"ts": entry})


def test_unknown_enrollment_flag_reported():
    entry = _valid_entry()
    entry["enrollment"]["legbot"] = True
    assert any("ts.enrollment.legbot: unknown field" in e for e in validate({"ts": entry}))


def test_enrollment_flags_must_be_booleans():
    entry = _valid_entry()
    entry["enrollment"]["people_refresh"] = "yes"
    assert any("ts.enrollment.people_refresh: expected bool" in e for e in validate({"ts": entry}))


def test_bad_status_enum_reported():
    entry = _valid_entry()
    entry["status"] = "sleeping"
    errors = validate({"ts": entry})
    assert any(e.startswith("ts.status:") for e in errors)


@pytest.mark.parametrize("block, field, value", [(None, "tier", "primary"), (None, "tier", "secondary"),
                                                  ("archive", "scheduled", True), ("archive", "scheduled", False)])
def test_the_fields_open_521_removed_are_rejected_and_the_error_says_why(block, field, value):
    """OPEN-521: tier and archive.scheduled no longer exist (ddp-sync reads only status and archive.enabled; WHEN is
    its openstates_scrape.timing). Any value is an error, and the message names the ticket so nobody adds them back."""
    entry = _valid_entry()
    (entry if block is None else entry[block])[field] = value
    path = f"ts.{field}" if block is None else f"ts.{block}.{field}"
    errors = validate({"ts": entry})
    assert len(errors) == 1, errors
    assert errors[0].startswith(f"{path}: unknown field") and "removed by OPEN-521" in errors[0]


def test_an_ordinary_unknown_field_gets_no_removed_by_note():
    entry = _valid_entry()
    entry["archive"]["cadence"] = "weekly"
    assert validate({"ts": entry}) == ["ts.archive.cadence: unknown field (not in the §4.1 schema)"]


def test_bad_waf_profile_enum_reported():
    entry = _valid_entry()
    entry["waf"]["profile"] = "moat"
    errors = validate({"ts": entry})
    assert any(e.startswith("ts.waf.profile:") for e in errors)


def test_missing_waf_fargate_safe_reported():
    entry = _valid_entry()
    del entry["waf"]["fargate_safe"]
    errors = validate({"ts": entry})
    assert "ts.waf.fargate_safe: missing required field" in errors


def test_waf_fargate_safe_must_be_a_bool():
    entry = _valid_entry()
    entry["waf"]["fargate_safe"] = "false"
    errors = validate({"ts": entry})
    assert any("ts.waf.fargate_safe" in e and "expected bool" in e for e in errors)


def test_wrong_type_reported():
    entry = _valid_entry()
    entry["scrape"]["timeout_s"] = "6h"  # should be an int, not a string
    errors = validate({"ts": entry})
    assert any("ts.scrape.timeout_s" in e and "expected int" in e for e in errors)


def test_bool_rejected_where_int_expected():
    """bool is a subclass of int in Python -- confirm the validator doesn't let `timeout_s: true`
    sneak past a naive isinstance(x, int) check."""
    entry = _valid_entry()
    entry["scrape"]["timeout_s"] = True
    errors = validate({"ts": entry})
    assert any("ts.scrape.timeout_s" in e and "bool" in e for e in errors)


def test_negative_timeout_reported():
    entry = _valid_entry()
    entry["scrape"]["timeout_s"] = -1
    errors = validate({"ts": entry})
    assert any("must be positive" in e for e in errors)


def test_zero_timeout_reported():
    entry = _valid_entry()
    entry["archive"]["timeout_s"] = 0
    errors = validate({"ts": entry})
    assert any("must be positive" in e for e in errors)


def test_null_session_arg_is_allowed():
    """session_arg is nullable -- None must not itself be flagged as a type error."""
    entry = _valid_entry()
    entry["scrape"]["session_arg"] = None
    assert validate({"ts": entry}) == []


def test_string_session_arg_is_allowed():
    entry = _valid_entry()
    entry["scrape"]["session_arg"] = "2026"
    assert validate({"ts": entry}) == []


def test_api_keys_must_be_nonempty_strings():
    entry = _valid_entry()
    entry["api_keys"] = ["VA_API_KEY", "", 5]
    errors = validate({"ts": entry})
    assert any("api_keys[1]" in e for e in errors)
    assert any("api_keys[2]" in e for e in errors)


def test_uppercase_jurisdiction_key_reported():
    entry = _valid_entry()
    errors = validate({"TS": entry})
    assert any("lowercase" in e for e in errors)


def test_multiple_problems_all_reported_in_one_pass():
    entry = _valid_entry()
    entry["status"] = "bogus"
    entry["waf"]["profile"] = "bogus"
    del entry["quality"]
    errors = validate({"ts": entry})
    # all three independent problems should show up, not just the first one found
    assert any(e.startswith("ts.status:") for e in errors)
    assert any(e.startswith("ts.waf.profile:") for e in errors)
    assert any("ts.quality: missing required field" == e for e in errors)


def test_entry_must_be_a_mapping():
    errors = validate({"ts": "not-a-mapping"})
    assert any("must be a mapping" in e for e in errors)


# ── Live check against the real, checked-in manifest ──────────────────────────────────────────


def test_real_manifest_is_valid():
    data, errors = load_and_validate(DEFAULT_MANIFEST_PATH)
    assert errors == [], f"jurisdictions.yaml has schema problems: {errors}"
    assert isinstance(data, dict)


def test_real_manifest_covers_the_eight_tracked_jurisdictions():
    """The original 8 must always be present; the manifest is allowed to grow beyond them as
    OPEN-230-style pilot candidates get added (e.g. nc, status: probing) -- so this is a subset
    check, not exact-set equality."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)
    assert {"us", "fl", "wa", "va", "mi", "ut", "az", "ma"} <= set(data.keys())
    assert "al" in data  # OPEN-318: on the archive and people lists, so it belongs in the manifest (status paused)


def test_real_manifest_has_no_walk_direction_field():
    """Confirms the deliberate deviation from the plan's original example schema actually took
    (obsolete per the plan's 2026-08-07 update) -- not just that the validator would catch it if
    reintroduced (covered above), but that today's checked-in file doesn't have it as an actual
    YAML key (the header comment explaining the deviation legitimately mentions the string)."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)
    for code, entry in data.items():
        assert "walk_direction" not in entry.get("quality", {}), f"{code}.quality still has walk_direction"


def test_real_manifest_matches_known_live_config_values():
    """Spot-check a handful of values against the real config this manifest was seeded from,
    so a future edit that silently drifts the manifest away from ddp-sync/activate.sh's actual
    settings gets caught here rather than discovered live."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)

    # SCRAPE_TIMEOUT_S (ddp-sync/src/ddp_sync/pipelines/openstates_scrape.py)
    assert data["fl"]["scrape"]["timeout_s"] == 16 * 3600
    assert data["ma"]["scrape"]["timeout_s"] == 16 * 3600
    assert data["mi"]["scrape"]["timeout_s"] == 10 * 3600
    assert data["wa"]["scrape"]["timeout_s"] == 8 * 3600
    assert data["us"]["scrape"]["timeout_s"] == 4 * 3600
    assert data["va"]["scrape"]["timeout_s"] == 6 * 3600
    assert data["ut"]["scrape"]["timeout_s"] == 6 * 3600
    assert data["az"]["scrape"]["timeout_s"] == 6 * 3600

    # ARCHIVE_TIMEOUT_S (ddp-sync/src/ddp_sync/pipelines/openstates_archive.py)
    assert data["fl"]["archive"]["timeout_s"] == 16 * 3600
    assert data["wa"]["archive"]["timeout_s"] == 8 * 3600
    assert data["us"]["archive"]["timeout_s"] == 24 * 3600
    assert data["mi"]["archive"]["timeout_s"] == 24 * 3600  # ARCHIVE_TIMEOUT_S["mi"]; this once pinned the 4h default
    for code in ("va", "ut", "az", "ma"):
        assert data[code]["archive"]["timeout_s"] == 4 * 3600

    # activate.sh ARCHIVE_ENABLED_STATES -- all 8 originally-tracked jurisdictions are enabled.
    # Scoped to just those 8, not `for code in data`: a pilot candidate can be present in the
    # manifest (status: probing) with archive deliberately not yet enabled (Stage 4 gates that),
    # so archive.enabled isn't a blanket invariant across every entry any more.
    for code in ("us", "fl", "wa", "va", "mi", "ut", "az", "ma"):
        assert data[code]["archive"]["enabled"] is True

    # run-scrape.sh --allow_duplicates states
    assert data["mi"]["scrape"]["allow_duplicates"] is True
    assert data["fl"]["scrape"]["allow_duplicates"] is True
    assert data["va"]["scrape"]["allow_duplicates"] is True
    assert data["ma"]["scrape"]["allow_duplicates"] is True  # in run-scrape.sh's list since OPEN-55; this once pinned False
    for code in ("wa", "ut", "az", "us"):
        assert data[code]["scrape"]["allow_duplicates"] is False

    # OPEN-521: no tier and no archive.scheduled anywhere (when a state is scraped is ddp-sync's timing map)
    for code, e in data.items():
        assert "tier" not in e and "scheduled" not in e["archive"], code

    # resilience_profiles.py RESILIENCE_PROFILES
    assert data["mi"]["waf"]["profile"] == "cookie_provider"
    assert data["fl"]["waf"]["profile"] == "cookie_provider"
    for code in ("wa", "va", "ut", "az", "ma", "us"):
        assert data[code]["waf"]["profile"] == "none"

    # OPEN-464: mi and fl share waf.profile: cookie_provider but disagree on fargate_safe -- mi's
    # cookie can only be minted by the Mac, fl's warm-up runs wherever the scraper does
    assert data["mi"]["waf"]["fargate_safe"] is False
    for code in ("us", "fl", "wa", "va", "ut", "az", "ma", "nc", "al"):
        assert data[code]["waf"]["fargate_safe"] is True

    # PRIMITIVES.md per-jurisdiction credentials table
    assert data["va"]["api_keys"] == ["VA_API_KEY"]
    assert data["us"]["api_keys"] == ["CONGRESS_GOV_API_KEY"]

    # OPEN-50/OPEN-592: MA registers a separate votes scraper but stays false on purpose (its votes
    # come from ma/bills.py; Ramon, 2026-11-16: MAVoteScraper stays off)
    for code in ("us", "fl", "wa", "va", "mi", "ut", "az", "ma"):
        assert data[code]["scrape"]["votes_scraper"] is False

    # OPEN-128 deleted MA's start= filter (2026-08-25); OPEN-609's catch-up runs switch it back on (Ramon's go)
    assert data["ma"]["scrape"]["start_filter"] is True

    # OPEN-462: openstates-core text_extract.py's apply_prediff_cleaning() dispatch
    # (check-jurisdiction-drift.py --openstates-core-root enforces this against the real code)
    assert data["wa"]["quality"]["diff_cleaner"] == "clean_wa_text"
    assert data["va"]["quality"]["diff_cleaner"] == "clean_virginia_text"
    assert data["mi"]["quality"]["diff_cleaner"] == "clean_michigan_text"
    assert data["az"]["quality"]["diff_cleaner"] == "clean_az_text"  # OPEN-1094
    assert data["al"]["quality"]["diff_cleaner"] == "clean_al_text"  # was "none"; the code already cleaned AL
    assert data["nc"]["quality"]["diff_cleaner"] == "clean_nc_text"  # was "none"; the code already cleaned NC
    assert data["ma"]["quality"]["diff_cleaner"] == "clean_massachusetts_text"  # was "none"; the code already cleaned MA
    assert data["il"]["quality"]["diff_cleaner"] == "clean_il_text"  # OPEN-1304: the code already cleans IL
    assert data["fl"]["quality"]["diff_cleaner"] == "clean_fl_text"  # OPEN-1378
    assert data["ny"]["quality"]["diff_cleaner"] == "clean_ny_text"  # OPEN-1644 (core #303 adds _clean_ny_text)
    for code in ("us", "ut"):
        assert data[code]["quality"]["diff_cleaner"] == "none"


def test_search_refresh_is_on_for_every_live_state():
    """OPEN-1022 (Ramon, 2026-12-16): the bill search table (what VoteBot's search reads) is filled by ddp-sync's post-archive
    hook only for states whose enrollment.search_refresh is true, and a live state's bills must be found. The rule is derived
    from the manifest, not a hand list: any state that goes live must set the flag in the same change. `embedding` is a
    separate, paid flag and is not asserted here."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)
    live = [c for c, e in data.items() if e["status"] == "live"]
    assert len(live) > 20, live  # guards against a loader or filter that returns nothing
    missing = [c for c in live if data[c]["enrollment"]["search_refresh"] is not True]
    assert not missing, f"live states without search_refresh true: {missing}"


def test_embedding_is_on_for_every_live_state_except_the_documented_exemptions():
    """OPEN-1724 (Ramon, 2026-12-15: "NO! These never should have been off in the first place."): the paid knowledge-base
    embedding follows `live`, derived from the manifest like search_refresh above, not a hand list. The one exemption is
    written in the validator (EMBEDDING_EXEMPT: state -> the ticket that holds the reason); today there is none (NC's, OPEN-331,
    was lifted by OPEN-1724), and an exempt state, if one is ever added, must still be off: a stale entry would silently allow a
    future off."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)
    live = [c for c, e in data.items() if e["status"] == "live"]
    assert len(live) > 20, live
    missing = [c for c in live if c not in EMBEDDING_EXEMPT and data[c]["enrollment"]["embedding"] is not True]
    assert not missing, f"live states without embedding true: {missing}"
    assert EMBEDDING_EXEMPT == {}
    assert data["nc"]["enrollment"]["embedding"] is True and data["nc"]["enrollment"]["embedding_sessions"] == ["2025", "2025E1"]
    for code in EMBEDDING_EXEMPT:
        assert data[code]["enrollment"]["embedding"] is False, code


def test_search_refresh_is_never_on_for_a_state_that_is_not_live():
    """The search table has no status filter: a row for a scraping, probing or paused state would show that state's bills
    in VoteBot's search before its go-live. The hook does not check status either, so the manifest is the only gate."""
    with open(DEFAULT_MANIFEST_PATH) as f:
        data = yaml.safe_load(f)
    for code, e in data.items():
        if e["enrollment"]["search_refresh"]:
            assert e["status"] == "live", f"{code} has search_refresh true but status {e['status']}"


def test_deepcopy_of_valid_entry_is_still_valid():
    # sanity check on the fixture itself
    entry = copy.deepcopy(_valid_entry())
    assert validate({"ts": entry}) == []


def test_load_and_validate_missing_file():
    data, errors = load_and_validate("/nonexistent/path/jurisdictions.yaml")
    assert data is None
    assert len(errors) == 1
    assert "cannot read" in errors[0]


def test_load_and_validate_invalid_yaml(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("fl: [this is not: valid: yaml")
    data, errors = load_and_validate(str(bad))
    assert data is None
    assert len(errors) == 1
    assert "not valid YAML" in errors[0]


# -- PM-review round 1 fold: duplicate-key detection --


def test_load_and_validate_rejects_duplicate_top_level_jurisdiction_key(tmp_path):
    """PyYAML's default loader silently accepts duplicate mapping keys (last value wins) -- a
    real gap for a file meant to be this fleet's authoritative source of truth. A duplicated
    jurisdiction code must be rejected, not silently resolved to whichever copy came last."""
    dup = tmp_path / "dup.yaml"
    dup.write_text(
        "fl:\n  name: Florida\n  status: live\nfl:\n  name: Florida Again\n  status: live\n"
    )
    data, errors = load_and_validate(str(dup))
    assert data is None
    assert len(errors) == 1
    assert "duplicate key" in errors[0]


def test_load_and_validate_rejects_duplicate_nested_field(tmp_path):
    """Same gap, one level deeper -- two timeout_s: lines under one jurisdiction's scrape block."""
    dup = tmp_path / "dup.yaml"
    dup.write_text(
        "fl:\n  name: Florida\n  status: live\n  scrape:\n    timeout_s: 100\n    timeout_s: 200\n"
    )
    data, errors = load_and_validate(str(dup))
    assert data is None
    assert len(errors) == 1
    assert "duplicate key" in errors[0]


# -- PM-review round 1 fold: exercise the actual CLI entry point as a subprocess, not just by
# -- importing and calling functions, so a broken/missing __main__ block would actually fail here.


def test_cli_exits_zero_on_the_real_manifest():
    result = subprocess.run(
        [sys.executable, "validate_jurisdictions.py", DEFAULT_MANIFEST_PATH],
        capture_output=True,
        text=True,
    )
    with open(DEFAULT_MANIFEST_PATH) as f:
        real_count = len(yaml.safe_load(f))

    assert result.returncode == 0
    # Not hardcoded to 8: the manifest is expected to grow as pilot candidates get added
    # (OPEN-230+), so this checks the CLI's reported count against the real manifest instead.
    assert result.stdout.startswith(f"OK: {real_count} jurisdiction(s) valid")


def test_cli_exits_nonzero_and_reports_problems_on_invalid_input(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("fl:\n  name: Florida\n")  # missing every other required field
    result = subprocess.run(
        [sys.executable, "validate_jurisdictions.py", str(bad)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "problem(s)" in result.stderr
    assert "missing required field" in result.stderr


def test_the_env_list_field_is_a_required_boolean():
    entry = _valid_entry()
    del entry["enrollment"]["legbot_replica"]
    assert any("legbot_replica" in e for e in validate({"ts": entry}))
    entry = _valid_entry()
    entry["enrollment"]["legbot_replica"] = "yes"
    assert any("ts.enrollment.legbot_replica: expected bool" in e for e in validate({"ts": entry}))


@pytest.mark.parametrize("value", [True, False])
def test_a_leftover_routing_flag_is_rejected_with_the_reason(value):
    # OPEN-1328: the broker decides from status; a stray copy (on a host, or in a rebased draft) must not pass quietly.
    entry = _valid_entry()
    entry["enrollment"]["replica_routing"] = value
    errors = validate({"ts": entry})
    assert any("ts.enrollment.replica_routing: unknown field" in e and "OPEN-1328" in e for e in errors), errors


def test_no_manifest_entry_carries_the_removed_routing_flag():
    # OPEN-1328: every real entry is free of enrollment.replica_routing (the validator test above proves a stray copy fails;
    # this proves the shipped file has none, so a rebased draft that re-adds it fails here as well as in `validate`).
    manifest = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))
    assert len(manifest) > 0
    offenders = sorted(code for code, entry in manifest.items() if "replica_routing" in entry["enrollment"])
    assert offenders == []


# ---------------------------------------------------------------------------------------------------
# OPEN-521: archive.enabled is the one archive flag ("this state's scrape is followed by its archive"); the
# pilot #2 rule that every state past probing has it is unchanged, and `live` asks for nothing more.
# ---------------------------------------------------------------------------------------------------


def _with(status="live", enabled=True):
    entry = _valid_entry()
    entry["status"] = status
    entry["archive"]["enabled"] = enabled
    return {"ts": entry}


@pytest.mark.parametrize("status", ["scraping", "validating", "archived", "live"])
def test_a_scraped_state_must_have_archive_enabled(status):
    errors = validate(_with(status=status, enabled=False))
    assert len(errors) == 1 and errors[0].startswith("ts.archive.enabled: must be true") and repr(status) in errors[0]


@pytest.mark.parametrize("status", ["probing", "paused"])
def test_a_probing_or_paused_state_may_have_archive_off(status):
    assert validate(_with(status=status, enabled=False)) == []


@pytest.mark.parametrize("status", ["probing", "scraping", "validating", "archived", "live", "paused"])
def test_archive_enabled_alone_is_valid_at_every_status(status):
    """There is no second archive flag for `live` to need (the old archive.scheduled)."""
    assert validate(_with(status=status, enabled=True)) == []


# --- OPEN-1721: a live state is always in the search index (switch-on = status live AND search fill on) -----------------

def _with_search(status, search_refresh):
    entry = _valid_entry()
    entry["status"] = status
    entry["enrollment"]["search_refresh"] = search_refresh
    return {"ts": entry}


def _with_embedding(status, embedding, code="ts"):
    entry = _valid_entry()
    entry["status"] = status
    entry["enrollment"]["search_refresh"] = True
    entry["enrollment"]["embedding"] = embedding
    return {code: entry}


def test_a_live_state_must_have_embedding_on():
    """OPEN-1724: the same shape as search_refresh above; the paid flag follows `live`."""
    errors = validate(_with_embedding("live", False))
    assert len(errors) == 1 and errors[0].startswith("ts.enrollment.embedding: must be true when status is 'live'")
    assert "advance-jurisdiction ts live" in errors[0]
    assert validate(_with_embedding("live", True)) == []


def test_the_documented_embedding_exemption_may_stay_off_at_live_and_no_other_state_may(monkeypatch):
    monkeypatch.setitem(EMBEDDING_EXEMPT, "nc", "OPEN-0")  # a synthetic exemption: the real mapping is empty
    assert validate(_with_embedding("live", False, code="nc")) == []
    assert any("tx.enrollment.embedding: must be true" in e for e in validate(_with_embedding("live", False, code="tx")))


@pytest.mark.parametrize("status", ["probing", "scraping", "validating", "archived", "paused"])
def test_only_live_needs_embedding(status):
    """A state that is not live has nothing embedded until a person turns it on (and `paused` keeps what it had)."""
    assert validate(_with_embedding(status, False)) == []


def test_a_live_state_must_have_search_refresh_on():
    errors = validate(_with_search("live", False))
    assert len(errors) == 1 and errors[0].startswith("ts.enrollment.search_refresh: must be true when status is 'live'")
    assert "advance-jurisdiction ts live" in errors[0]


def test_a_live_state_with_search_refresh_on_is_valid():
    assert validate(_with_search("live", True)) == []


@pytest.mark.parametrize("status", ["probing", "scraping", "validating", "archived", "paused"])
def test_only_live_needs_search_refresh(status):
    """The search table has no status filter, so an earlier status must stay free to keep it off (and `paused` keeps what it had)."""
    assert validate(_with_search(status, False)) == []


# --- OPEN-544: no actions block (was BROKER-368's actions.newest_first); BROKER-482/494: no voatz block ---------------

@pytest.mark.parametrize("actions", [{"newest_first": False}, {"newest_first": True}, {}, None])
def test_an_actions_block_is_rejected_whatever_it_holds(actions):
    """OPEN-544: every state's bill actions are stored oldest first (fixed in the scrapers), so actions.newest_first was
    false everywhere and nothing reads it. A state found storing them newest first is fixed in its scraper, so the
    block, even `newest_first: false` or empty, is refused with the reason."""
    entry = _valid_entry()
    entry["actions"] = actions
    errors = validate({"ts": entry})
    assert errors == [errors[0]] and errors[0].startswith("ts.actions: unknown field"), errors
    assert "OPEN-544" in errors[0] and "scraper" in errors[0], errors


@pytest.mark.parametrize("voatz", [
    {"test_precinct": "FLORIDA-TEST"}, {"test_precinct": None}, {"creator_id": 999000001}, {"creator_id": None}, {}, None,
])
def test_a_voatz_block_is_rejected_whatever_it_holds(voatz):
    """BROKER-494 (Ramon, 2026-11-13: api-v3 serves only OpenStates data): Voatz's test precinct and its private poll
    creator id (BROKER-482) live in each state's Voatz entry in AWS Secrets Manager, read by the broker. The public
    manifest never carries a voatz block, not even an empty one, so nothing Voatz can be added back by accident."""
    entry = _valid_entry()
    entry["voatz"] = voatz
    errors = validate({"ts": entry})
    assert errors == [errors[0]] and errors[0].startswith("ts.voatz: unknown field"), errors
    assert "BROKER-494" in errors[0] and "Secrets Manager" in errors[0], errors


def test_the_real_manifest_has_no_actions_block_and_nothing_voatz():
    """No actions block (OPEN-544: actions.newest_first is gone, every state stores its actions oldest first). No voatz
    block (BROKER-494: the test precincts moved to Secrets Manager) and no Voatz creator id anywhere in the file
    (BROKER-482: private), not even a number that looks like one."""
    import re
    import yaml
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "jurisdictions.yaml")
    with open(path) as fh:
        text = fh.read()
    data = yaml.safe_load(text)
    assert [c for c, e in data.items() if "actions" in e] == []
    assert "newest_first:" not in text
    assert [c for c, e in data.items() if "voatz" in e] == []
    assert "test_precinct" not in text and "creator_id" not in text
    # Voatz ids are nine digits starting 9 (creator) or 8 (organization, not secret); no 9-prefixed one may appear
    assert not re.search(r"(?<!\d)9\d{8}(?!\d)", text)


# --- SYNC-157: ddp-sync's per-state behaviour fields ---------------------------------------------------------------


@pytest.mark.parametrize("dotted,value", [
    ("scrape.sweep_import", "yes"), ("scrape.full_walk", 1), ("scrape.retry", None), ("scrape.cadence_escalation", "true"),
    ("scrape.fargate_max_wait_s", "86400"), ("enrollment.broker_bill_event_signal", None), ("waf.scrapebot_fallback", "mi"),
])
def test_sync_157_fields_reject_a_wrong_type(dotted, value):
    entry = _valid_entry()
    section, key = dotted.split(".")
    entry[section][key] = value
    assert any(f"xx.{dotted}" in e for e in validate({"xx": entry}))


@pytest.mark.parametrize("dotted", ["scrape.sweep_import", "scrape.retry", "scrape.fargate_max_wait_s",
                                    "enrollment.broker_bill_event_signal", "waf.scrapebot_fallback"])
def test_sync_157_fields_are_required(dotted):
    entry = _valid_entry()
    section, key = dotted.split(".")
    del entry[section][key]
    assert any(f"xx.{dotted}: missing required field" in e for e in validate({"xx": entry}))


@pytest.mark.parametrize("value", [0, -1, True])
def test_fargate_max_wait_must_be_positive_seconds_or_null(value):
    entry = _valid_entry()
    entry["scrape"]["fargate_max_wait_s"] = value
    assert any("xx.scrape.fargate_max_wait_s" in e for e in validate({"xx": entry}))
    entry["scrape"]["fargate_max_wait_s"] = 86400
    assert validate({"xx": entry}) == []


def test_retry_is_refused_for_a_state_with_a_waf():
    """Was ddp-sync's scrape_retry.jurisdictions_excluded: ["mi"] (OPEN-53): retrying against a WAF worsens a block."""
    entry = _valid_entry()
    entry["scrape"]["retry"] = True
    assert validate({"xx": entry}) == []          # no WAF: fine
    entry["waf"]["profile"] = "cookie_provider"
    assert any("xx.scrape.retry" in e and "OPEN-53" in e for e in validate({"xx": entry}))


def test_the_real_manifest_keeps_the_values_ddp_sync_had():
    """SYNC-157: the values copied from ddp-sync's sync_schedule.yaml on 2026-11-12."""
    import yaml as _yaml
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = _yaml.safe_load(fh)
    on = lambda path: sorted(c for c, e in data.items() if e[path[0]][path[1]])  # noqa: E731
    assert on(("scrape", "sweep_import")) == ["fl", "ma", "mi", "va"]
    assert on(("scrape", "full_walk")) == ["mi", "wy"]   # wy: OPEN-1197
    assert on(("scrape", "retry")) == ["ma"]
    assert on(("waf", "scrapebot_fallback")) == ["mi"]
    assert on(("enrollment", "broker_bill_event_signal")) == []
    assert all(e["scrape"]["cadence_escalation"] for e in data.values())
    assert {c: e["scrape"]["fargate_max_wait_s"] for c, e in data.items() if e["scrape"]["fargate_max_wait_s"]} == {"ma": 86400, "mn": 259200, "de": 129600, "ny": 86400}  # ny: OPEN-1482 (24 h alert age, first full scrape ~14.2 h); mn: OPEN-1182, the one-run first load (72 h alert age); de: OPEN-1231 (36 h alert age for the first walk)


# --- OPEN-556: chamber names and the one-house flag ----------------------------------------------------------------


@pytest.mark.parametrize("dotted", [None, "chambers.unicameral", "chambers.upper", "chambers.lower"])
def test_chambers_are_required_on_every_entry(dotted):
    entry = _valid_entry()
    if dotted is None:
        del entry["chambers"]
        assert "xx.chambers: missing required field" in validate({"xx": entry})
    else:
        del entry["chambers"][dotted.split(".")[1]]
        assert f"xx.{dotted}: missing required field" in validate({"xx": entry})


@pytest.mark.parametrize("field,value", [("unicameral", "no"), ("unicameral", None), ("upper", None), ("upper", 1),
                                         ("lower", 1), ("upper", ""), ("lower", "  ")])
def test_chambers_reject_a_wrong_type_or_an_empty_name(field, value):
    entry = _valid_entry()
    entry["chambers"][field] = value
    assert any(e.startswith(f"xx.chambers.{field}:") for e in validate({"xx": entry}))


def test_chambers_reject_an_unknown_field():
    entry = _valid_entry()
    entry["chambers"]["legislature"] = "Legislature"
    assert validate({"xx": entry}) == ["xx.chambers.legislature: unknown field (not in the §4.1 schema)"]


def test_a_one_house_legislature_has_no_lower_chamber_and_a_two_house_one_needs_it():
    entry = _valid_entry()
    entry["chambers"] = {"unicameral": True, "upper": "Legislature", "lower": None}
    assert validate({"xx": entry}) == []
    entry["chambers"]["lower"] = "House of Representatives"
    assert any(e.startswith("xx.chambers.lower: must be null for a one-house") for e in validate({"xx": entry}))
    entry["chambers"] = {"unicameral": False, "upper": "Senate", "lower": None}
    assert any(e.startswith("xx.chambers.lower: a two-house legislature") for e in validate({"xx": entry}))


def test_california_is_scraping_on_its_own_task_family_and_nothing_further():
    """OPEN-1192 (go-live OPEN-1066): the advance to `scraping` sets exactly what advance-jurisdiction sets. LegBot (legbot_replica) is the one
    later addition (HELD draft, Ramon's own go naming California); search_refresh is on with the switch-on (Ramon said "California" 2026-12-16; SQL fill, no embedding); embedding, the QA sweep and the smoke test stay off."""
    ca = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["ca"]
    assert ca["status"] == "live"   # OPEN-1066: the switch-on draft sets live (Ramon said "California" 2026-12-16) (the test name and docstring still say scraping: left unchanged so this draft and #767 merge cleanly)
    assert ca["scrape"]["task_family"] == "ddp-scrapers-ca"
    assert ca["archive"]["enabled"] is True
    on = {k for k, v in ca["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # Ramon 2026-12-16: search fill on with the switch-on


def test_tennessee_is_a_live_entry():
    """OPEN-1026 (held switch-on draft): the Tennessee entry with `status: live`. The hold (no rollout before the production go note; Ramon said "Tennessee" 2026-12-16 and
    there are no other conditions) is a process hold, NOT a manifest property: this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off; search_refresh is on (search fill, no embedding). The LegBot flag is left as main has it (true)."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["tn"]
    assert e["status"] == "live"   # OPEN-1026: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # Ramon 2026-12-16: search fill on with the switch-on
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "none"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_connecticut_is_a_live_entry_with_legbot_on():
    """OPEN-1031 (entry OPEN-1347): the Connecticut entry as the held-draft PR #675 sets it. The hold (no rollout before the
    people load and Ramon's go naming Connecticut) is a process hold, NOT a manifest property: this asserts the configuration
    only. It checks the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate), that the other enrollment switches (embedding,
    search, QA sweep, smoke test) stay off, legbot_replica on (the later held draft: Ramon's own go naming Connecticut), and the inputs Ramon accepted 2026-12-08."""
    ct = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["ct"]
    assert ct["status"] == "live"   # OPEN-1031: the switch-on draft; was scraping
    assert ct["archive"]["enabled"] is True
    assert ct["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(ct["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in ct["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert ct["waf"]["profile"] == "none" and ct["waf"]["fargate_safe"] is True
    assert ct["quality"]["diff_cleaner"] == "none"
    assert (ct["chambers"]["upper"], ct["chambers"]["lower"]) == ("Senate", "House")


def test_new_jersey_is_a_live_entry_with_legbot_on():
    """OPEN-1029 (entry OPEN-1295): the New Jersey entry as the held switch-on draft sets it (status live, legbot_replica true; no replica_routing key since OPEN-1328). The hold (no rollout before the
    people load and Ramon's go naming New Jersey) is a process hold, NOT a manifest property: this asserts the configuration
    only. It checks the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate) and that every other enrollment switch stays off;
    legbot_replica is on (Ramon 2026-12-12, OPEN-1029 comment 32345: "Switch it on with Minnesota"; supersedes his 12-08 LegBot-off), plus
    the inputs Ramon accepted 2026-12-08."""
    nj = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["nj"]
    assert nj["status"] == "live"
    assert nj["archive"]["enabled"] is True
    assert nj["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(nj["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in nj["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert "replica_routing" not in nj["enrollment"]
    assert nj["waf"]["profile"] == "none" and nj["waf"]["fargate_safe"] is True
    assert nj["quality"]["diff_cleaner"] == "none"
    assert (nj["chambers"]["upper"], nj["chambers"]["lower"]) == ("Senate", "Assembly")


def test_texas_is_a_live_entry():
    """OPEN-1024 (held switch-on draft): the Texas entry with `status: live`. The hold (no rollout before the production go note; Ramon said "Tennessee" 2026-12-16 and
    Texas and the conditions in the PR body) is a process hold, NOT a manifest property: this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off. The LegBot flag is left as main has it (true).
    Ramon 2026-12-16: search_refresh is ON for this state (it goes live already indexed; SQL fill, no embedding)."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["tx"]
    assert e["status"] == "live"   # OPEN-1024: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "clean_tx_text"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_indiana_is_a_live_entry_with_legbot_on():
    """OPEN-1085: the Indiana entry as the held switch-on draft sets it (status live; was scraping under #666). The hold (no rollout before the people load and
    Ramon's go naming Indiana) is a process hold, NOT a manifest property: this asserts the configuration only. It checks
    the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate) and that legbot_replica is on (Ramon 2026-12-14: 'Turn it on with the switch-on'; it only allows
    hand-started runs on the closed 2026 session and picks up 2027 bills once they exist) and every other enrollment switch stays off,
    plus the inputs Ramon accepted 2026-12-08."""
    ind = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["in"]
    assert ind["status"] == "live"
    assert ind["archive"]["enabled"] is True
    assert ind["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(ind["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in ind["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert ind["enrollment"]["legbot_replica"] is True
    assert ind["waf"]["profile"] == "cookie_provider" and ind["waf"]["fargate_safe"] is True  # OPEN-1681: true so the archive does not require a published cookie file (Florida shape)
    assert ind["quality"]["diff_cleaner"] == "clean_in_text"  # OPEN-1687: core main has _clean_in_text (OPEN-1674); was none
    assert (ind["chambers"]["upper"], ind["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_ohio_is_a_live_entry():
    """OPEN-992 (held switch-on draft): the Ohio entry with `status: live`. The hold (no rollout before Ramon's own go naming
    Ohio and the conditions in the PR body) is a process hold, NOT a manifest property: this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off; search_refresh is on (search fill, no embedding). The LegBot flag is NOT pinned here: it has its own held draft, so the two drafts can merge in either order."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["oh"]
    assert e["status"] == "live"   # OPEN-992: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on - {'legbot_replica'} == {'people_refresh', 'cloud_path', 'search_refresh', 'embedding'}  # Ramon 2026-12-16: search fill on with the switch-on
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "clean_oh_text"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_illinois_is_a_live_entry_with_legbot_on():
    """OPEN-1027: the Illinois entry as the held switch-on draft sets it (status live; was scraping under #702). The hold
    (Ramon's own go naming Illinois) is a process hold, not a manifest property, so this asserts the configuration only:
    the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh,
    cloud_path, scrape.load_on_fargate) plus legbot_replica on (Ramon 2026-12-14: 'Turn LegBot on with the switch-on'); every other enrollment switch stays off."""
    il = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["il"]
    assert il["status"] == "live"
    assert il["archive"]["enabled"] is True
    assert il["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(il["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in il["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert il["enrollment"]["legbot_replica"] is True
    assert il["waf"]["fargate_safe"] is True
    assert il["votes"]["named_votes_source"] == "legiscan"
    assert (il["chambers"]["upper"], il["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_new_york_is_a_live_entry():
    """OPEN-1083 (held switch-on draft): the New York entry with `status: live`. The hold (no rollout before the production go note; Ramon said "New York" 2026-12-16 and
    the pause plan is in the PR body) is a process hold, NOT a manifest property: this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off; search_refresh is on (search fill, no embedding). The LegBot flag is NOT pinned here: it has its own held draft, so the two drafts can merge in either order."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["ny"]
    assert e["status"] == "live"   # OPEN-1083: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on - {'legbot_replica'} == {'people_refresh', 'cloud_path', 'search_refresh', 'embedding'}  # Ramon 2026-12-16: search fill on with the switch-on
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "clean_ny_text"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Senate", "Assembly")


def test_new_hampshire_is_a_live_entry_with_legbot_on():
    """OPEN-1030: the New Hampshire entry as the held switch-on draft sets it (status live; was scraping). The hold
    (Ramon's own go naming New Hampshire) is a process hold, not a manifest property, so this asserts the configuration only:
    the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate)
    plus legbot_replica on (already true since #749; Ramon 2026-12-14: 'Turn LegBot on with the switch-on', as relayed by the PM);
    every other enrollment switch stays off."""
    nh = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["nh"]
    assert nh["status"] == "live"
    assert nh["archive"]["enabled"] is True
    assert nh["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(nh["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in nh["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert nh["enrollment"]["legbot_replica"] is True
    assert nh["waf"]["fargate_safe"] is True
    assert (nh["chambers"]["upper"], nh["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_colorado_is_a_live_entry():
    """OPEN-1018 (held switch-on draft): the Colorado entry with `status: live`. The hold (no rollout before the production go note; Ramon said "Tennessee" 2026-12-16 and
    Colorado and the conditions in the PR body) is a process hold, NOT a manifest property: this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off. The LegBot flag is left as main has it (true).
    Ramon 2026-12-16: search_refresh is ON for this state (it goes live already indexed; SQL fill, no embedding)."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["co"]
    assert e["status"] == "live"   # OPEN-1018: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "none"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_kansas_is_a_live_entry_with_legbot_on():
    """OPEN-974: the Kansas entry as the held switch-on draft sets it (status live; was scraping under OPEN-1540). The hold
    (Ramon's own go naming Kansas) is a process hold, not a manifest property, so this asserts the configuration only:
    the five lines advance-jurisdiction sets (status, archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate)
    plus legbot_replica on (already true since #755; Ramon 2026-12-14: 'Turn LegBot on with the switch-on', as relayed by the PM);
    every other enrollment switch stays off."""
    ks = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["ks"]
    assert ks["status"] == "live"
    assert ks["archive"]["enabled"] is True
    assert ks["scrape"]["load_on_fargate"] is True   # OPEN-1441 / #679: the fifth line; false fails the validator for scraping
    assert len(ks["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in ks["enrollment"].items() if v is True}
    assert on == {"people_refresh", "cloud_path", "legbot_replica", "search_refresh", "embedding"}  # OPEN-1022: search table filled
    assert ks["enrollment"]["legbot_replica"] is True
    assert ks["waf"]["profile"] == "none" and ks["waf"]["fargate_safe"] is True
    assert (ks["chambers"]["upper"], ks["chambers"]["lower"]) == ("Senate", "House of Representatives")


def test_district_of_columbia_is_a_live_entry():
    """OPEN-1070 (held switch-on draft): the District of Columbia entry with `status: live`. The hold (no rollout before broker release 2 is live and the Ward 4 row is ended; Ramon said "DC" 2026-12-15) is a process hold, NOT a manifest property:
    this asserts the configuration only.
    The five lines advance-jurisdiction set stay (archive.enabled, people_refresh, cloud_path, scrape.load_on_fargate); embedding,
    the QA sweep, the smoke test and the broker event signal stay off; search_refresh is on (search fill, no embedding). The LegBot flag is NOT pinned here: it has its own held draft, so the two drafts can merge in either order."""
    e = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))["dc"]
    assert e["status"] == "live"   # OPEN-1070: the switch-on draft; was scraping
    assert e["archive"]["enabled"] is True
    assert e["scrape"]["load_on_fargate"] is True
    assert len(e["enrollment"]) == 9  # OPEN-1724: + embedding_sessions
    on = {k for k, v in e["enrollment"].items() if v is True}
    assert on - {'legbot_replica'} == {'people_refresh', 'cloud_path', 'search_refresh', 'embedding'}  # Ramon 2026-12-16: search fill on with the switch-on
    assert "replica_routing" not in e["enrollment"]
    assert e["waf"]["profile"] == "none" and e["waf"]["fargate_safe"] is True
    assert e["quality"]["diff_cleaner"] == "none"
    assert (e["chambers"]["upper"], e["chambers"]["lower"]) == ("Council of the District of Columbia", None)


def test_the_real_manifest_names_each_legislatures_chambers():
    """OPEN-556: the values checked against each legislature's own site (see the PR). Pinned so a wrong edit is seen."""
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    names = {c: (e["chambers"]["upper"], e["chambers"]["lower"]) for c, e in data.items()}
    assert [c for c, e in data.items() if e["chambers"]["unicameral"]] == ["ne", "dc"]
    assert names["ne"] == ("Legislature", None)
    assert names["dc"] == ("Council of the District of Columbia", None)   # OPEN-1176: the Council of the District of Columbia is one house
    assert names["va"] == ("Senate", "House of Delegates")
    assert names["md"] == ("Senate", "House of Delegates")  # OPEN-674: Maryland Manual, mgaleg.maryland.gov
    assert names["wv"] == ("Senate", "House of Delegates")  # OPEN-994: draft; source recheck noted in the manifest comment
    assert names["nv"] == ("Senate", "Assembly")
    assert names["ny"] == ("Senate", "Assembly")  # OPEN-1084: from the scraper's own code, not a rendered legislature page (OPEN-556); recheck pending
    assert names["ca"] == ("Senate", "Assembly")  # OPEN-1192: from the scraper's own code, recheck pending
    assert names["nj"] == ("Senate", "Assembly")  # OPEN-1295: the legislature's site navigation; "General Assembly" is the formal name only
    assert names["sc"] == ("Senate", "House of Representatives")  # OPEN-1302: scstatehouse.gov home page (checked 2026-11-29)
    assert names["wi"] == ("Senate", "Assembly")  # OPEN-1235: Blue Book (legis.wisconsin.gov); the lower house is the Assembly
    assert names["ct"] == ("Senate", "House")  # OPEN-1347: the legislature's download page labels "House" / "Senate"; not re-read live
    house = {c for c, (upper, lower) in names.items() if (upper, lower) == ("Senate", "House of Representatives")}
    assert house == set(data) - {"ne", "va", "nv", "md", "wv", "dc", "nj", "ny", "ca", "wi", "ct"}


# --- OPEN-555: per-state values moved out of code (scraper_module, ocd_id, fetch limits, vote-reading values) ---------

OPEN555_FIELDS = ["scraper_module", "ocd_id", "votes", "scrape.session_list_attempts", "scrape.session_list_backoff_s",
                  "waf.requests_per_minute", "waf.max_consecutive_blocks", "waf.max_attempts",
                  "waf.cooldown_after_failures", "waf.cooldown_s", "votes.house_speaker_by_session",
                  "votes.senate_president_by_session", "votes.bare_key_session"]


# OPEN-764: Louisiana's sessions of the 2024-2028 term, as scrapers/la/__init__.py names them
LA_2024_TERM = ("2024", "2024s1", "2024s2", "2024s3", "2025", "2025s1", "2026")


@pytest.mark.parametrize("dotted", OPEN555_FIELDS)
def test_open555_fields_are_required_on_every_entry(dotted):
    entry = _valid_entry()
    *blocks, leaf = dotted.split(".")
    node = entry
    for block in blocks:
        node = node[block]
    del node[leaf]
    assert f"xx.{dotted}: missing required field" in validate({"xx": entry})


@pytest.mark.parametrize("dotted,value", [
    ("scraper_module", 1), ("scraper_module", "US"), ("scraper_module", "scrapers.fl"), ("scraper_module", ""),
    ("ocd_id", None), ("ocd_id", "ocd-jurisdiction/country:us/state:ts"), ("ocd_id", "state:ts"),
    ("scrape.session_list_attempts", 0), ("scrape.session_list_attempts", "3"), ("scrape.session_list_backoff_s", -1),
    ("scrape.session_list_backoff_s", True),
    ("votes.bare_key_session", 2025), ("votes.bare_key_session", " "), ("votes.house_speaker_by_session", []),
    ("votes.house_speaker_by_session", {"194th": ""}), ("votes.house_speaker_by_session", {"194th": None}),
    ("votes.senate_president_by_session", []), ("votes.senate_president_by_session", "Cameron Henry"),
    ("votes.senate_president_by_session", {"2026": " "}), ("votes.senate_president_by_session", {"2026": None}),
    ("votes.senate_president_by_session", {2026: "Cameron Henry"}),
    # OPEN-785: a dated session needs quoted 'YYYY-MM-DD' days, each with a name
    ("votes.house_speaker_by_session", {"2026": {}}),
    ("votes.house_speaker_by_session", {"2026": {datetime.date(2026, 5, 7): "Chris Blazejewski"}}),
    ("votes.house_speaker_by_session", {"2026": {"May 7": "Chris Blazejewski"}}),
    ("votes.house_speaker_by_session", {"2026": {"2026-01-06": "Joe Shekarchi", "2026-05-07": " "}}),
    ("votes.senate_president_by_session", {"2026": {"2026-05-07": None}}),
    # a dated session is only for la and ri (this entry is "xx"), whose scrapers read utils/presiding_officers.py
    ("votes.house_speaker_by_session", {"2026": {"2026-01-06": "Joe Shekarchi", "2026-05-07": "Chris Blazejewski"}}),
])
def test_open555_fields_reject_a_wrong_value(dotted, value):
    entry = _valid_entry()
    *blocks, leaf = dotted.split(".")
    node = entry
    for block in blocks:
        node = node[block]
    node[leaf] = value
    assert any(e.startswith(f"xx.{dotted}") for e in validate({"xx": entry})), validate({"xx": entry})


@pytest.mark.parametrize("field", ["house_speaker_by_session", "senate_president_by_session"])
def test_open785_a_session_whose_officer_changed_maps_first_days_to_names(field):
    entry = _valid_entry()
    entry["ocd_id"], entry["scraper_module"] = "ocd-jurisdiction/country:us/state:ri/government", "ri"
    entry["votes"][field] = {"2025": "Joe Shekarchi",
                             "2026": {"2026-01-06": "Joe Shekarchi", "2026-05-07": "Chris Blazejewski"}}
    assert validate({"ri": entry}) == []
    for day in ("2026-13-40", "2026-02-30", "2026-05-07\n", " 2026-05-07"):
        entry["votes"][field]["2026"] = {"2026-01-06": "Joe Shekarchi", day: "Chris Blazejewski"}
        assert [e for e in validate({"ri": entry}) if e.startswith(f"ri.votes.{field}")], day


@pytest.mark.parametrize("value", ["ocd-jurisdiction/country:us/government",
                                   "ocd-jurisdiction/country:us/district:dc/government",
                                   "ocd-jurisdiction/country:us/territory:pr/government"])
def test_open555_ocd_id_accepts_us_districts_and_territories(value):
    entry = _valid_entry()
    entry["ocd_id"] = value
    assert validate({"xx": entry}) == []


@pytest.mark.parametrize("field", ["requests_per_minute", "max_consecutive_blocks", "max_attempts",
                                   "cooldown_after_failures", "cooldown_s"])
def test_open555_fetch_limits_are_null_without_a_waf_profile(field):
    entry = _valid_entry()
    entry["waf"][field] = 3
    assert any(e.startswith(f"xx.waf.{field}: must be null for a state with no WAF profile")
               for e in validate({"xx": entry}))
    entry["waf"]["profile"] = "cookie_provider"
    entry["waf"]["requests_per_minute"] = entry["waf"]["requests_per_minute"] or 10
    entry["waf"]["max_consecutive_blocks"] = entry["waf"]["max_consecutive_blocks"] or 3
    assert validate({"xx": entry}) == []
    entry["waf"][field] = 0
    assert any(e.startswith(f"xx.waf.{field}: must be null or a positive whole number") for e in validate({"xx": entry}))


@pytest.mark.parametrize("field", ["requests_per_minute", "max_consecutive_blocks"])
def test_open555_a_waf_profile_needs_its_rate_and_block_limit(field):
    """openstates-core's resilience profile reads these two; the other three are optional (mi has none of them)."""
    entry = _valid_entry()
    entry["waf"].update(profile="cookie_provider", requests_per_minute=10, max_consecutive_blocks=3)
    assert validate({"xx": entry}) == []
    entry["waf"][field] = None
    assert any(e.startswith(f"xx.waf.{field}: a state with a WAF profile") for e in validate({"xx": entry}))


def test_open555_the_real_manifest_carries_todays_constants():
    """The values written out by hand from the constants each reader keeps as its fallback (openstates-core
    resilience_profiles.py, openstates-scrapers mi/fl/ut/ma/nc, qa_primitives.ocd_jurisdiction_id's rule), so the
    manifest and the fallbacks agree until step 4 deletes the constants."""
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    limits = ("requests_per_minute", "max_consecutive_blocks", "max_attempts", "cooldown_after_failures", "cooldown_s")
    assert {c: tuple(e["waf"][f] for f in limits) for c, e in data.items() if e["waf"]["profile"] != "none"} == {
        "mi": (10, 3, None, None, None),
        "fl": (10, 3, 3, 3, 300),
        "in": (4, 3, None, None, None),  # OPEN-1569: the OPEN-1566 pilot pace; Michigan's block count
    }
    assert all(all(e["waf"][f] is None for f in limits) for e in data.values() if e["waf"]["profile"] == "none")
    retries = {c: (e["scrape"]["session_list_attempts"], e["scrape"]["session_list_backoff_s"]) for c, e in data.items()}
    assert {c: v for c, v in retries.items() if v != (None, None)} == {"ut": (3, 2)}
    speakers = {c: e["votes"]["house_speaker_by_session"] for c, e in data.items()}
    assert {c: v for c, v in speakers.items() if v is not None} == {
        "ma": {"192nd": "Ronald Mariano", "193rd": "Ronald Mariano", "194th": "Ronald Mariano"},
        "id": {"2026": "Mike Moyle"},  # OPEN-664: scrapers/id/voter_names.py
        "ms": {s: "Jason White" for s in ("2024", "20241E", "20242E", "2025", "20251E", "2026", "20261E", "20262E", "20263E", "2027")},  # OPEN-731, OPEN-1389, OPEN-1575
        "mo": {"2023": "Dean Plocher", "2024": "Dean Plocher",  # OPEN-738: scrapers/mo/voter_names.py
               **{s: "Jonathan Patterson" for s in ("2025", "2025S1", "2025S2", "2026")}},
        "la": {s: "Phillip DeVillier" for s in LA_2024_TERM},  # OPEN-764: scrapers/la/voter_names.py
        # OPEN-785: Speaker Shekarchi until the House elected Blazejewski on 2026-05-07 (House Journal of that day)
        "ri": {"2026": {"2026-01-06": "Joe Shekarchi", "2026-05-07": "Chris Blazejewski"}},
        # OPEN-790: Speaker Hilbert for the whole 60th Legislature (House Journals, Jan 7 2025 and Feb 2 2026)
        "ok": {"2025": "Kyle Hilbert", "2026": "Kyle Hilbert"},
        # OPEN-815: Speaker Peña-Melnyk since 2025 (mgaleg.maryland.gov member pages pena and jones)
        "md": {"2026": "Joseline Peña-Melnyk", "2026s1": "Joseline Peña-Melnyk"},
        # OPEN-1530, OPEN-1585 (key = the session string the NY scraper passes): Speaker Heastie (nyassembly.gov home page, read 2026-12-10); 2027-2028 not added until the site names one
        "ny": {"2025-2026": "Carl Heastie"}}
    presidents = {c: e["votes"]["senate_president_by_session"] for c, e in data.items()}
    assert {c: v for c, v in presidents.items() if v is not None} == {
        "la": {s: "Cameron Henry" for s in LA_2024_TERM},  # OPEN-764
        "ri": {"2026": "Val Lawson"},  # OPEN-785
        "md": {"2026": "Bill Ferguson", "2026s1": "Bill Ferguson"},  # OPEN-815: President since 2020-01-08
        "co": {"2026A": "James Coleman"}}  # OPEN-1565: scrapers/co/bills.py, the Senate roll's "President" line
    bare = {c: e["votes"]["bare_key_session"] for c, e in data.items()}
    assert {c: v for c, v in bare.items() if v is not None} == {"nc": "2025"}
    assert {c: e["scraper_module"] for c, e in data.items() if e["scraper_module"] != c} == {"us": "usa"}
    for code, entry in data.items():
        expected = ("ocd-jurisdiction/country:us/government" if code == "us"
                    else "ocd-jurisdiction/country:us/district:dc/government" if code == "dc"   # OPEN-1176: DC is a district
                    else f"ocd-jurisdiction/country:us/state:{code}/government")
        assert entry["ocd_id"] == expected, code


def test_open555_two_entries_may_not_share_a_scraper_module():
    """code_for_scraper_module() maps a module back to one entry; a shared one would route by file order."""
    a, b = _valid_entry(), _valid_entry()
    b["ocd_id"] = "ocd-jurisdiction/country:us/state:tt/government"
    assert validate({"ts": a, "tt": b}) == ["ts, tt: scraper_module 'ts' is used by more than one entry; each "
                                            "jurisdiction has its own scraper module"]
    b["scraper_module"] = "tt"
    assert validate({"ts": a, "tt": b}) == []


def test_quality_accepted_unmatched_voters_is_optional_and_a_list_of_names():
    # OPEN-855: optional, so the states without one stay valid; when present, a list of printed names.
    entry = _valid_entry()
    assert validate({"ts": entry}) == []
    entry["quality"]["accepted_unmatched_voters"] = ["Mr. Speaker"]
    assert validate({"ts": entry}) == []
    entry["quality"]["accepted_unmatched_voters"] = "Mr. Speaker"
    assert any("ts.quality.accepted_unmatched_voters: expected list" in e for e in validate({"ts": entry}))
    entry["quality"]["accepted_unmatched_voters"] = ["Mr. Speaker", ""]
    assert any("every entry must be a printed name" in e for e in validate({"ts": entry}))


# ---------------------------------------------------------------------------------------------------
# OPEN-1053: enrollment.legbot_send_abstract (OPEN-929) is gone; the validator rejects it and says why.
# ---------------------------------------------------------------------------------------------------


def test_legbot_send_abstract_is_rejected_and_the_error_says_why():
    for value in (True, False):
        entry = _valid_entry()
        entry["enrollment"]["legbot_send_abstract"] = value
        errors = validate({"ts": entry})
        assert len(errors) == 1 and errors[0].startswith("ts.enrollment.legbot_send_abstract: unknown field")
        assert "removed by OPEN-1053" in errors[0]


def test_the_real_manifest_has_no_legbot_send_abstract():
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    assert not [c for c, e in data.items() if "legbot_send_abstract" in e["enrollment"]]


# OPEN-887: scrape.probe_urls is optional, a list of "https://host" / "http://host" with no path
@pytest.mark.parametrize("bad", ["https://a.example.gov/path", "a.example.gov", "ftp://a.example.gov", "", 7, None])
def test_probe_urls_rejects_an_entry_that_is_not_a_bare_http_origin(bad):
    entry = _valid_entry()
    entry["scrape"]["probe_urls"] = [bad]
    assert any("xx.scrape.probe_urls" in e for e in validate({"xx": entry}))


def test_probe_urls_must_be_a_list_and_may_be_left_out():
    entry = _valid_entry()
    assert validate({"xx": entry}) == []
    entry["scrape"]["probe_urls"] = "https://a.example.gov"
    assert any("xx.scrape.probe_urls" in e for e in validate({"xx": entry}))
    entry["scrape"]["probe_urls"] = ["https://a.example.gov", "http://b.example.gov"]
    assert validate({"xx": entry}) == []


# OPEN-1202: scrape.probe_extra_hosts is optional: plain host names a probe's --also-host may name for this state
@pytest.mark.parametrize("bad", ["https://sosmt.gov", "sosmt.gov/elections", "sosmt.gov:443", "user@sosmt.gov", "10.0.0.1", "SosMT.gov", "sosmt", "", 7, None])
def test_probe_extra_hosts_rejects_an_entry_that_is_not_a_plain_lower_case_host_name(bad):
    entry = _valid_entry()
    entry["scrape"]["probe_extra_hosts"] = [bad]
    assert any("xx.scrape.probe_extra_hosts" in e for e in validate({"xx": entry}))


def test_probe_extra_hosts_must_be_a_list_and_may_be_left_out():
    entry = _valid_entry()
    assert validate({"xx": entry}) == []
    entry["scrape"]["probe_extra_hosts"] = "sosmt.gov"
    assert any("xx.scrape.probe_extra_hosts" in e for e in validate({"xx": entry}))
    entry["scrape"]["probe_extra_hosts"] = ["sosmt.gov", "files.example.gov"]
    assert validate({"xx": entry}) == []


# OPEN-1136: scrape.task_family is optional (SYNC-217): null/absent, or a family name, optionally ":<revision>"; never the database family
def _with_family(value):
    entry = _valid_entry()
    entry["scrape"]["task_family"] = value
    return validate({"xx": entry})


@pytest.mark.parametrize("ok", [None, "ddp-scrapers", "ddp-scrapers-ca", "ddp-scrapers-ca:7", "a", "A_b-9", "x" * 255, "x" * 255 + ":12", "ddp-scrapers-ca:123456"])
def test_task_family_accepts_null_and_a_plain_family_name_with_an_optional_revision(ok):
    assert _with_family(ok) == []


def test_task_family_may_be_left_out_and_only_california_in_the_real_manifest_names_one():
    assert validate({"xx": _valid_entry()}) == []
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    assert {c: e["scrape"]["task_family"] for c, e in data.items() if "task_family" in e["scrape"]} == {"ca": "ddp-scrapers-ca"}  # OPEN-1192


@pytest.mark.parametrize("bad", ["", " ", "has space", "a:b", "a:", ":7", "a:7:8", "a:x", "ddp scrapers", "a/b", "ä", "x" * 256, "a.b", "ddp-scrapers-ca\n", "ddp-scrapers-ca:7\n", "\nddp-scrapers-ca", "ddp-scrapers-ca:1234567"])
def test_task_family_rejects_what_is_not_a_family_name(bad):
    errors = _with_family(bad)
    assert any("xx.scrape.task_family" in e for e in errors)


@pytest.mark.parametrize("bad", [7, True, ["ddp-scrapers-ca"], {"a": 1}])
def test_task_family_rejects_a_value_that_is_not_a_string(bad):
    assert any("xx.scrape.task_family" in e for e in _with_family(bad))


@pytest.mark.parametrize("spelling", [
    "ddp-scrapers-db",
    "ddp-scrapers-db:12",
    "DDP-Scrapers-DB",
    "arn:aws:ecs:us-east-1:111122223333:task-definition/ddp-scrapers-db:12",
    "arn:aws:ecs:us-east-1:111122223333:task-definition/ddp-scrapers-db",
    "ddp-scrapers-db ",
])
def test_the_database_family_is_refused_under_every_spelling(spelling):
    errors = _with_family(spelling)
    assert any("xx.scrape.task_family" in e and "database family" in e for e in errors), errors


@pytest.mark.parametrize("fine", ["ddp-scrapers", "ddp-scrapers-ca", "ddp-scrapers-database-x", "my-ddp-scrapers-ca"])
def test_other_families_that_merely_look_similar_are_not_the_database_family(fine):
    # only a name that CONTAINS the database family's whole name is refused; these do not ("ddp-scrapers-database-x" contains "ddp-scrapers-d" only)
    assert _with_family(fine) == []


# SYNC-228: scrape.load_timeout_s is optional: absent/null = ddp-sync's shared load limit; else a positive whole number of seconds
def _with_load_limit(value):
    entry = _valid_entry()
    entry["scrape"]["load_timeout_s"] = value
    return validate({"xx": entry})


@pytest.mark.parametrize("ok", [None, 1, 7200, 28800, 604800])
def test_load_timeout_s_accepts_null_and_a_positive_whole_number(ok):
    assert _with_load_limit(ok) == []


def test_load_timeout_s_may_be_left_out_and_only_minnesota_in_the_real_manifest_sets_it():
    assert validate({"xx": _valid_entry()}) == []
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    assert [c for c, e in data.items() if "load_timeout_s" in e["scrape"]] == ["mn"]  # Ramon 12-03: no practical limit for the first load
    assert data["mn"]["scrape"]["load_timeout_s"] == 7 * 24 * 3600


@pytest.mark.parametrize("bad", [0, -1, True, False, "28800", 1.5, [28800], 604801, 10**30])
def test_load_timeout_s_rejects_what_is_not_a_positive_whole_number(bad):
    assert any("xx.scrape.load_timeout_s" in e for e in _with_load_limit(bad))


# --- OPEN-1421: votes.named_votes_source (optional; only "legiscan") -------------------------------------------------

def test_named_votes_source_is_optional_and_legiscan_is_accepted():
    entry = _valid_entry()
    assert validate({"xx": entry}) == []                    # absent: every other state
    entry["votes"]["named_votes_source"] = None
    assert validate({"xx": entry}) == []
    entry["votes"]["named_votes_source"] = "legiscan"
    assert validate({"xx": entry}) == []


@pytest.mark.parametrize("value", ["LegiScan", "openstates", "", " ", 1, True, ["legiscan"]])
def test_named_votes_source_rejects_anything_but_legiscan(value):
    entry = _valid_entry()
    entry["votes"]["named_votes_source"] = value
    assert any(e.startswith("xx.votes.named_votes_source") for e in validate({"xx": entry})), validate({"xx": entry})


def test_votes_block_still_rejects_an_unknown_field():
    entry = _valid_entry()
    entry["votes"]["named_votes_sauce"] = "legiscan"
    assert any("named_votes_sauce" in e and "unknown field" in e for e in validate({"xx": entry}))


# OPEN-1467: scrape.start_margin_days is optional (absent = the collector's default); else a whole number of days from 1 to 60
def _with_margin(value):
    entry = _valid_entry()
    entry["scrape"]["start_margin_days"] = value
    return validate({"xx": entry})


@pytest.mark.parametrize("ok", [1, 7, 14, 60])
def test_start_margin_days_accepts_a_whole_number_of_days(ok):
    assert _with_margin(ok) == []


def test_start_margin_days_may_be_left_out_and_no_state_in_the_real_manifest_sets_it():
    assert validate({"xx": _valid_entry()}) == []
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    assert [c for c, e in data.items() if "start_margin_days" in e["scrape"]] == []


@pytest.mark.parametrize("bad", [0, -1, True, False, "7", 1.5, None, [7], 61, 10**30])
def test_start_margin_days_rejects_what_is_not_a_whole_number_of_days_from_1_to_60(bad):
    assert any("xx.scrape.start_margin_days" in e for e in _with_margin(bad))


def test_the_collector_and_the_validator_agree_on_the_largest_margin():
    import cloud_collector
    assert cloud_collector.MAX_START_MARGIN_DAYS == MAX_START_MARGIN_DAYS


# --- OPEN-1505: a city is its own entry, keyed <state>-<place>, with a place: open-data id ---------------------------
# The placeholder lives only here: "xx" is not a state and "sampletown" is not a city. The real manifest holds no city.

def _city_entry(key="xx-sampletown", place=None):
    entry = _valid_entry()
    entry["scraper_module"] = key.replace("-", "_")
    entry["ocd_id"] = f"ocd-jurisdiction/country:us/state:{key[:2]}/place:{place or key[3:]}/government"
    return entry


def test_open1505_a_placeholder_city_entry_validates_next_to_a_state_and_dc():
    dc = _valid_entry()
    dc["scraper_module"], dc["ocd_id"] = "dc", "ocd-jurisdiction/country:us/district:dc/government"
    xx = _valid_entry()
    xx["scraper_module"], xx["ocd_id"] = "xx", "ocd-jurisdiction/country:us/state:xx/government"
    assert validate({"xx": xx, "dc": dc, "xx-sampletown": _city_entry(), "xx-sample_town": _city_entry("xx-sample_town")}) == []


@pytest.mark.parametrize("key", ["xx-Sampletown", "xx-", "-sampletown", "xxx-sampletown", "x-sampletown", "xx-sample-town",
                                 "xx-1town", "xx-sample town", "xx-sampletown-"])
def test_open1505_a_malformed_city_key_is_rejected(key):
    errors = validate({key: _city_entry()})
    assert any(e.startswith(f"{key}: ") and ("a city key must be" in e or "jurisdiction key should be" in e) for e in errors), errors


@pytest.mark.parametrize("ocd", [
    "ocd-jurisdiction/country:us/state:xx/place:/government",
    "ocd-jurisdiction/country:us/state:xx/place:Sampletown/government",
    "ocd-jurisdiction/country:us/state:xx/place:sample-town/government",
    "ocd-jurisdiction/country:us/place:sampletown/government",
    "ocd-jurisdiction/country:us/state:xx/government",          # the state's id on a city key
    "ocd-jurisdiction/country:us/state:xx/place:sampletown",    # no /government
    "ocd-jurisdiction/country:us/state:xx/place:sampletown/government/extra",
])
def test_open1505_a_malformed_city_ocd_id_is_rejected(ocd):
    entry = _city_entry()
    entry["ocd_id"] = ocd
    assert validate({"xx-sampletown": entry}) == [
        f"xx-sampletown.ocd_id: a city entry must look like ocd-jurisdiction/country:us/state:<xx>/place:<place>/government, got {ocd!r}"]


def test_open1505_the_city_key_and_its_id_must_name_the_same_state_and_place():
    entry = _city_entry()
    entry["ocd_id"] = "ocd-jurisdiction/country:us/state:yy/place:sampletown/government"
    assert validate({"xx-sampletown": entry}) == [
        "xx-sampletown.ocd_id: names state 'yy' and place 'sampletown' but the key 'xx-sampletown' names state 'xx' and place "
        "'sampletown'; they must match"]
    entry["ocd_id"] = "ocd-jurisdiction/country:us/state:xx/place:othertown/government"
    assert any("names state 'xx' and place 'othertown'" in e for e in validate({"xx-sampletown": entry}))


def test_open1505_a_place_id_is_refused_on_a_state_key():
    entry = _valid_entry()
    entry["ocd_id"] = "ocd-jurisdiction/country:us/state:xx/place:sampletown/government"
    errors = validate({"xx": entry})
    assert len(errors) == 1 and errors[0].startswith("xx.ocd_id: must look like ocd-jurisdiction/country:us/state:<xx>/government")


def test_open1505_two_city_entries_may_not_share_an_open_data_id():
    # a city entry copied under a second key is refused for both reasons: the id does not match the new key, and it is shared
    c, d = _city_entry(), _city_entry("xx-othertown")
    d["ocd_id"] = c["ocd_id"]
    errors = validate({"xx-sampletown": c, "xx-othertown": d})
    assert ("xx-sampletown, xx-othertown: ocd_id 'ocd-jurisdiction/country:us/state:xx/place:sampletown/government' is used by "
            "more than one entry; each jurisdiction has its own open-data id") in errors
    assert any("they must match" in e for e in errors)


def test_open1505_state_entries_sharing_an_id_are_left_as_they_were():
    """Existing behaviour pinned: the state entries' ids are not cross-checked (test fixtures of other suites share one)."""
    a, b = _valid_entry(), _valid_entry()
    b["scraper_module"] = "tt"
    assert validate({"ts": a, "tt": b}) == []


def test_open1505_the_real_manifest_holds_no_city_entry():
    """Phase 1(a) adds the shape only; a real city waits for its own ticket and the owner's go. The ticket that adds the first real
    city entry removes this guard in the same PR."""
    assert not [k for k in load_and_validate(DEFAULT_MANIFEST_PATH)[0] if "-" in k]


# --- OPEN-1640: a jurisdiction's map layers and seat names are data (`layers:`) --------------------------------------

def _dc_layers():
    return [{"id": "council", "label": "Council wards", "id_pattern": r"^DC000(?P<n>[1-8])C$",
             "drawn": [f"DC000{n}C" for n in range(1, 9)], "seat_label": "Ward {n}",
             "shared_seat": {"id": "DC0000C", "label": "At-large"}}]


def _with_layers(layers, unicameral=True):
    entry = _valid_entry()
    entry["chambers"] = ({"unicameral": True, "upper": "Council", "lower": None} if unicameral else entry["chambers"])
    entry["layers"] = layers
    return {"xx": entry}


def test_open1640_a_jurisdiction_without_layers_is_unchanged_and_dc_shape_validates():
    assert validate({"xx": _valid_entry()}) == []
    assert validate(_with_layers(_dc_layers())) == []


def _break(mutate):
    layers = _dc_layers()
    mutate(layers[0])
    return validate(_with_layers(layers))


@pytest.mark.parametrize("mutate,fragment", [
    (lambda l: l.pop("label"), "xx.layers[0].label: missing required field"),
    (lambda l: l.update(drawn="DC0001C"), "xx.layers[0].drawn: expected list"),
    (lambda l: l.update(extra=1), "xx.layers[0].extra: unknown field"),
    (lambda l: l.update(id="wards"), "is not a layer name"),
    (lambda l: l.update(label=" "), "xx.layers[0].label: must not be empty"),
    (lambda l: l.update(id_pattern="^DC(["), "not a regular expression"),
    (lambda l: l.update(id_pattern=r"^DC000[1-8]C$"), "must have a named group (?P<n>"),
    (lambda l: l.update(drawn=["DC0001C", "DC0001C"]), "lists a district id twice"),
    (lambda l: l.update(drawn=[]), "drawn: must list at least one"),
    (lambda l: l.update(drawn=["DC0001C", "DC0009C"]), "'DC0009C' is not a string matching id_pattern"),
    (lambda l: l.update(id_pattern=r"DC000(?P<n>[1-8])C", drawn=["DC0001CX"]), "'DC0001CX' is not a string matching"),
    (lambda l: l.update(drawn=["DC0001C", 5]), "5 is not a string matching id_pattern"),
    (lambda l: l.update(id_pattern=r"^DC000(?P<n>[1-8A])C$", drawn=["DC000AC"]), "the group n must be the seat number"),
    (lambda l: l.update(seat_label="Ward"), "must hold the plain field {n}"),
    (lambda l: l.update(seat_label="Ward {x}"), "must hold the plain field {n}"),
    (lambda l: l.update(seat_label="Ward {n} {x}"), "must hold the plain field {n}"),
    (lambda l: l.update(seat_label="Ward {{n}}"), "must hold the plain field {n}"),
    (lambda l: l.update(seat_label="Ward {n:03d}"), "must hold the plain field {n}"),
    (lambda l: l.update(seat_label="Ward {n"), "must hold the plain field {n}"),
    (lambda l: l["shared_seat"].update(id="DC0003C"), "matches id_pattern; the shared seat"),
    (lambda l: l["shared_seat"].update(label=""), "shared_seat.label: must not be empty"),
    (lambda l: l["shared_seat"].pop("id"), "shared_seat.id: missing required field"),
])
def test_open1640_layer_rules(mutate, fragment):
    assert any(fragment in e for e in _break(mutate)), _break(mutate)


def test_open1640_layers_must_be_a_nonempty_list_with_unique_ids_and_a_council_needs_a_one_house_legislature():
    assert any("must list at least one layer" in e for e in validate(_with_layers([])))
    assert any("expected list" in e for e in validate(_with_layers("council")))
    assert any("expected a mapping" in e for e in validate(_with_layers(["council"])))
    assert any("is listed twice" in e for e in validate(_with_layers(_dc_layers() * 2)))
    assert any("needs xx.chambers.unicameral: true" in e for e in validate(_with_layers(_dc_layers(), unicameral=False)))


def test_open1640_a_layer_needs_the_chambers_block_whatever_its_kind():
    entry = _with_layers([dict(_dc_layers()[0], id="state_house")])["xx"]
    del entry["chambers"]   # chambers is a required field of every entry; the layers rules do not replace that
    assert "xx.chambers: missing required field" in validate({"xx": entry})


def test_open1640_the_real_manifest_gives_dc_its_ward_layer_and_no_other_jurisdiction_has_layers():
    with open(DEFAULT_MANIFEST_PATH) as fh:
        data = yaml.safe_load(fh)
    assert [c for c, e in data.items() if "layers" in e] == ["dc"]
    (layer,) = data["dc"]["layers"]
    assert (layer["id"], layer["label"], layer["seat_label"]) == ("council", "Council wards", "Ward {n}")
    assert layer["drawn"] == [f"DC000{n}C" for n in range(1, 9)]          # the wards, in order
    assert layer["shared_seat"] == {"id": "DC0000C", "label": "At-large"}  # not drawn: its outline is the whole District
    assert "DC0000C" not in layer["drawn"]


def test_enrollment_embedding_sessions_is_optional_and_a_non_empty_list_of_identifiers():
    # SYNC-267: absent or null = every session (today); a list names the only sessions ddp-sync embeds.
    entry = _valid_entry()
    assert validate({"ts": entry}) == []
    entry["enrollment"]["embedding"] = True
    for ok in (None, ["2027"], ["2027", "2025"]):
        entry["enrollment"]["embedding_sessions"] = ok
        assert validate({"ts": entry}) == [], ok
    for bad in ("2027", [], [""], [2027], ["2027", " "]):
        entry["enrollment"]["embedding_sessions"] = bad
        assert any("ts.enrollment.embedding_sessions" in e for e in validate({"ts": entry})), bad
    entry["enrollment"]["embedding"] = False
    entry["enrollment"]["embedding_sessions"] = ["2027"]
    assert any("only meaningful with embedding: true" in e for e in validate({"ts": entry}))


def test_open1801_legbot_flag_for_new_york_ohio_and_dc():
    """OPEN-1801 (owner 2026-12-21: "just turn them all on in the Legbot manifest, now that we're passed the Dec 20th sine die date"):
    the OPEN-1083 waiver (legbot_replica false for these three since 2026-12-15) is lifted one state per pull request, so each state's
    expected value is on its own line and each pull request flips only its own. Replaces test_open1083_legbot_is_off_for_new_york_ohio_and_dc."""
    expected = {
        # D.C.: OPEN-1801 part 1
        "dc": False,
        # Ohio: OPEN-1801 part 2
        "oh": False,
        # New York: OPEN-1801 part 3
        "ny": False,
    }
    data = yaml.safe_load(open(DEFAULT_MANIFEST_PATH))
    for code, value in expected.items():
        assert data[code]["enrollment"]["legbot_replica"] is value, code
