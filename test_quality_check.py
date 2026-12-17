"""
Tests for quality_check.py's OPEN-32 additions: the per-voter diff that fires inside
compare_bills()'s existing vote-tally-mismatch branch, and the same-date blast-radius
helper that sizes how many other local bills share an identical voter-diff signature.

Greenfield: quality_check.py had no test coverage before this file. psycopg2-binary is
installed in this environment, so the module imports standalone with no real Postgres
connection needed for any test here -- every DB-touching test uses a fake conn/cursor.
"""

import os
import json

import pytest

from quality_check import (
    diff_voters,
    describe_voter_diff,
    count_shared_date_signature,
    compare_bills,
    split_missing_by_docket_prefix,
    breakdown_by_prefix,
    parse_bill_ids,
    motion_text_chamber_mismatch,
    Report,
    PASS,
    WARN,
    FAIL,
    SKIP,
    _resolve_db_url,
    run_people_loaded_gate,
    run_vote_key_uniqueness_gate, govbot_vote_key_collisions,
    NOT_RUN,
    count_db_votes_with_dedupe_key,
    run_version_stage_coverage_gate,
    run_attribution_resolution_gate,
    run_structural_gates,
    print_structural_gate_recommendation,
    ATTRIBUTION_UNRESOLVED_CEILING,
    VERSION_STAGE_UNKNOWN_CEILING,
)


# ── Fakes ──────────────────────────────────────────────────────────────────────

class FakeCursor:
    def __init__(self, count):
        self.count = count
        self.executed = []

    def execute(self, sql, params):
        self.executed.append((sql, params))

    def fetchone(self):
        return (self.count,)


class FakeConn:
    def __init__(self, count=0):
        self._cursor = FakeCursor(count)

    def cursor(self):
        return self._cursor


# ── Test data builders ─────────────────────────────────────────────────────────

def make_vote_event(date, motion_text, counts, votes):
    """counts: {option: value}. votes: list of (voter_name, option) tuples."""
    return {
        "start_date": f"{date} 14:00:00+00:00",
        "motion_text": motion_text,
        "counts": [{"option": opt, "value": val} for opt, val in counts.items()],
        "votes": [{"voter_name": name, "option": opt} for name, opt in votes],
    }


def make_bill(identifier, votes_events, title="Test Bill", sponsorships=None):
    return {
        "identifier": identifier,
        "title": title,
        "latest_action_description": "Referred to committee",
        "votes": votes_events,
        "sponsorships": sponsorships or [],
    }


def checks_for(report, needle):
    return [c for c in report.checks if needle in c[1]]


# ── diff_voters() ───────────────────────────────────────────────────────────────

def test_diff_voters_identical_votes_yields_no_diff():
    lv = make_vote_event("2026-02-17", "Passed", {"yes": 2}, [("Alice", "yes"), ("Bob", "yes")])
    rv = make_vote_event("2026-02-17", "Passed", {"yes": 2}, [("Bob", "yes"), ("Alice", "yes")])
    local_only, live_only = diff_voters(lv, rv)
    assert local_only == set()
    assert live_only == set()


def test_diff_voters_finds_voter_present_local_only():
    # The exact OPEN-26/Bennett-Parker shape: one extra "yes" voter in local, not live.
    lv = make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 0},
                          [("Alice", "yes"), ("Bennett-Parker", "yes")])
    rv = make_vote_event("2026-02-17", "Passed", {"yes": 1, "no": 0}, [("Alice", "yes")])
    local_only, live_only = diff_voters(lv, rv)
    assert local_only == {("Bennett-Parker", "yes")}
    assert live_only == set()


def test_diff_voters_finds_voter_present_live_only():
    lv = make_vote_event("2026-07-03", "Passed", {"yes": 1}, [("Alice", "yes")])
    rv = make_vote_event("2026-07-03", "Passed", {"yes": 2}, [("Alice", "yes"), ("Chen", "yes")])
    local_only, live_only = diff_voters(lv, rv)
    assert local_only == set()
    assert live_only == {("Chen", "yes")}


def test_diff_voters_finds_multiple_simultaneous_diffs():
    lv = make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 1},
                          [("Alice", "yes"), ("Bennett-Parker", "yes"), ("Carl", "no")])
    rv = make_vote_event("2026-02-17", "Passed", {"yes": 1, "no": 0},
                          [("Alice", "yes"), ("Dana", "no")])
    local_only, live_only = diff_voters(lv, rv)
    assert local_only == {("Bennett-Parker", "yes"), ("Carl", "no")}
    assert live_only == {("Dana", "no")}


def test_diff_voters_handles_missing_votes_key_defensively():
    lv = {"start_date": "2026-01-01 00:00:00+00:00", "motion_text": "Passed", "counts": []}
    rv = {"start_date": "2026-01-01 00:00:00+00:00", "motion_text": "Passed", "counts": [],
          "votes": None}
    local_only, live_only = diff_voters(lv, rv)
    assert local_only == set()
    assert live_only == set()


# ── describe_voter_diff() ───────────────────────────────────────────────────────

def test_describe_voter_diff_single_local_only_voter():
    msg = describe_voter_diff({("Bennett-Parker", "yes")}, set())
    assert msg == "Bennett-Parker (yes): local only"


def test_describe_voter_diff_multiple_diffs_both_sides():
    msg = describe_voter_diff({("Alice", "yes")}, {("Bob", "no")})
    assert "Alice (yes): local only" in msg
    assert "Bob (no): live only" in msg


def test_describe_voter_diff_empty_both_sides_still_returns_message():
    msg = describe_voter_diff(set(), set())
    assert msg  # non-empty -- a mismatch with no voter diff is itself informative
    assert "no per-voter difference" in msg


# ── compare_bills(): per-voter diff wired into the existing WARN ───────────────

def test_compare_bills_appends_voter_diff_to_existing_warn_not_a_new_record():
    local = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 0},
                         [("Alice", "yes"), ("Bennett-Parker", "yes")]),
    ])
    live = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 1, "no": 0}, [("Alice", "yes")]),
    ])

    report = Report()
    compare_bills(report, local, live, "VA HB1030 (2026)")

    tally_checks = checks_for(report, "vote tally differs on 2026-02-17")
    assert len(tally_checks) == 1, "voter diff must land on the SAME record, not a new one"
    symbol, _, detail = tally_checks[0]
    assert symbol == WARN
    assert "Bennett-Parker (yes): local only" in detail
    assert "share this signature" not in detail  # no conn/jurisdiction/session supplied


def test_compare_bills_matching_tallies_unchanged_shape():
    """AC #3: jurisdictions that already pass cleanly must see no shape/volume change."""
    identical_votes = [
        make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 0},
                         [("Alice", "yes"), ("Bob", "yes")]),
    ]
    local = make_bill("HB1", identical_votes)
    live = make_bill("HB1", identical_votes)

    report = Report()
    compare_bills(report, local, live, "VA HB1 (2026)")

    tally_checks = checks_for(report, "vote tally")
    assert len(tally_checks) == 1
    symbol, _, detail = tally_checks[0]
    assert symbol == PASS
    assert "local only" not in detail
    assert "live only" not in detail
    assert "share this signature" not in detail
    # title, latest_action, vote event count, tally, sponsorship -- exactly 5 checks total
    assert len(report.checks) == 5


# ── compare_bills(): blast-radius wiring (mocked conn) ─────────────────────────

def test_compare_bills_includes_blast_radius_count_when_conn_supplied():
    local = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 0},
                         [("Alice", "yes"), ("Bennett-Parker", "yes")]),
    ])
    live = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 1, "no": 0}, [("Alice", "yes")]),
    ])
    conn = FakeConn(count=265)

    report = Report()
    compare_bills(report, local, live, "VA HB1030 (2026)",
                   conn=conn, jurisdiction_code="va", session="2026")

    _, _, detail = checks_for(report, "vote tally differs on 2026-02-17")[0]
    assert "265 other local bill(s) share this signature on 2026-02-17" in detail
    assert len(conn._cursor.executed) == 1


def test_compare_bills_blast_radius_skipped_when_conn_none():
    local = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 2, "no": 0},
                         [("Alice", "yes"), ("Bennett-Parker", "yes")]),
    ])
    live = make_bill("HB1030", [
        make_vote_event("2026-02-17", "Passed", {"yes": 1, "no": 0}, [("Alice", "yes")]),
    ])

    report = Report()
    compare_bills(report, local, live, "VA HB1030 (2026)")  # conn/jurisdiction_code/session omitted

    _, _, detail = checks_for(report, "vote tally differs on 2026-02-17")[0]
    assert "Bennett-Parker (yes): local only" in detail
    assert "share this signature" not in detail


# ── count_shared_date_signature() ───────────────────────────────────────────────

def test_count_shared_date_signature_uses_parameterized_query():
    conn = FakeConn(count=5)
    result = count_shared_date_signature(
        conn, "va", "2026", "2026-02-17", {("Bennett-Parker", "yes")},
        exclude_identifier="HB1030",
    )
    assert result == 5
    sql, params = conn._cursor.executed[0]
    assert "%s" in sql
    assert "Bennett-Parker" not in sql  # no f-string interpolation of voter-sourced data
    assert params[-1] == "HB1030"


def test_count_shared_date_signature_us_jurisdiction_branch():
    conn = FakeConn(count=3)
    result = count_shared_date_signature(
        conn, "us", "119", "2026-07-03", {("Chen", "yes")}, exclude_identifier="HR1",
    )
    assert result == 3
    sql, _ = conn._cursor.executed[0]
    assert "ocd-jurisdiction/country:us/government" in sql


def test_count_shared_date_signature_empty_signature_skips_query():
    conn = FakeConn(count=999)
    result = count_shared_date_signature(conn, "va", "2026", "2026-02-17", set(), "HB1030")
    assert result == 0
    assert conn._cursor.executed == []


def test_count_shared_date_signature_memoizes_within_cache():
    conn = FakeConn(count=3)
    cache = {}
    signature = {("Bennett-Parker", "yes")}

    r1 = count_shared_date_signature(conn, "va", "2026", "2026-02-17", signature,
                                      exclude_identifier="HB1030", cache=cache)
    r2 = count_shared_date_signature(conn, "va", "2026", "2026-02-17", signature,
                                      exclude_identifier="HB973", cache=cache)

    assert r1 == 3 and r2 == 3
    assert len(conn._cursor.executed) == 1  # second call served from cache, not re-queried


def test_count_shared_date_signature_different_signature_not_cached():
    conn = FakeConn(count=1)
    cache = {}

    count_shared_date_signature(conn, "va", "2026", "2026-02-17", {("A", "yes")}, "HB1",
                                 cache=cache)
    count_shared_date_signature(conn, "va", "2026", "2026-02-17", {("B", "no")}, "HB2",
                                 cache=cache)

    assert len(conn._cursor.executed) == 2


# ── OPEN-42: docket/bill-number normalization ───────────────────────────────────
# MA gives every bill two permanent, separate upstream identifiers over its life
# (docket number at filing, bill number once read in); our scraper deliberately
# keeps only the bill number, so a naive Tier 1 diff overstates the real gap by
# counting live's permanent docket-stage record as "missing." See
# PLAN-coverage-completeness-check.md §10.

