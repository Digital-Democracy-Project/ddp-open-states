"""
OPEN-1375: govbot writes a vote event with an all-zero tally and no voters for bill actions that
only mention a vote ("Laid on Clerk's Desk"); quality_check.py --coverage counted them as votes our
ETL "is missing" (Virginia 2026S1: 731 of 762 events, 299 bills flagged). The check leaves them out.
"""

from quality_check import (
    Report, FAIL, PASS, drop_govbot_placeholder_votes, is_govbot_placeholder_vote,
    run_govbot_coverage_check,
)


def _event(text, counts, votes=(), date="2026-02-10", chamber="lower"):
    return {"start_date": date, "motion_text": text, "organization": {"classification": chamber},
            "counts": counts, "votes": list(votes)}


def _counts(y, n, other=0):
    return [{"option": "yes", "value": y}, {"option": "no", "value": n}, {"option": "other", "value": other}]


PLACEHOLDER = _event("Laid on Clerk's Desk", _counts(0, 0))
REAL = _event("Passed House", _counts(60, 38))


def test_a_zero_zero_event_with_no_voters_is_a_placeholder():
    assert is_govbot_placeholder_vote(PLACEHOLDER)


def test_no_counts_and_no_voters_is_a_placeholder():
    assert is_govbot_placeholder_vote(_event("Prefiled and laid on Speaker's table", []))


def test_a_voice_vote_with_a_result_but_a_real_count_is_kept():
    assert not is_govbot_placeholder_vote(_event("Agreed to by voice vote", _counts(1, 0)))


def test_a_vote_with_named_voters_but_zero_counts_is_kept():
    ev = _event("Passed", _counts(0, 0), votes=[{"voter_name": "A. Member", "option": "yes"}])
    assert not is_govbot_placeholder_vote(ev)


def test_a_vote_with_only_an_other_count_is_kept():
    assert not is_govbot_placeholder_vote(_event("Absent", _counts(0, 0, 3)))


def test_drop_returns_the_real_votes_and_the_number_left_out():
    kept, n = drop_govbot_placeholder_votes([PLACEHOLDER, REAL, PLACEHOLDER])
    assert kept == [REAL] and n == 2


def _run(govbot_votes, state="va"):
    local = {"identifier": "HB 1", "session": "2026S1", "title": "t", "versions": [], "actions": [],
             "sponsorships": [], "votes": [REAL]}
    govbot = {"HB 1": {"identifier": "HB 1", "title": "t", "latest_action_description": "",
                       "sponsorships": [], "votes": govbot_votes}}

    class Api:
        def identifiers(self, session): return {"HB 1"}
        def bill(self, session, identifier): return local
        def shared_date_count(self, session): return lambda *a: 0

    report = Report()
    result = run_govbot_coverage_check(report, None, state, "2026S1", govbot, api_bills=Api())
    return report, result


def test_virginia_placeholders_no_longer_make_us_look_like_we_miss_votes():
    report, result = _run([REAL, PLACEHOLDER, PLACEHOLDER], "va")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert any(s == PASS and "vote event count matches (1)" in l for s, l, _ in report.checks)
    assert result["placeholder_votes_dropped"] == 2


def test_a_state_not_on_the_list_is_compared_raw():
    # Arizona / Delaware record real votes with no tally (our DB holds them too): never left out
    for state in ("az", "de", "ne", "fl", "ak"):
        report, result = _run([REAL, PLACEHOLDER], state)
        assert result["placeholder_votes_dropped"] == 0, state
        assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks), state


def test_a_real_missing_vote_is_still_reported():
    second = _event("Passed Senate", _counts(20, 19), chamber="upper")
    report, result = _run([REAL, second, PLACEHOLDER])
    assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks)
    assert result["placeholder_votes_dropped"] == 1