def test_split_missing_by_docket_prefix_splits_ma_shaped_input():
    missing = {"H3444", "S1200", "HD2050", "HD9999", "SD1111"}

    result = split_missing_by_docket_prefix(missing, "ma")

    assert result["real"] == {"H3444", "S1200"}
    assert result["docket_duplicate"] == {"HD2050", "HD9999", "SD1111"}


def test_split_missing_by_docket_prefix_splits_fl_shaped_input():
    # FL: SPB/HPB (Senate/House Proposed Bill, a temporary pre-filing docket
    # number) get replaced in place by a permanent SB/HB number once formally
    # read in -- live's API keeps the frozen SPB/HPB record permanently as its
    # own entity even though the site itself now only shows the new number
    # (OPEN-63; confirmed live against flsenate.gov/Session/Bill/2026/7000).
    missing = {"SB 7000", "HB 30", "SPB 7000", "SPB 7042", "HPB 9001"}

    result = split_missing_by_docket_prefix(missing, "fl")

    assert result["real"] == {"SB 7000", "HB 30"}
    assert result["docket_duplicate"] == {"SPB 7000", "SPB 7042", "HPB 9001"}


def test_split_missing_by_docket_prefix_unmapped_jurisdiction_passes_through_unchanged():
    missing = {"HB30", "SB12", "HD2050"}  # HD-shaped identifier, but az has no docket lifecycle

    result = split_missing_by_docket_prefix(missing, "az")

    assert result["real"] == missing
    assert result["docket_duplicate"] == set()


def test_split_missing_by_docket_prefix_unrecognized_identifier_shape_stays_real():
    # A malformed/unexpected identifier for a mapped jurisdiction must not be
    # silently dropped -- anything that isn't a registered docket prefix counts
    # as a real gap by default.
    missing = {"HD2050", "XYZ123", ""}

    result = split_missing_by_docket_prefix(missing, "ma")

    assert result["real"] == {"XYZ123", ""}
    assert result["docket_duplicate"] == {"HD2050"}


def test_breakdown_by_prefix_counts_by_leading_alpha_chars():
    identifiers = ["H1", "H2", "S1", "HD1", "HD2", "HD3", "SD1"]

    assert breakdown_by_prefix(identifiers) == {"H": 2, "S": 1, "HD": 3, "SD": 1}


def test_breakdown_by_prefix_handles_no_alpha_prefix():
    assert breakdown_by_prefix(["123", ""]) == {"123": 1, "": 1}


# ── OPEN-67: --bill-ids targeted spot-check ─────────────────────────────────────

def test_parse_bill_ids_splits_and_strips():
    assert parse_bill_ids("HB392, HB223 ,SB189") == ["HB392", "HB223", "SB189"]


def test_parse_bill_ids_dedupes_preserving_first_occurrence_order():
    assert parse_bill_ids("HB392,SB189,HB392") == ["HB392", "SB189"]


def test_parse_bill_ids_drops_blank_entries_from_trailing_or_repeated_commas():
    assert parse_bill_ids("HB392,,SB189,") == ["HB392", "SB189"]


def test_parse_bill_ids_single_identifier_no_commas():
    assert parse_bill_ids("HB392") == ["HB392"]


def test_motion_text_chamber_mismatch_house_text_correct_chamber():
    vote = {"motion_text": "House/ passed 3rd reading",
            "organization": {"classification": "lower"}}
    assert motion_text_chamber_mismatch(vote) is True


def test_motion_text_chamber_mismatch_senate_text_correct_chamber():
    vote = {"motion_text": "Senate/ passed 2nd reading",
            "organization": {"classification": "upper"}}
    assert motion_text_chamber_mismatch(vote) is True


def test_motion_text_chamber_mismatch_detects_swap():
    # The exact OPEN-67 bug shape: House-text vote filed as upper (Senate).
    vote = {"motion_text": "House/ passed 3rd reading",
            "organization": {"classification": "upper"}}
    assert motion_text_chamber_mismatch(vote) is False


def test_motion_text_chamber_mismatch_case_insensitive():
    vote = {"motion_text": "SENATE/ FAILED", "organization": {"classification": "upper"}}
    assert motion_text_chamber_mismatch(vote) is True


def test_motion_text_chamber_mismatch_not_applicable_for_other_motion_text():
    vote = {"motion_text": "Governor signed", "organization": {"classification": "lower"}}
    assert motion_text_chamber_mismatch(vote) is None


def test_motion_text_chamber_mismatch_handles_missing_organization():
    vote = {"motion_text": "House/ passed 3rd reading"}
    assert motion_text_chamber_mismatch(vote) is False


# ── OPEN-169: empty live vote events, and pairing by chamber ───────────────────
#
# Two changes to the vote comparison, both driven by the Massachusetts coverage
# gate, and both easy to get subtly wrong in the direction of a weaker gate:
#
#   1. The live API returns placeholder vote events carrying no counts and no
#      per-voter rows. Counting them made us look behind on data we hold -- for
#      the six MA bills reported as "missing Senate votes", all 14 of live's
#      extra events were empty and we held the real roll calls. Verified against
#      the live API: `counts` and `votes` are both literally `[]`, not zero-valued
#      counts, so the emptiness test is an existence test.
#   2. Pairing tallies on date alone compared a Senate roll call against a House
#      one whenever both chambers voted on a bill the same day, reporting e.g. a
#      40-vs-148 "tally mismatch" that was really two different votes.
#
# The risk in (1) is relaxing the gate until it cannot fail. These tests pin the
# asymmetry that keeps it honest: live's empty events are forgiven, ours are not,
# and a live vote we are genuinely missing still FAILS.

def make_chamber_vote_event(date, chamber, counts, votes, motion_text="Passed"):
    """A vote event with an organization.classification, which the real API sets."""
    event = make_vote_event(date, motion_text, counts, votes)
    event["organization"] = {"classification": chamber}
    return event


def make_empty_live_event(date, chamber):
    """Live's placeholder: the event exists, with none of its content."""
    return make_chamber_vote_event(date, chamber, {}, [])


def test_empty_live_vote_event_is_not_counted_as_a_missing_vote():
    """The headline. We hold the real roll call; live adds an empty placeholder."""
    real = make_chamber_vote_event("2026-02-12", "upper", {"yes": 30, "no": 6},
                                   [("Alice", "yes"), ("Bob", "no")])
    local = make_bill("S 2947", [real])
    live = make_bill("S 2947", [real, make_empty_live_event("2026-02-12", "upper")])
    report = Report()
    compare_bills(report, local, live, "MA S 2947 (194th)")

    missing = checks_for(report, "local is MISSING votes vs live")
    assert missing == [], "an event with no counts and no voters is not data we lack"
    matches = checks_for(report, "vote event count matches")
    assert matches and matches[0][0] == PASS
    assert "ignoring 1 empty live event(s)" in matches[0][1]


def test_empty_live_vote_event_does_not_pollute_the_tally_comparison():
    """The half that was missed: filtering the count check but not the pairing loop
    left every placeholder generating a 'tally differs ... live={}' warning plus a
    'vote count differs' for the gap the check had just forgiven. Those warnings can
    never be acted on, and they are what the MA readiness call gets read against."""
    real = make_chamber_vote_event("2026-04-01", "upper", {"yes": 38, "no": 0},
                                   [("Alice", "yes")])
    local = make_bill("S 3029", [real])
    live = make_bill("S 3029", [real, make_empty_live_event("2026-04-01", "upper")])
    report = Report()
    compare_bills(report, local, live, "MA S 3029 (194th)")

    assert checks_for(report, "vote tally differs") == []
    assert checks_for(report, "vote count on") == []
    # The real vote is still compared -- the filter must not cost us the comparison.
    tally_matches = checks_for(report, "vote tally matches")
    assert tally_matches and tally_matches[0][0] == PASS


def test_our_own_empty_vote_event_is_still_surfaced():
    """The asymmetry, and the reason for it. An empty event on OUR side is a real
    defect -- exactly what the MA House votes did when they imported with correct
    tallies and zero voters. Only the live side is forgiven."""
    local = make_bill("H 4240", [make_chamber_vote_event("2025-10-08", "lower", {}, [])])
    live = make_bill("H 4240", [make_chamber_vote_event("2025-10-08", "lower",
                                                        {"yes": 100, "no": 5},
                                                        [("Alice", "yes")])])
    report = Report()
    compare_bills(report, local, live, "MA H 4240 (194th)")

    differs = checks_for(report, "vote tally differs")
    assert differs, "an empty local event against a real live one must be reported"
    assert differs[0][0] == WARN


def test_a_real_live_vote_we_do_not_have_still_fails():
    """The gate must keep its teeth. This is the failure the whole ticket exists to
    drive to zero, and it has to stay reachable."""
    live_real = make_chamber_vote_event("2025-10-08", "lower", {"yes": 132, "no": 23},
                                        [("Alice", "yes")])
    report = Report()
    compare_bills(report, make_bill("H 4240", []), make_bill("H 4240", [live_real]),
                  "MA H 4240 (194th)")

    missing = checks_for(report, "local is MISSING votes vs live")
    assert missing, "a live vote with real content that we lack is still a failure"
    assert missing[0][0] == FAIL


def test_same_day_votes_in_different_chambers_are_not_paired():
    """Both chambers routinely vote on a bill the same day with near-identical motion
    text, so a date-only key cross-paired them and reported a nonsense mismatch."""
    local = make_bill("H 5470", [make_chamber_vote_event(
        "2026-06-04", "lower", {"yes": 151, "no": 0}, [("Rep", "yes")])])
    live = make_bill("H 5470", [make_chamber_vote_event(
        "2026-06-04", "upper", {"yes": 37, "no": 3}, [("Sen", "yes")])])
    report = Report()
    compare_bills(report, local, live, "MA H 5470 (194th)")

    assert checks_for(report, "vote tally differs") == [], \
        "a House roll call and a Senate one are different votes, not a mismatch"
    assert checks_for(report, "no shared vote date+chamber") != []


def test_same_day_same_chamber_votes_are_still_paired():
    """The other half: narrowing the key must not stop real comparisons happening."""
    counts, voters = {"yes": 153, "no": 0}, [("Rep", "yes")]
    local = make_bill("H 5470", [make_chamber_vote_event("2026-06-03", "lower", counts, voters)])
    live = make_bill("H 5470", [make_chamber_vote_event("2026-06-03", "lower", counts, voters)])
    report = Report()
    compare_bills(report, local, live, "MA H 5470 (194th)")

    matches = checks_for(report, "vote tally matches")
    assert matches and matches[0][0] == PASS
    assert "2026-06-03/lower" in matches[0][1], "the chamber should show in the message"


# ── OPEN-260: _resolve_db_url() ─────────────────────────────────────────────────


def test_resolve_rds_live_unset_falls_back_to_database_url_env_var(monkeypatch):
    monkeypatch.delenv("RESOLVE_RDS_LIVE", raising=False)
    monkeypatch.setenv("DATABASE_URL", "postgresql://local/openstates")

    assert _resolve_db_url() == "postgresql://local/openstates"


def test_resolve_rds_live_unset_and_no_database_url_uses_documented_default(monkeypatch):
    monkeypatch.delenv("RESOLVE_RDS_LIVE", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)

    assert _resolve_db_url() == "postgresql://openstates:openstates_dev@localhost:5433/openstates"


def test_resolve_rds_live_set_ignores_database_url_and_resolves_live(monkeypatch):
    """The whole point: a stale DATABASE_URL in the environment must not win once an operator
    has explicitly opted into live resolution."""
    monkeypatch.setenv("RESOLVE_RDS_LIVE", "true")
    monkeypatch.setenv("DATABASE_URL", "postgresql://stale-cached-value/openstates")

    from unittest.mock import patch

    with patch(
        "openstates.utils.rds_credentials.resolve_rds_database_url",
        return_value=("postgresql://freshly-resolved/openstates", ""),
    ):
        assert _resolve_db_url() == "postgresql://freshly-resolved/openstates"


def test_resolve_rds_live_set_but_unresolvable_raises_loudly(monkeypatch):
    """Deliberately raises rather than silently falling back to the stale DATABASE_URL."""
    monkeypatch.setenv("RESOLVE_RDS_LIVE", "true")
    monkeypatch.setenv("DATABASE_URL", "postgresql://stale-cached-value/openstates")
    monkeypatch.delenv("RDS_CREDENTIALS_SECRET_ARN", raising=False)

    with pytest.raises(RuntimeError, match="RESOLVE_RDS_LIVE set but could not resolve"):
        _resolve_db_url()


def test_resolve_rds_live_false_does_not_enable_live_resolution(monkeypatch):
    """pm-review: a bare truthiness check on os.environ.get(...) would treat "false" (any
    non-empty string) as enabled -- a real operator footgun for anyone following the common
    RESOLVE_RDS_LIVE=false convention to mean "disabled"."""
    monkeypatch.setenv("RESOLVE_RDS_LIVE", "false")
    monkeypatch.setenv("DATABASE_URL", "postgresql://local/openstates")

    assert _resolve_db_url() == "postgresql://local/openstates"


def test_resolve_rds_live_zero_does_not_enable_live_resolution(monkeypatch):
    monkeypatch.setenv("RESOLVE_RDS_LIVE", "0")
    monkeypatch.setenv("DATABASE_URL", "postgresql://local/openstates")

    assert _resolve_db_url() == "postgresql://local/openstates"


# ── OPEN-289: govbot-backed comparison ──────────────────────────────────────────
#
# Every function below was also verified directly against a real govbot-data clone
# (govbot-data/ut-legislation, UT 2026: 1016 bills indexed -- the exact known-good
# Tier 1 count for that jurisdiction/session -- and a real 15-bill Tier 2 sample run
# through compare_bills() producing 0 failures, warnings matching the same "local has
# more votes than live" pattern the live-API path already shows for UT). These tests
# use synthetic fixtures instead of a real clone so the suite has no network
# dependency and runs in milliseconds, not because the real-data check wasn't done.

import subprocess as _subprocess_module
from unittest.mock import patch, MagicMock

from quality_check import (
    _govbot_slug,
    _govbot_repo_path,
    _govbot_session_dir,
    _parse_govbot_ref,
    _govbot_latest_action_description,
    _load_govbot_vote_events,
    _load_govbot_bill,
    _run_git,
    _ensure_govbot_repo,
    build_govbot_bill_index,
    _normalize_bill_identifier,
    run_coverage_check_with_fallback,
    GOVBOT_DATA_DIR,
)


def test_govbot_slug_maps_us_to_usa():
    """The one real naming exception, confirmed directly against the actual govbot-
    data GitHub org before this was built -- govbot-data/us-legislation is a 404,
    govbot-data/usa-legislation is real (OPEN-289's own ticket text had assumed the
    former and concluded govbot doesn't cover federal at all, which was wrong)."""
    assert _govbot_slug("us") == "usa"


def test_govbot_slug_is_identity_for_every_other_jurisdiction():
    for code in ("fl", "wa", "mi", "ut", "al", "ma", "az"):
        assert _govbot_slug(code) == code


def test_govbot_repo_path_uses_the_slug_not_the_raw_code():
    path = _govbot_repo_path("us")
    import quality_check
    assert path == os.path.join(quality_check.GOVBOT_DATA_DIR, "usa-legislation")


def test_govbot_session_dir_shape():
    path = _govbot_session_dir("ut", "2026", "/repo")
    assert path == "/repo/country:us/state:ut/sessions/2026"


def test_govbot_session_dir_uses_slug_for_federal():
    path = _govbot_session_dir("us", "119", "/repo")
    assert path == "/repo/country:us/state:usa/sessions/119"


def test_parse_govbot_ref_valid():
    assert _parse_govbot_ref('~{"classification": "upper"}') == {"classification": "upper"}


def test_parse_govbot_ref_none_returns_empty_dict():
    assert _parse_govbot_ref(None) == {}


def test_parse_govbot_ref_missing_tilde_prefix_returns_empty_dict():
    """A value that happens to already be a plain dict (or any non-tilde string)
    should not raise -- this is defensive against a govbot format change, not just
    the documented shape."""
    assert _parse_govbot_ref('{"classification": "upper"}') == {}


def test_parse_govbot_ref_malformed_json_returns_empty_dict_not_raise():
    assert _parse_govbot_ref("~{not valid json") == {}


def test_parse_govbot_ref_non_string_returns_empty_dict():
    assert _parse_govbot_ref({"already": "a dict"}) == {}


def test_parse_govbot_ref_valid_json_but_not_an_object_returns_empty_dict():
    """pm-review: '~[]', '~"x"', '~null' are all valid JSON but not the object
    shape every real govbot reference actually is -- letting one through as-is
    would break the first .get(...) call any caller makes on it."""
    assert _parse_govbot_ref("~[]") == {}
    assert _parse_govbot_ref('~"just a string"') == {}
    assert _parse_govbot_ref("~null") == {}
    assert _parse_govbot_ref("~42") == {}


def test_govbot_latest_action_picks_max_by_date_not_array_order():
    """Deliberately out-of-order input -- must not just take actions[-1]."""
    actions = [
        {"date": "2026-03-01T00:00:00+00:00", "description": "middle"},
        {"date": "2025-10-27T00:00:00+00:00", "description": "earliest"},
        {"date": "2026-06-15T00:00:00+00:00", "description": "latest"},
    ]
    assert _govbot_latest_action_description(actions) == "latest"


def test_govbot_latest_action_same_day_takes_last_in_file_order():
    """OPEN-1339: SJR 9 shape -- several actions on the last day; the file's last one
    wins. Plain max() returns the first of equal dates ("READ THE THIRD TIME")."""
    actions = [
        {"date": "2026-05-10T00:00:00+00:00", "description": "earlier day"},
        {"date": "2026-05-12T00:00:00+00:00", "description": "READ THE THIRD TIME SJR 9"},
        {"date": "2026-05-12T00:00:00+00:00", "description": "PASSED Y10 N8"},
        {"date": "2026-05-12T00:00:00+00:00", "description": "RETURNED TO RLS COMMITTEE UC"},
    ]
    assert _govbot_latest_action_description(actions) == "RETURNED TO RLS COMMITTEE UC"


def test_govbot_latest_action_same_day_all_equal_dates_takes_last():
    """OPEN-1339: SR 3 shape -- every action on one day (a single date, so no direction
    to read): the file's last one wins."""
    actions = [
        {"date": "2026-07-11T00:00:00+00:00", "description": "Transmitted to Governor"},
        {"date": "2026-07-11T00:00:00+00:00", "description": "PERMANENTLY FILED 7/11 SENATE RESOLVE 3"},
    ]
    assert _govbot_latest_action_description(actions) == "PERMANENTLY FILED 7/11 SENATE RESOLVE 3"


def test_govbot_latest_action_single_action():
    actions = [{"date": "2026-07-11T00:00:00+00:00", "description": "only"}]
    assert _govbot_latest_action_description(actions) == "only"


def test_govbot_latest_action_ascending_file_with_out_of_order_tail_takes_last_of_day():
    """OPEN-1726: an ascending file (Alaska shape) with one stray older entry at the end
    still has an ascent, so it is not read as newest-first."""
    actions = [
        {"date": "2026-07-11T00:00:00+00:00", "description": "Transmitted to Governor"},
        {"date": "2026-07-12T00:00:00+00:00", "description": "first of last day"},
        {"date": "2026-07-12T00:00:00+00:00", "description": "last of last day"},
        {"date": "2026-07-01T00:00:00+00:00", "description": "older, listed last"},
    ]
    assert _govbot_latest_action_description(actions) == "last of last day"


def test_govbot_latest_action_newest_first_file_takes_first_of_last_day():
    """OPEN-1726: Nebraska LB 1000 shape -- the file is newest first, so among the
    equal-date actions of the last day the FIRST one is the latest."""
    actions = [
        {"date": "2026-04-17T00:00:00+00:00", "description": "Provisions amended into LB965 by AM3012"},
        {"date": "2026-04-17T00:00:00+00:00", "description": "Indefinitely postponed"},
        {"date": "2026-02-24T00:00:00+00:00", "description": "Notice of hearing"},
        {"date": "2026-02-24T00:00:00+00:00", "description": "Referred to Committee"},
        {"date": "2026-01-10T00:00:00+00:00", "description": "Date of introduction"},
    ]
    assert _govbot_latest_action_description(actions) == "Provisions amended into LB965 by AM3012"


def test_govbot_latest_action_newest_first_resolution_pair():
    """OPEN-1726: Nebraska LR 502 shape, two actions on two days, newest first."""
    actions = [
        {"date": "2026-04-17T00:00:00+00:00", "description": "President/Speaker signed"},
        {"date": "2026-04-17T00:00:00+00:00", "description": "Adopted"},
        {"date": "2026-03-01T00:00:00+00:00", "description": "Introduced"},
    ]
    assert _govbot_latest_action_description(actions) == "President/Speaker signed"


def test_govbot_latest_action_empty_list_returns_empty_string():
    assert _govbot_latest_action_description([]) == ""


def test_govbot_latest_action_none_returns_empty_string():
    assert _govbot_latest_action_description(None) == ""


def _write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f)


def test_load_govbot_vote_events_reshapes_to_compare_bills_shape(tmp_path):
    bill_dir = tmp_path / "SB60"
    _write_json(str(bill_dir / "logs" / "20260209T222457Z.vote_event.pass.upper.json"), {
        "motion_text": "Senate/ passed 2nd reading",
        "start_date": "2026-02-09T22:24:57+00:00",
        "organization": '~{"classification": "upper"}',
        "counts": [{"option": "yes", "value": 20}, {"option": "no", "value": 7}],
        "votes": [{"option": "yes", "voter_name": "Adams, J. Stuart", "note": ""}],
    })
    events = _load_govbot_vote_events(str(bill_dir))
    assert len(events) == 1
    assert events[0]["organization"] == {"classification": "upper"}
    assert events[0]["counts"] == [{"option": "yes", "value": 20}, {"option": "no", "value": 7}]
    assert events[0]["votes"] == [{"voter_name": "Adams, J. Stuart", "option": "yes"}]


def test_load_govbot_vote_events_ignores_non_vote_event_log_files(tmp_path):
    bill_dir = tmp_path / "SB60"
    _write_json(str(bill_dir / "logs" / "20260210T000528Z_house_1st_reading.json"), {
        "description": "House/ 1st reading",
    })
    assert _load_govbot_vote_events(str(bill_dir)) == []


def test_load_govbot_vote_events_skips_malformed_file_not_raise(tmp_path):
    bill_dir = tmp_path / "SB60"
    logs_dir = bill_dir / "logs"
    os.makedirs(logs_dir)
    (logs_dir / "20260209T000000Z.vote_event.pass.upper.json").write_text("{not valid json")
    assert _load_govbot_vote_events(str(bill_dir)) == []


# ── OPEN-1093: govbot's current layout, `vote_event_logs.jsonl` ────────────────────────

def _jsonl_line(identifier="81-H", chamber="lower", n_yes=2, **over):
    """One line of govbot's vote_event_logs.jsonl, in the real shape (Utah HB1, 2026-11-30)."""
    ve = {
        "identifier": identifier, "motion_text": "House/ passed 3rd reading",
        "motion_classification": ["passage"], "start_date": "2026-01-28T18:31:08+00:00",
        "result": "pass", "organization": '~{"classification": "%s"}' % chamber,
        "legislative_session": "2026", "bill_identifier": "HB 1",
        "votes": [{"option": "yes", "voter_name": f"Voter {i}.", "voter_id": '~{"name": "x"}', "note": ""}
                  for i in range(n_yes)] + [{"option": "other", "voter_name": "Absent, A.", "note": ""}],
        "counts": [{"option": "yes", "value": n_yes}, {"option": "no", "value": 0},
                   {"option": "other", "value": 1}],
        "sources": [], "extras": {}, "_id": "x",
    }
    ve.update(over)
    return json.dumps({"id": "20260128T183108Z.vote_event.pass.lower", "first_seen": "2026-07-14T22:43:47-05:00",
                       "chamber": chamber, "vote_event": ve, "bill_id": "ocd-bill/x"})


def _write_jsonl(bill_dir, lines):
    os.makedirs(str(bill_dir), exist_ok=True)
    (bill_dir / "vote_event_logs.jsonl").write_text("\n".join(lines) + "\n")


def test_load_govbot_vote_events_reads_the_jsonl_layout(tmp_path):
    bill_dir = tmp_path / "HB1"
    _write_jsonl(bill_dir, [_jsonl_line("81-H", "lower", 2), _jsonl_line("82-S", "upper", 3,
                                                                       start_date="2026-01-29T18:29:12+00:00")])
    events = _load_govbot_vote_events(str(bill_dir))
    assert [e["start_date"] for e in events] == ["2026-01-28T18:31:08+00:00", "2026-01-29T18:29:12+00:00"]
    assert events[0]["organization"] == {"classification": "lower"}
    assert events[1]["organization"] == {"classification": "upper"}
    assert events[0]["motion_text"] == "House/ passed 3rd reading"
    assert events[0]["counts"] == [{"option": "yes", "value": 2}, {"option": "no", "value": 0},
                                   {"option": "other", "value": 1}]
    assert events[0]["votes"] == [{"voter_name": "Voter 0.", "option": "yes"},
                                  {"voter_name": "Voter 1.", "option": "yes"},
                                  {"voter_name": "Absent, A.", "option": "other"}]
    assert len(events[1]["votes"]) == 4


def test_load_govbot_vote_events_jsonl_skips_bad_lines_and_blank_lines(tmp_path):
    bill_dir = tmp_path / "HB1"
    _write_jsonl(bill_dir, ["{not json", "", "[]", json.dumps({"vote_event": None}),
                            json.dumps({"no_vote_event": 1}), _jsonl_line()])
    assert len(_load_govbot_vote_events(str(bill_dir))) == 1


def test_load_govbot_vote_events_empty_jsonl_is_no_events(tmp_path):
    bill_dir = tmp_path / "HB1"
    _write_jsonl(bill_dir, [])
    assert _load_govbot_vote_events(str(bill_dir)) == []


def test_load_govbot_vote_events_prefers_jsonl_and_never_counts_both_layouts(tmp_path):
    bill_dir = tmp_path / "HB1"
    _write_jsonl(bill_dir, [_jsonl_line()])
    _write_json(str(bill_dir / "logs" / "20260128T183108Z.vote_event.pass.lower.json"), {
        "motion_text": "old layout", "start_date": "2026-01-28T18:31:08+00:00",
        "organization": '~{"classification": "lower"}', "counts": [], "votes": []})
    events = _load_govbot_vote_events(str(bill_dir))
    assert len(events) == 1 and events[0]["motion_text"] == "House/ passed 3rd reading"


def test_load_govbot_bill_carries_the_jsonl_votes(tmp_path):
    bill_dir = tmp_path / "HB1"
    _write_json(str(bill_dir / "metadata.json"), {"identifier": "HB 1", "title": "t", "actions": [],
                                                  "sponsorships": []})
    _write_jsonl(bill_dir, [_jsonl_line()])
    assert len(_load_govbot_bill(str(bill_dir))["votes"]) == 1


_REAL_UT_HB1 = os.path.expanduser("~/.govbot-data/ut-legislation/country:us/state:ut/sessions/2026/bills/HB1")


@pytest.mark.skipif(not os.path.isfile(os.path.join(_REAL_UT_HB1, "vote_event_logs.jsonl")),
                    reason="needs the real Utah govbot clone (~/.govbot-data)")
def test_real_utah_hb1_folder_loads_its_vote_events():
    """The independent check: the file's own numbers, counted here with plain json, not with the loader."""
    with open(os.path.join(_REAL_UT_HB1, "vote_event_logs.jsonl")) as f:
        raw = [json.loads(line)["vote_event"] for line in f if line.strip()]
    assert len(raw) >= 1
    events = _load_govbot_vote_events(_REAL_UT_HB1)
    assert len(events) == len(raw)
    for ev, r in zip(events, raw):
        assert len(ev["votes"]) == len(r["votes"]) > 0
        assert ev["counts"] == r["counts"]
        assert ev["start_date"] == r["start_date"]
        assert ev["votes"][0]["voter_name"] == r["votes"][0]["voter_name"]


def _blind_run(ours_votes, govbot_votes):
    """run_govbot_coverage_check over one bill that both sides hold, with the given vote lists."""
    report = MagicMock()
    local = {"identifier": "HB 1", "votes": ours_votes}
    live = {"identifier": "HB 1", "title": "", "latest_action_description": "", "sponsorships": [],
            "votes": govbot_votes}
    with patch("quality_check.fetch_all_local_identifiers", return_value={"HB 1"}), \
         patch("quality_check.fetch_bill", return_value=local), \
         patch("quality_check.compare_bills"):
        result = run_govbot_coverage_check(report, MagicMock(), "ut", "2026", {"HB 1": live})
    fails = [c.args[1] for c in report.record.call_args_list if c.args[0] == FAIL]
    return result, fails


def test_a_vote_comparison_that_saw_no_govbot_vote_on_any_bill_with_ours_is_a_failure():
    result, fails = _blind_run([{"start_date": "d"}], [])
    assert any("vote comparison did not run" in f for f in fails)
    assert result["bills_with_votes_ours"] == 1 and result["bills_with_votes_both"] == 0


def test_a_vote_comparison_that_saw_govbot_votes_is_not_a_failure():
    result, fails = _blind_run([{"start_date": "d"}], [{"start_date": "d"}])
    assert not any("vote comparison did not run" in f for f in fails)
    assert result["bills_with_votes_both"] == 1


def test_no_votes_on_either_side_is_not_a_blind_check():
    result, fails = _blind_run([], [])
    assert not any("vote comparison did not run" in f for f in fails)


def test_load_govbot_vote_events_no_logs_dir_returns_empty_list(tmp_path):
    """Most bills never get a roll call -- no logs/ dir at all is normal, not an error."""
    bill_dir = tmp_path / "HB1"
    os.makedirs(bill_dir)
    assert _load_govbot_vote_events(str(bill_dir)) == []


def test_load_govbot_bill_assembles_full_shape(tmp_path):
    bill_dir = tmp_path / "SB60"
    _write_json(str(bill_dir / "metadata.json"), {
        "identifier": "SB 60",
        "title": "Income Tax Rate Amendments",
        "actions": [
            {"date": "2025-10-27T00:00:00+00:00", "description": "first"},
            {"date": "2026-03-23T13:29:00+00:00", "description": "Governor Signed"},
        ],
        "sponsorships": [
            {"name": "McCay, Daniel", "classification": "primary", "entity_type": "person",
             "primary": True, "person_id": None, "organization_id": None},
        ],
    })
    bill = _load_govbot_bill(str(bill_dir))
    assert bill["identifier"] == "SB 60"
    assert bill["title"] == "Income Tax Rate Amendments"
    assert bill["latest_action_description"] == "Governor Signed"
    assert bill["votes"] == []
    assert len(bill["sponsorships"]) == 1


def test_load_govbot_bill_missing_metadata_returns_none(tmp_path):
    """Matches fetch_bill()'s own None-on-not-found contract."""
    bill_dir = tmp_path / "NOBILL"
    os.makedirs(bill_dir)
    assert _load_govbot_bill(str(bill_dir)) is None


def test_load_govbot_bill_malformed_metadata_returns_none_not_raise(tmp_path):
    bill_dir = tmp_path / "SB60"
    os.makedirs(bill_dir)
    (bill_dir / "metadata.json").write_text("{not valid")
    assert _load_govbot_bill(str(bill_dir)) is None


def test_build_govbot_bill_index_keys_by_identifier_not_directory_name(tmp_path):
    """The real-world case this exists for: govbot's directory is "SB60" (no space)
    but the bill's own identifier field is "SB 60" (with a space, matching DDP's
    local DB format) -- confirmed directly against a real govbot clone."""
    session_dir = tmp_path / "country:us" / "state:ut" / "sessions" / "2026"
    _write_json(str(session_dir / "bills" / "SB60" / "metadata.json"), {
        "identifier": "SB 60", "title": "Some Bill", "actions": [], "sponsorships": [],
    })
    index = build_govbot_bill_index("ut", "2026", str(tmp_path))
    assert list(index.keys()) == ["SB 60"]
    assert "SB60" not in index


def test_build_govbot_bill_index_skips_bills_missing_metadata(tmp_path):
    session_dir = tmp_path / "country:us" / "state:ut" / "sessions" / "2026"
    os.makedirs(str(session_dir / "bills" / "BROKEN"))
    _write_json(str(session_dir / "bills" / "SB60" / "metadata.json"), {
        "identifier": "SB 60", "title": "Real Bill", "actions": [], "sponsorships": [],
    })
    index = build_govbot_bill_index("ut", "2026", str(tmp_path))
    assert list(index.keys()) == ["SB 60"]


def test_build_govbot_bill_index_missing_session_dir_returns_empty_dict(tmp_path):
    """The exact shape run_coverage_check_with_fallback() checks to decide whether
    a synced govbot repo actually has data for the requested session."""
    assert build_govbot_bill_index("ut", "2099", str(tmp_path)) == {}


def test_normalize_bill_identifier_strips_zero_padding():
    """govbot zero-pads MI's identifiers ("SB 0001"); DDP's local DB/api-v3 don't
    ("SB 1"). Confirmed 2026-09-14: unfixed, this alone made 1503 of 1590 MI bills
    look "missing" in Tier 1 when every one of them was actually present locally."""
    assert _normalize_bill_identifier("SB 0001") == "SB 1"
    assert _normalize_bill_identifier("HCR 0009") == "HCR 9"


def test_normalize_bill_identifier_adds_the_space_before_a_letter_suffix():
    # OPEN-1126: Nebraska appropriation bills and constitutional amendments (govbot has no space)
    assert _normalize_bill_identifier("LB1001A") == "LB 1001A"
    assert _normalize_bill_identifier("LR317CA") == "LR 317CA"
    assert _normalize_bill_identifier("LB 1001A") == "LB 1001A"
    assert _normalize_bill_identifier("LB 0032A") == "LB 32A"


def test_normalize_bill_identifier_leaves_unpadded_identifier_unchanged():
    assert _normalize_bill_identifier("HB 6244") == "HB 6244"


def test_normalize_bill_identifier_leaves_unrecognized_shape_unchanged():
    """Anything beyond a plain PREFIX-space-digits shape (e.g. a version suffix)
    is passed through as-is rather than risk mangling a format not seen yet."""
    assert _normalize_bill_identifier("SB 1071 (S-1)") == "SB 1071 (S-1)"


def test_build_govbot_bill_index_keys_are_normalized_for_zero_padded_identifier(tmp_path):
    """The index key -- not just the bill's own `identifier` field -- must be in
    DDP's local unpadded format, since Tier 1's identifier-set diff and Tier 2's
    govbot_index.get(identifier) lookup both key off it directly."""
    session_dir = tmp_path / "country:us" / "state:mi" / "sessions" / "2025-2026"
    _write_json(str(session_dir / "bills" / "SB0001" / "metadata.json"), {
        "identifier": "SB 0001", "title": "Some Bill", "actions": [], "sponsorships": [],
    })
    index = build_govbot_bill_index("mi", "2025-2026", str(tmp_path))
    assert list(index.keys()) == ["SB 1"]


def test_run_git_returns_true_and_stdout_on_success():
    ok, output = _run_git(["--version"])
    assert ok is True
    assert "git version" in output


def test_run_git_returns_false_and_stderr_on_failure():
    ok, output = _run_git(["not-a-real-git-subcommand"])
    assert ok is False


def test_run_git_returns_false_on_timeout():
    with patch("subprocess.run", side_effect=_subprocess_module.TimeoutExpired("git", 1)):
        ok, output = _run_git(["fetch"], timeout=1)
    assert ok is False
    assert "TimeoutExpired" in output


def test_ensure_govbot_repo_clones_when_not_present_locally(tmp_path, monkeypatch):
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path))
    calls = []

    def fake_run_git(args, cwd=None, timeout=300):
        calls.append((args, cwd))
        if args[0] == "clone":
            # Simulate a real clone by creating the .git dir the isdir check looks for.
            os.makedirs(os.path.join(args[-1], ".git"))
            return True, ""
        if args[0] == "log":
            return True, "abc1234 2026-12-01"
        return True, ""

    with patch("quality_check._run_git", side_effect=fake_run_git):
        ok, repo_path, detail = _ensure_govbot_repo("fl")

    assert ok is True
    assert repo_path == os.path.join(str(tmp_path), "fl-legislation")
    assert "abc1234" in detail
    assert calls[0][0][0] == "clone"


def test_ensure_govbot_repo_updates_when_already_present_locally(tmp_path, monkeypatch):
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path))
    repo_path = os.path.join(str(tmp_path), "fl-legislation")
    os.makedirs(os.path.join(repo_path, ".git"))
    calls = []

    def fake_run_git(args, cwd=None, timeout=300):
        calls.append(args[0])
        if args[0] == "log":
            return True, "def5678 2026-12-02"
        if args[0] == "rev-parse":
            return True, "def5678def"
        return True, ""

    with patch("quality_check._run_git", side_effect=fake_run_git):
        ok, path, detail = _ensure_govbot_repo("fl")

    assert ok is True
    assert path == repo_path
    assert calls == ["status", "pull", "rev-parse", "rev-parse", "log"]  # never re-clones an existing repo, never resets it
    assert "def5678" in detail and "2026-12-02" in detail


def test_ensure_govbot_repo_clone_failure_returns_false_with_reason(tmp_path, monkeypatch):
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path))
    with patch("quality_check._run_git", return_value=(False, "repository not found")):
        ok, path, detail = _ensure_govbot_repo("us")

    assert ok is False
    assert path is None
    assert "clone failed" in detail
    assert "repository not found" in detail


def test_ensure_govbot_repo_git_failure_on_an_existing_clone_returns_false_with_reason(tmp_path, monkeypatch):
    # OPEN-1447: a failed pull is no longer fatal (see test_quality_check_open1447_pull_excused.py); a clone git cannot even
    # read (status and log both fail) still is
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path))
    repo_path = os.path.join(str(tmp_path), "fl-legislation")
    os.makedirs(os.path.join(repo_path, ".git"))

    with patch("quality_check._run_git", return_value=(False, "not a git repository")):
        ok, path, detail = _ensure_govbot_repo("fl")

    assert ok is False
    assert path is None
    assert "update failed" in detail


def test_coverage_with_fallback_uses_govbot_when_repo_and_session_available(tmp_path):
    session_dir = tmp_path / "country:us" / "state:fl" / "sessions" / "2026"
    _write_json(str(session_dir / "bills" / "SB1" / "metadata.json"), {
        "identifier": "SB 1", "title": "x", "actions": [], "sponsorships": [],
    })
    report = MagicMock()
    conn = MagicMock()
    conn.cursor.return_value.fetchall.return_value = []

    with patch("quality_check._ensure_govbot_repo",
               return_value=(True, str(tmp_path), "synced main @ abc1234")):
        result = run_coverage_check_with_fallback(report, conn, "fl", "2026", api_key="unused")

    assert result["source"] == "govbot"
    assert "source_fallback_reason" not in result


def test_coverage_with_fallback_falls_back_when_repo_sync_fails():
    """The exact scenario OPEN-289 exists to handle gracefully: a jurisdiction with no
    govbot repo at all (or a network failure) must not crash the check -- it falls
    back to the pre-existing live-API methodology."""
    report = MagicMock()
    conn = MagicMock()

    with patch("quality_check._ensure_govbot_repo",
               return_value=(False, None, "clone failed: repository not found")), \
         patch("quality_check.run_coverage_check",
               return_value={"live": 0, "local": 0}) as mock_live:
        result = run_coverage_check_with_fallback(report, conn, "xx", "2026", api_key="key123",
                                                  live_api_fallback=True)

    mock_live.assert_called_once()
    assert result["source"] == "live_api_fallback"
    assert "repository not found" in result["source_fallback_reason"]


def test_coverage_with_fallback_falls_back_when_session_not_yet_synced(tmp_path):
    """A real govbot repo that simply doesn't have this session yet (e.g. a
    brand-new session govbot's CI hasn't caught up on) -- distinct from a clone
    failure, but the same fallback behavior either way."""
    os.makedirs(str(tmp_path / "country:us" / "state:fl" / "sessions"))  # no session subdir
    report = MagicMock()
    conn = MagicMock()

    with patch("quality_check._ensure_govbot_repo",
               return_value=(True, str(tmp_path), "synced main @ abc1234")), \
         patch("quality_check.run_coverage_check",
               return_value={"live": 0, "local": 0}) as mock_live:
        result = run_coverage_check_with_fallback(report, conn, "fl", "2026", api_key="key123",
                                                  live_api_fallback=True)

    mock_live.assert_called_once()
    assert result["source"] == "live_api_fallback"
    assert "no" in result["source_fallback_reason"] and "2026" in result["source_fallback_reason"]


def test_coverage_with_fallback_falls_back_when_bills_dir_exists_but_is_empty(tmp_path):
    """pm-review: the real bug this test pins down. An empty (or entirely
    unreadable) bills/ directory used to pass the old "does the directory exist"
    check and run Tier 1 against zero govbot bills -- missing = public_ids(empty)
    - local_ids is always empty, so the check silently reported a clean PASS
    ("no missing bills") while comparing against nothing at all. Must fall back
    to the live API instead, the same as a session that was never synced."""
    os.makedirs(str(tmp_path / "country:us" / "state:fl" / "sessions" / "2026" / "bills"))
    report = MagicMock()
    conn = MagicMock()

    with patch("quality_check._ensure_govbot_repo",
               return_value=(True, str(tmp_path), "synced main @ abc1234")), \
         patch("quality_check.run_coverage_check",
               return_value={"live": 0, "local": 0}) as mock_live:
        result = run_coverage_check_with_fallback(report, conn, "fl", "2026", api_key="key123",
                                                  live_api_fallback=True)

    mock_live.assert_called_once()
    assert result["source"] == "live_api_fallback"
    report.record.assert_not_called()  # never got as far as claiming a Tier 1 PASS


def test_govbot_bill_end_to_end_through_compare_bills(tmp_path):
    """Real Tier 2 adapter coverage, not just isolated field-parsing tests: build a
    realistic govbot bill (metadata.json + a real vote_event log, mirroring the
    actual UT SB 60 fixture this feature was verified against by hand) and a
    matching api-v3-shaped "local" bill, and confirm compare_bills() reports every
    category as a match -- title, latest action, vote event count, vote tally
    (including the per-voter diff path), and sponsorship count."""
    bill_dir = tmp_path / "SB60"
    _write_json(str(bill_dir / "metadata.json"), {
        "identifier": "SB 60",
        "title": "Income Tax Rate Amendments",
        "actions": [
            {"date": "2025-10-27T20:31:52+00:00", "description": "first action"},
            {"date": "2026-03-23T13:29:00+00:00", "description": "Governor Signed"},
        ],
        "sponsorships": [
            {"name": "McCay, Daniel", "classification": "primary", "entity_type": "person",
             "primary": True, "person_id": None, "organization_id": None},
        ],
    })
    _write_json(str(bill_dir / "logs" / "20260209T222457Z.vote_event.pass.upper.json"), {
        "motion_text": "Senate/ passed 2nd reading",
        "start_date": "2026-02-09T22:24:57+00:00",
        "organization": '~{"classification": "upper"}',
        "counts": [{"option": "yes", "value": 2}, {"option": "no", "value": 1}],
        "votes": [
            {"option": "yes", "voter_name": "Adams, J. Stuart", "note": ""},
            {"option": "yes", "voter_name": "Weiler, T.", "note": ""},
            {"option": "no", "voter_name": "Blouin, N.", "note": ""},
        ],
    })
    govbot_bill = _load_govbot_bill(str(bill_dir))

    local_bill = {
        "identifier": "SB 60",
        "title": "Income Tax Rate Amendments",
        "latest_action_description": "Governor Signed",
        "sponsorships": [{"name": "McCay, Daniel"}],
        "votes": [{
            "start_date": "2026-02-09T22:24:57+00:00",
            "motion_text": "Senate/ passed 2nd reading",
            "organization": {"classification": "upper"},
            "counts": [{"option": "yes", "value": 2}, {"option": "no", "value": 1}],
            "votes": [
                {"voter_name": "Adams, J. Stuart", "option": "yes"},
                {"voter_name": "Weiler, T.", "option": "yes"},
                {"voter_name": "Blouin, N.", "option": "no"},
            ],
        }],
    }

    report = Report()
    compare_bills(report, local_bill, govbot_bill, "UT SB 60 (2026)")

    symbols = [s for s, _, _ in report.checks]
    assert FAIL not in symbols, report.checks
    assert WARN not in symbols, report.checks
    assert symbols.count(PASS) >= 5  # title, latest_action, vote count, tally, sponsorships


# ── OPEN-445: Stage 3 structural gates ───────────────────────────────────────────
# Count-only Tier 1/Tier 2 checks can't see an unresolved reference, a cross-session key
# collision, or missing structural fields -- these four gates close that blind spot. Each gate
# function's own DB-touching dependency (count_people_loaded / find_db_vote_key_collisions /
# attribution_resolution_rates, all from qa_primitives.py) is monkeypatched here, since
# qa_primitives.py's own query-shape tests already live in test_qa_primitives.py -- these tests
# cover the gate functions' PASS/FAIL/SKIP decisions given a measured value, not the SQL.
# run_version_stage_coverage_gate is the one exception: it queries the DB directly and classifies
# with the REAL note_stage() (openstates-core is installed in this environment), so its tests use
# a fake cursor with real, recognizable note strings instead of a monkeypatched return value.

class _FakeVersionCursor:
    """Rows are (note, not_a_version, jurisdiction name, text): `notes` items are a note, a (note, True) pair
    for a paper whose document is flagged not-a-version, or a (note, flag, name, text) row (OPEN-1380). The SQL itself (the flag join) is measured against the
    replica, not here; `sql` is kept so a test can assert the query reads the flag."""
    def __init__(self, notes):
        self._notes = notes
        self.sql = None

    def execute(self, sql, params):
        self.sql = sql

    def fetchall(self):
        rows = [n if isinstance(n, tuple) else (n, False) for n in self._notes]
        return [r + ("Some State", None)[len(r) - 2:] for r in rows]


class _FakeVersionConn:
    def __init__(self, notes):
        self._cursor = _FakeVersionCursor(notes)

    def cursor(self):
        return self._cursor


# ── Gate 4: people loaded ───────────────────────────────────────────────────────

def test_people_loaded_gate_fails_on_zero(monkeypatch):
    monkeypatch.setattr("quality_check.count_people_loaded", lambda conn, st: 0)
    report = Report()
    run_people_loaded_gate(report, conn=None, jurisdiction_code="nc")
    assert [s for s, _, _ in report.checks] == [FAIL]


def test_people_loaded_gate_passes_on_positive_count(monkeypatch):
    monkeypatch.setattr("quality_check.count_people_loaded", lambda conn, st: 508)
    report = Report()
    run_people_loaded_gate(report, conn=None, jurisdiction_code="nc")
    symbol, label, detail = report.checks[0]
    assert symbol == PASS
    assert "508" in detail


# ── Gate 2: unique vote keys ─────────────────────────────────────────────────────

def _keyed(monkeypatch, keyed=10, total=10):
    monkeypatch.setattr("quality_check.count_db_votes_with_dedupe_key", lambda conn, st: (keyed, total))


@pytest.fixture(autouse=True)
def _no_govbot_data(monkeypatch, tmp_path):
    """OPEN-1547: the gate falls back to govbot's clone; these tests never read the real one."""
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path / "empty-govbot"))


def test_vote_key_uniqueness_gate_single_session_with_no_govbot_data_is_not_run(monkeypatch):
    _keyed(monkeypatch)
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions",
                         lambda conn, st: ({}, 1))
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="nc")
    symbol, _, detail = report.checks[0]
    assert symbol == NOT_RUN and "govbot has no vote data" in detail


def test_vote_key_uniqueness_gate_zero_sessions_with_no_govbot_data_is_not_run(monkeypatch):
    _keyed(monkeypatch)
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions",
                         lambda conn, st: ({}, 0))
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="us")
    assert [s for s, _, _ in report.checks] == [NOT_RUN]


def test_vote_key_uniqueness_gate_passes_with_no_collision_multi_session(monkeypatch):
    _keyed(monkeypatch)
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions",
                         lambda conn, st: ({}, 2))
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="va")
    assert [s for s, _, _ in report.checks] == [PASS]


def test_vote_key_uniqueness_gate_fails_on_collision(monkeypatch):
    _keyed(monkeypatch)
    # OPEN-397 shape: one dedupe_key shared by two (session, bill) pairs.
    monkeypatch.setattr(
        "quality_check.find_db_vote_key_collisions",
        lambda conn, st: ({"key-a": [("2025", "HB1"), ("2025E1", "HB1")]}, 2),
    )
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="nc")
    symbol, label, detail = report.checks[0]
    assert symbol == FAIL
    assert "key-a" in detail


def test_vote_key_uniqueness_gate_is_not_run_when_no_vote_has_a_key(monkeypatch):
    # OPEN-1081: Florida/Michigan/Utah/Washington shape: votes exist, none keyed, so "0 sessions" must not read as a pass
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions", lambda conn, st: ({}, 0))
    _keyed(monkeypatch, keyed=0, total=12106)
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="fl")
    symbol, label, detail = report.checks[0]
    assert symbol == NOT_RUN
    assert "0 of 12106" in detail and "dedupe_key" in detail and "govbot has no vote data" in detail


def test_vote_key_uniqueness_gate_no_votes_at_all_and_no_govbot_data_is_not_run(monkeypatch):
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions", lambda conn, st: ({}, 0))
    _keyed(monkeypatch, keyed=0, total=0)
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="us")
    assert [s for s, _, _ in report.checks] == [NOT_RUN]


# OPEN-1547: the gate checks govbot's votes across every session when the stored votes cannot answer.

def _govbot_event(motion="Third reading", date="2026-02-10", result="pass", chamber="lower", yes=60, no=38,
                  dedupe_key=None, bill_identifier="HB 1"):
    ev = {"identifier": "", "motion_text": motion, "start_date": date, "result": result,
          "organization": '~{"classification": "%s"}' % chamber, "bill_identifier": bill_identifier,
          "counts": [{"option": "yes", "value": yes}, {"option": "no", "value": no}], "votes": []}
    if dedupe_key is not None:
        ev["dedupe_key"] = dedupe_key
    return ev


def _write_govbot(root, st, sessions):
    """sessions: {session: {bill_folder: [vote_event dict, ...]}}, in govbot's real layout (vote_event_logs.jsonl,
    one {"id", "first_seen", "chamber", "vote_event"} object per line)."""
    import json
    for session, bills in sessions.items():
        for bill, events in bills.items():
            d = root / f"{st}-legislation" / "country:us" / f"state:{st}" / "sessions" / session / "bills" / bill
            d.mkdir(parents=True)
            (d / "vote_event_logs.jsonl").write_text(
                "".join(json.dumps({"id": "x", "first_seen": "2026-01-01", "vote_event": e}) + "\n" for e in events))


def _run_govbot_gate(monkeypatch, tmp_path, st, sessions, db=({}, 1), keyed=(5, 5)):
    _write_govbot(tmp_path / "gb", st, sessions)
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path / "gb"))
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions", lambda conn, s: db)
    _keyed(monkeypatch, *keyed)
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code=st)
    return report.checks[0]


def test_single_stored_session_is_checked_against_govbots_sessions_and_passes(monkeypatch, tmp_path):
    sessions = {"2025": {"HB1": [_govbot_event(dedupe_key="https://x/vote?KEY=1")]},
                "2026": {"HB1": [_govbot_event(dedupe_key="https://x/vote?KEY=2")]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "sc", sessions)
    assert symbol == PASS and "2 session(s)" in detail and "no key repeats" in detail


def test_a_dedupe_key_repeated_in_two_govbot_sessions_warns_and_names_the_files(monkeypatch, tmp_path):
    # the repeat is in govbot's fallback files, not in our stored votes: a warning, not a failure
    sessions = {"2025": {"HB1": [_govbot_event(dedupe_key="K")]}, "2026": {"HB9": [_govbot_event(dedupe_key="K")]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "sc", sessions)
    assert symbol == WARN and "1 key(s) repeat" in detail and "'K'" in detail and "fallback source" in detail
    assert "sessions/2025/bills/HB1/vote_event_logs.jsonl" in detail
    assert "sessions/2026/bills/HB9/vote_event_logs.jsonl" in detail


def test_a_dedupe_key_repeated_in_our_stored_votes_still_fails(monkeypatch, tmp_path):
    # two stored sessions, keyed, and the stored votes repeat a key: FAIL, and govbot is not consulted
    sessions = {"2025": {"HB1": [_govbot_event(dedupe_key="K")]}, "2026": {"HB9": [_govbot_event(dedupe_key="K")]}}
    db = ({"K": [("2025", "HB1"), ("2026", "HB9")]}, 2)
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "sc", sessions, db=db)
    assert symbol == FAIL and "dedupe_key(s) repeat" in detail and "govbot" not in detail


def test_the_same_vote_rescraped_into_one_session_and_bill_is_not_a_collision(monkeypatch, tmp_path):
    ev = _govbot_event(dedupe_key="K")
    symbol, _, _ = _run_govbot_gate(monkeypatch, tmp_path, "sc", {"2026": {"HB1": [ev, ev, ev]}})
    assert symbol == PASS


def test_a_key_shared_by_two_bills_in_one_session_warns(monkeypatch, tmp_path):
    sessions = {"2026": {"HB1": [_govbot_event(dedupe_key="K")], "HB2": [_govbot_event(dedupe_key="K")]}}
    symbol, _, _ = _run_govbot_gate(monkeypatch, tmp_path, "oh", sessions)
    assert symbol == WARN


def test_unkeyed_votes_use_the_derived_key_and_say_so(monkeypatch, tmp_path):
    # Alaska/Tennessee shape: no dedupe_key. Same bill number, same day, same words, same tally in two sessions.
    sessions = {"33": {"HB1": [_govbot_event()]}, "34": {"HB1": [_govbot_event()]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "ak", sessions, db=({}, 0), keyed=(0, 9))
    assert symbol == WARN and "'derived'" in detail
    ok = {"33": {"HB1": [_govbot_event()]}, "34": {"HB1": [_govbot_event(date="2027-02-10")]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path / "b", "ak", ok, db=({}, 0), keyed=(0, 9))
    assert symbol == PASS and "2 have no dedupe_key" in detail and "(derived)" in detail


def test_derived_key_tells_apart_votes_that_differ_in_chamber_motion_result_or_tally(monkeypatch, tmp_path):
    variants = [_govbot_event(chamber="upper"), _govbot_event(motion="Second reading"),
                _govbot_event(result="fail"), _govbot_event(yes=61)]
    sessions = {"33": {"HB1": [_govbot_event()]}, "34": {"HB1": variants}}
    symbol, _, _ = _run_govbot_gate(monkeypatch, tmp_path, "tn", sessions, db=({}, 0), keyed=(0, 9))
    assert symbol == PASS


def test_derived_key_names_the_bill_so_two_bills_with_the_same_tally_are_not_a_collision(monkeypatch, tmp_path):
    sessions = {"33": {"HB1": [_govbot_event()]}, "34": {"HB2": [_govbot_event()]}}
    symbol, _, _ = _run_govbot_gate(monkeypatch, tmp_path, "tn", sessions, db=({}, 0), keyed=(0, 9))
    assert symbol == PASS


def test_a_database_answer_is_kept_when_the_stored_votes_can_answer(monkeypatch, tmp_path):
    # two stored sessions, keyed: the database result stands, govbot is not consulted
    sessions = {"2025": {"HB1": [_govbot_event(dedupe_key="K")]}, "2026": {"HB9": [_govbot_event(dedupe_key="K")]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "nc", sessions, db=({}, 2))
    assert symbol == PASS and "govbot" not in detail


def test_govbot_check_never_writes_into_the_clone_and_makes_no_network_call(monkeypatch, tmp_path):
    import subprocess
    sessions = {"2026": {"HB1": [_govbot_event(dedupe_key="K")]}}
    _write_govbot(tmp_path / "gb", "sc", sessions)
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path / "gb"))
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: (_ for _ in ()).throw(AssertionError("no git/network")))
    before = sorted(str(p) for p in (tmp_path / "gb").rglob("*"))
    assert govbot_vote_key_collisions("sc")["collisions"] == {}
    assert before == sorted(str(p) for p in (tmp_path / "gb").rglob("*"))


def test_an_unreadable_vote_log_next_to_a_valid_one_fails_never_passes(monkeypatch, tmp_path):
    sessions = {"2026": {"HB1": [_govbot_event(dedupe_key="K")], "HB2": [_govbot_event(dedupe_key="L")]}}
    _write_govbot(tmp_path / "gb", "sc", sessions)
    bad = next((tmp_path / "gb").rglob("HB2/vote_event_logs.jsonl"))
    bad.write_bytes(b"\xff\xfe not utf-8 \xff")
    monkeypatch.setattr("quality_check.GOVBOT_DATA_DIR", str(tmp_path / "gb"))
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions", lambda conn, s: ({}, 1))
    _keyed(monkeypatch, 5, 5)
    report = Report()
    run_vote_key_uniqueness_gate(report, conn=None, jurisdiction_code="sc")
    symbol, _, detail = report.checks[0]
    assert symbol == FAIL and "1 vote log file(s) could not be read" in detail


def test_malformed_count_entries_and_mixed_keyed_unkeyed_events_do_not_crash(monkeypatch, tmp_path):
    odd = _govbot_event()
    odd["counts"] = [None, "x", {"option": "yes", "value": 3}]
    sessions = {"33": {"HB1": [odd, _govbot_event(dedupe_key="K")]}, "34": {"HB2": [_govbot_event(dedupe_key="J")]}}
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "tn", sessions, db=({}, 0), keyed=(0, 9))
    assert symbol == PASS and "1 have no dedupe_key" in detail


def test_govbot_folder_with_no_vote_lines_is_not_run(monkeypatch, tmp_path):
    symbol, _, detail = _run_govbot_gate(monkeypatch, tmp_path, "sc", {"2026": {"HB1": []}})
    assert symbol == NOT_RUN and "govbot has no vote data" in detail


def test_summary_names_a_not_run_gate_and_is_not_a_failure(capsys):
    report = Report()
    report.record(PASS, "FL: people loaded", "539 people")
    report.record(NOT_RUN, "FL: unique vote keys", "NOT RUN: 0 of 5 stored votes carry a dedupe_key")
    assert report.summary() is True  # exit status is unchanged (a gate change is Ramon's call)
    out = capsys.readouterr().out
    assert "1 NOT RUN" in out and "NOT VERIFIED" in out and "FL: unique vote keys" in out


def test_count_db_votes_with_dedupe_key_reads_keyed_and_total():
    class Cur:
        def execute(self, sql, params): self.sql = sql
        def fetchone(self): return (3, 7)
    class Conn:
        def cursor(self): return Cur()
    assert count_db_votes_with_dedupe_key(Conn(), "fl") == (3, 7)


# ── Gate 3: version stage coverage ──────────────────────────────────────────────

def test_version_stage_coverage_gate_not_applicable_with_no_versions():
    conn = _FakeVersionConn([])
    report = Report()
    result = run_version_stage_coverage_gate(report, conn, "nc")
    assert [s for s, _, _ in report.checks] == [SKIP]
    assert result == {"total": 0, "no_stage": 0}


def test_version_stage_coverage_gate_uses_real_note_stage_classifier():
    # "Ratified" and "Bill Text" are both real, recognized note_stage() shapes; "Some Unrecognized
    # Thing" matches none of them and classifies as STAGE_UNKNOWN.
    conn = _FakeVersionConn(["Ratified", "Bill Text", "Some Unrecognized Thing"])
    report = Report()
    result = run_version_stage_coverage_gate(report, conn, "nc")
    assert result == {"total": 3, "no_stage": 1}


def test_version_stage_coverage_gate_fails_above_ceiling():
    notes = ["Unrecognized A", "Unrecognized B", "Unrecognized C", "Unrecognized D", "Ratified"]
    conn = _FakeVersionConn(notes)
    assert (4 / 5) > VERSION_STAGE_UNKNOWN_CEILING
    report = Report()
    run_version_stage_coverage_gate(report, conn, "xx")
    assert [s for s, _, _ in report.checks] == [FAIL]


def test_version_stage_coverage_gate_passes_below_ceiling():
    notes = ["Ratified"] * 99 + ["Unrecognized"]
    conn = _FakeVersionConn(notes)
    assert (1 / 100) < VERSION_STAGE_UNKNOWN_CEILING
    report = Report()
    run_version_stage_coverage_gate(report, conn, "xx")
    assert [s for s, _, _ in report.checks] == [PASS]


def test_version_stage_coverage_gate_excludes_flagged_not_a_version_papers():
    # OPEN-1293: 4 flagged no-stage papers must not count; 1 real version with a stage remains.
    conn = _FakeVersionConn([("133B", True), ("218A", True), ("HCR6011A", True),
                             ("Unrecognized", True), "Ratified"])
    report = Report()
    result = run_version_stage_coverage_gate(report, conn, "sd")
    symbol, _, detail = report.checks[0]
    assert (symbol, result) == (PASS, {"total": 1, "no_stage": 0})
    assert "4 flagged not-a-version excluded" in detail


def test_version_stage_coverage_gate_still_counts_unflagged_no_stage_version():
    conn = _FakeVersionConn([("Unrecognized A", True), "Unrecognized B", "Unrecognized C", "Ratified"])
    report = Report()
    result = run_version_stage_coverage_gate(report, conn, "sd")
    assert report.checks[0][0] == FAIL
    assert result == {"total": 3, "no_stage": 2}


def test_version_stage_coverage_gate_all_flagged_is_not_applicable():
    conn = _FakeVersionConn([("133B", True), ("218A", True)])
    report = Report()
    run_version_stage_coverage_gate(report, conn, "sd")
    symbol, _, detail = report.checks[0]
    assert symbol == SKIP and "2 flagged not-a-version excluded" in detail


def test_version_stage_coverage_gate_query_keeps_versions_without_a_document_row():
    # A version with no document row, or a null flag, must still be counted: the query may only
    # drop a version that HAS a document with is_bill_version false.
    conn = _FakeVersionConn(["Ratified"])
    run_version_stage_coverage_gate(Report(), conn, "sd")
    sql = " ".join(conn._cursor.sql.split())
    assert "d.is_bill_version IS FALSE" in sql and "EXISTS" in sql
    assert "JOIN ddp_bill_version_document" not in sql  # no inner join that drops rows


# ── Gate 1: attribution resolution ──────────────────────────────────────────────

def test_attribution_resolution_gate_reports_votes_and_sponsorships_separately(monkeypatch):
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 72058, "unresolved": 611},
        "sponsorships": {"total": 26095, "unresolved": 898},
    })
    report = Report()
    run_attribution_resolution_gate(report, conn=None, jurisdiction_code="nc")
    labels = [label for _, label, _ in report.checks]
    assert any("votes" in label for label in labels)
    assert any("sponsorships" in label for label in labels)
    assert [s for s, _, _ in report.checks] == [PASS, PASS]


def test_attribution_resolution_gate_fails_above_ceiling_independently(monkeypatch):
    # MA shape: votes fail, sponsorships pass -- each side must be judged on its own.
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 44804, "unresolved": 7194},          # 16.1%, over the ceiling
        "sponsorships": {"total": 37657, "unresolved": 582},    # 1.5%, under the ceiling
    })
    report = Report()
    run_attribution_resolution_gate(report, conn=None, jurisdiction_code="ma")
    votes_symbol = report.checks[0][0]
    sponsorships_symbol = report.checks[1][0]
    assert votes_symbol == FAIL
    assert sponsorships_symbol == PASS


def test_attribution_resolution_gate_not_applicable_for_zero_population(monkeypatch):
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 0, "unresolved": 0},
        "sponsorships": {"total": 0, "unresolved": 0},
    })
    report = Report()
    run_attribution_resolution_gate(report, conn=None, jurisdiction_code="xx")
    assert [s for s, _, _ in report.checks] == [SKIP, SKIP]


# ── NC acceptance scenarios (OPEN-445's own AC) ─────────────────────────────────
# notes/nc-tier2-250-bill-baseline-sweep-20260831.md documents NC's exact measured numbers before
# and after `os-people to-database nc` ran (2026-09-01 window) -- these fixtures reproduce those
# exact documented numbers rather than requiring a live DB snapshot from that date, which does not
# exist. The two gates reproduced here (people loaded, attribution resolution) are the ones that
# note actually measured before/after; vote-key uniqueness and version stage coverage are
# independently covered above and are not claimed to have had any particular value on 2026-09-01.

def test_nc_2026_09_01_people_not_loaded_fails_people_and_attribution_gates(monkeypatch):
    """NC's documented pre-fix state: 0 people loaded, every personvote/sponsorship unresolved
    (100%/100%) -- the exact state the ticket exists to catch, where Tier 1/Tier 2 count gates
    passed 2,338/2,338 bills and 1,081/1,081 checks regardless."""
    monkeypatch.setattr("quality_check.count_people_loaded", lambda conn, st: 0)
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 72058, "unresolved": 72058},
        "sponsorships": {"total": 26095, "unresolved": 26095},
    })
    report = Report()
    run_people_loaded_gate(report, conn=None, jurisdiction_code="nc")
    run_attribution_resolution_gate(report, conn=None, jurisdiction_code="nc")
    symbols = [s for s, _, _ in report.checks]
    assert symbols == [FAIL, FAIL, FAIL]
    assert report.summary() is False  # blocking, not advisory


def test_nc_today_passes_people_and_attribution_gates_with_the_documented_itemized_remainder(monkeypatch):
    """NC's current documented state (OPEN-233/234's 611 unresolved vote rows, 898 unresolved
    sponsorships) clears the calibrated ceiling -- the ticket's own acceptance wording ("gate 1
    needs a stated threshold accounting for 611 unresolved vote rows")."""
    monkeypatch.setattr("quality_check.count_people_loaded", lambda conn, st: 508)
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 72058, "unresolved": 611},
        "sponsorships": {"total": 26095, "unresolved": 898},
    })
    assert (611 / 72058) < ATTRIBUTION_UNRESOLVED_CEILING
    assert (898 / 26095) < ATTRIBUTION_UNRESOLVED_CEILING
    report = Report()
    run_people_loaded_gate(report, conn=None, jurisdiction_code="nc")
    run_attribution_resolution_gate(report, conn=None, jurisdiction_code="nc")
    symbols = [s for s, _, _ in report.checks]
    assert FAIL not in symbols
    assert report.summary() is True


# ── run_structural_gates(): no short-circuiting, all four always run ────────────

def test_run_structural_gates_runs_all_four_gates_independently(monkeypatch):
    monkeypatch.setattr("quality_check.count_people_loaded", lambda conn, st: 0)
    monkeypatch.setattr("quality_check.count_db_votes_with_dedupe_key", lambda conn, st: (10, 10))
    monkeypatch.setattr("quality_check.find_db_vote_key_collisions",
                         lambda conn, st: ({"k": [("2025", "HB1"), ("2026", "HB1")]}, 2))
    monkeypatch.setattr("quality_check.attribution_resolution_rates", lambda conn, st: {
        "votes": {"total": 100, "unresolved": 100},
        "sponsorships": {"total": 100, "unresolved": 100},
    })
    conn = _FakeVersionConn(["Unrecognized"] * 10)
    report = Report()
    run_structural_gates(report, conn, "nc")
    # 5 checks: people, vote-keys, version-stage, attribution-votes, attribution-sponsorships --
    # every gate ran and reported even though the first one already failed (no short-circuit).
    assert len(report.checks) == 5
    assert report.checks[0][0] == FAIL  # people loaded
    assert report.checks[1][0] == FAIL  # vote key collision
    assert report.checks[2][0] == FAIL  # version stage (10/10 unknown, over ceiling)
    assert report.checks[3][0] == FAIL  # attribution votes
    assert report.checks[4][0] == FAIL  # attribution sponsorships


def test_print_structural_gate_recommendation_lists_failed_gates(capsys):
    report = Report()
    report.record(PASS, "NC: people loaded", "508 people loaded")
    report.record(FAIL, "NC: attribution resolution (votes)", "100/100 unresolved (100.0%)")
    print_structural_gate_recommendation(report, "nc")
    out = capsys.readouterr().out
    assert "attribution resolution (votes)" in out
    assert "quality-regression" in out
    assert "Stage 1" in out


def test_print_structural_gate_recommendation_silent_when_nothing_failed(capsys):
    report = Report()
    report.record(PASS, "NC: people loaded", "508 people loaded")
    capsys.readouterr()  # discard record()'s own print, only assert on the recommendation itself
    print_structural_gate_recommendation(report, "nc")
    out = capsys.readouterr().out
    assert out == ""


# ── OPEN-847: one govbot session folder vs several of our sessions ──────────────

from quality_check import _govbot_session_group, run_govbot_coverage_check, PASS, WARN


def test_govbot_session_group_maps_govbot_folder_to_our_sessions():
    assert _govbot_session_group("me", "132") == ("132", ["132R1", "132S1", "132R2"])
    assert _govbot_session_group("md", "2026") == ("2026", ["2026", "2026s1"])
    # OPEN-1227: govbot's one 2025-2026 folder is our 2025 (filed 2025) + 2026
    assert _govbot_session_group("ok", "2026") == ("2026", ["2025", "2026"])
    assert _govbot_session_group("ok", "2025") == ("2026", ["2025", "2026"])


def test_govbot_session_group_accepts_one_of_our_sessions():
    """`--coverage me 132R2` (the run OPEN-672 tried) reads govbot's whole `132`."""
    assert _govbot_session_group("me", "132R2") == ("132", ["132R1", "132S1", "132R2"])
    assert _govbot_session_group("md", "2026s1") == ("2026", ["2026", "2026s1"])


def test_govbot_session_group_unmapped_is_unchanged():
    assert _govbot_session_group("al", "2026") == ("2026", ["2026"])
    assert _govbot_session_group("pa", "2025-2026") == ("2025-2026", ["2025-2026"])
    # the same session name in another state is not mapped
    assert _govbot_session_group("ut", "2026") == ("2026", ["2026"])


def _run_grouped(govbot_ids, ours_by_session, session, local_sessions=None):
    report = MagicMock()
    with patch("quality_check.fetch_all_local_identifiers",
               side_effect=lambda conn, j, s: set(ours_by_session.get(s, ()))) as fetch_ids, \
         patch("quality_check.fetch_bill", return_value={}) as fetch_bill, \
         patch("quality_check.compare_bills") as compare:
        result = run_govbot_coverage_check(
            report, MagicMock(), "me", session, {i: {} for i in govbot_ids},
            local_sessions=local_sessions)
    return report, result, fetch_ids, fetch_bill, compare


def test_grouped_tier1_counts_bills_in_any_of_our_sessions():
    ours = {"132R1": ["LD 1"], "132S1": ["LD 2"], "132R2": ["LD 3"]}
    report, result, fetch_ids, _, _ = _run_grouped(
        ["LD 1", "LD 2", "LD 3"], ours, "132", ["132R1", "132S1", "132R2"])
    assert result["missing"] == [] and result["extra"] == []
    assert result["local"] == 3 and result["tier2_checked"] == 3
    assert [c.args[2] for c in fetch_ids.call_args_list] == ["132R1", "132S1", "132R2"]
    passes = [c.args[1] for c in report.record.call_args_list if c.args[0] == PASS]
    assert any("Tier 1 coverage (govbot)" in p and "132R1+132S1+132R2" in p for p in passes)


def test_grouped_tier2_reads_each_bill_from_its_own_session():
    ours = {"2026": ["HB 1"], "2026s1": ["HB 2100"]}
    _, _, _, fetch_bill, compare = _run_grouped(
        ["HB 1", "HB 2100"], ours, "2026", ["2026", "2026s1"])
    called = {c.args[4]: c.args[3] for c in fetch_bill.call_args_list}
    assert called == {"HB 1": "2026", "HB 2100": "2026s1"}
    assert {c.kwargs["session"] for c in compare.call_args_list} == {"2026", "2026s1"}


def test_ungrouped_run_reads_only_the_named_session():
    """MD's 6 special-session bills are 'missing' when only 2026 is read -- the
    pre-OPEN-847 behaviour, still what an unmapped session gets."""
    ours = {"2026": ["HB 1"], "2026s1": ["HB 2100"]}
    report, result, fetch_ids, fetch_bill, _ = _run_grouped(["HB 1", "HB 2100"], ours, "2026")
    assert result["missing"] == ["HB 2100"]
    assert [c.args[2] for c in fetch_ids.call_args_list] == ["2026"]
    assert [c.args[3] for c in fetch_bill.call_args_list] == ["2026"]


def test_grouped_identifier_in_two_of_our_sessions_is_warned():
    ours = {"2026": ["HB 1"], "2026s1": ["HB 1"]}
    report, result, _, fetch_bill, _ = _run_grouped(["HB 1"], ours, "2026", ["2026", "2026s1"])
    warns = [c.args[1] for c in report.record.call_args_list if c.args[0] == WARN]
    assert any("more than one of our sessions" in w and "HB 1" in w for w in warns)
    assert [c.args[3] for c in fetch_bill.call_args_list] == ["2026"]


def test_coverage_with_fallback_uses_govbot_group_for_one_of_our_sessions(tmp_path):
    session_dir = tmp_path / "country:us" / "state:me" / "sessions" / "132"
    _write_json(str(session_dir / "bills" / "LD1" / "metadata.json"), {
        "identifier": "LD 1", "title": "x", "actions": [], "sponsorships": [],
    })
    with patch("quality_check._ensure_govbot_repo",
               return_value=(True, str(tmp_path), "synced main @ abc1234")), \
         patch("quality_check.run_govbot_coverage_check", return_value={}) as gov, \
         patch("quality_check.run_coverage_check") as live:
        result = run_coverage_check_with_fallback(MagicMock(), MagicMock(), "me", "132R2",
                                                  api_key="unused")
    live.assert_not_called()
    assert result["source"] == "govbot"
    assert gov.call_args.args[3] == "132"
    assert gov.call_args.kwargs["local_sessions"] == ["132R1", "132S1", "132R2"]


# ── OPEN-1380: the gate passes the stored page text to a state's text-reading stage rule ──────────────────────

class _FakeOrdering:
    """A stand-in for core's version_ordering with the OPEN-1361 hook: South Carolina reads the text."""
    STAGE_UNKNOWN = 0
    _DOCUMENT_RANKS = {"South Carolina": object()}

    @staticmethod
    def note_stage(note):
        return (0, 0.0)  # a dated note alone has no stage

    @staticmethod
    def version_stage(name, note, text=None):
        if name == "South Carolina" and text and text.startswith("Committee Report"):
            return (2, 0.0)
        if name == "Tennessee" and note == "Current Version":
            return (5, 0.0)  # OPEN-1407: core's explicit current-text stage, for Tennessee only
        return (0, 0.0)


def _use_ordering(monkeypatch, module):
    import sys
    import types
    pkg = types.ModuleType("openstates.utils")
    pkg.version_ordering = module
    monkeypatch.setitem(sys.modules, "openstates.utils", pkg)
    monkeypatch.setitem(sys.modules, "openstates.utils.version_ordering", module)


def test_version_stage_gate_passes_page_text_to_a_state_that_reads_it(monkeypatch):
    _use_ordering(monkeypatch, _FakeOrdering)
    rows = [("04/16/2026", False, "South Carolina", "Committee Report ...")] * 9 + \
           [("04/17/2026", False, "South Carolina", "cover sheet")]
    result = run_version_stage_coverage_gate(Report(), _FakeVersionConn(rows), "sc")
    assert result == {"total": 10, "no_stage": 1}


def test_version_stage_gate_ignores_text_for_a_state_that_does_not_read_it(monkeypatch):
    _use_ordering(monkeypatch, _FakeOrdering)
    rows = [("04/16/2026", False, "Texas", "Committee Report ...")] * 4
    result = run_version_stage_coverage_gate(Report(), _FakeVersionConn(rows), "tx")
    assert result == {"total": 4, "no_stage": 4}


# ── OPEN-1413: a note-only state is read through the state-aware version_stage too (Tennessee's "Current Version") ──

def test_version_stage_gate_counts_tennessees_current_version_as_staged(monkeypatch):
    _use_ordering(monkeypatch, _FakeOrdering)
    rows = [("Current Version", False, "Tennessee", None)] * 53
    result = run_version_stage_coverage_gate(Report(), _FakeVersionConn(rows), "tn")
    assert result == {"total": 53, "no_stage": 0}


def test_version_stage_gate_leaves_another_states_current_version_unstaged(monkeypatch):
    _use_ordering(monkeypatch, _FakeOrdering)
    rows = [("Current Version", False, "Kentucky", None)] * 4
    result = run_version_stage_coverage_gate(Report(), _FakeVersionConn(rows), "ky")
    assert result == {"total": 4, "no_stage": 4}


def test_version_stage_gate_falls_back_to_the_note_when_core_has_no_text_hook(monkeypatch):
    import types
    old = types.ModuleType("openstates.utils.version_ordering")
    old.note_stage = lambda note: (0, 0.0)
    old.STAGE_UNKNOWN = 0
    _use_ordering(monkeypatch, old)
    rows = [("04/16/2026", False, "South Carolina", "Committee Report ...")] * 4
    result = run_version_stage_coverage_gate(Report(), _FakeVersionConn(rows), "sc")
    assert result == {"total": 4, "no_stage": 4}
