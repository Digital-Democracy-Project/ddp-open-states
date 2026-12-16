"""
OPEN-1447: quality_check.py's coverage comparison reported our data as wrong where govbot's copy was.

Four rules, each with real cases (bill, chamber, date, tally, wording and scrape batch copied from
govbot's own files on the Mac, 2026-12-15; no voter and no person is carried):
  1. a count of 0 and a missing count are the same count (Virginia 2026S1: an extra "other: 0");
  2. govbot's older copy of a vote is not a second vote: same chamber, same tally, dated within a day, from an
     EARLIER scrape (Wyoming HB 116 / HB 144, Ohio HB 3 / SB 293, New Hampshire repeats). Never within one scrape,
     never across more than a day, never for another tally; a vote govbot holds ONCE and we lack is still reported
     (New Hampshire SB 655);
  3. sponsors are compared only for the kinds the other side lists (Wisconsin: govbot lists only primaries);
  4. a session govbot cannot serve is a FAIL that says so, not a comparison against the public API (Virginia 2026).
"""

from unittest.mock import MagicMock, patch

import quality_check as qc
from quality_check import (
    FAIL, PASS, WARN, Report, collapse_superseded_govbot_votes, compare_bills,
    run_coverage_check_with_fallback, run_govbot_coverage_check,
)

D1, D2, D3, D4 = ("2026-07-14T22:40:30", "2026-08-25T06:25:08", "2026-08-26T06:27:14", "2026-09-19T09:52:01")


def _counts(c):
    return [{"option": k, "value": v} for k, v in c.items()]


def _e(batch, first_seen, date, text, chamber, **counts):
    return {"_batch": batch, "_first_seen": first_seen, "start_date": date, "motion_text": text,
            "organization": {"classification": chamber}, "counts": _counts(counts), "votes": []}


def _tallies(events):
    return sorted((e["organization"]["classification"], e["start_date"][:10],
                   tuple(sorted((k["option"], k["value"]) for k in e["counts"]))) for e in events)


# ── real govbot histories ──────────────────────────────────────────────────────────

def wy_hb116():
    return [
        _e("d2e", D1, "2026-02-11T18:35:16", "H Failed Introduction 39-21-2-0-0", "lower", yes=39, no=21, excused=2),
        _e("d2e", D1, "2026-02-13T18:17:07", "H Pursuant to HR 12-11a Passed by Roll Call 47-12-3-0-0", "lower",
           yes=47, no=12, excused=3),
        _e("d2e", D1, "2026-02-18T07:24:01", "H05 - Agriculture:Recommend Do Pass 8-1-0-0-0", "lower", yes=8, no=1),
        _e("d2e", D1, "2026-02-22T04:13:47", "H 3rd Reading:Passed 44-17-1-0-0", "lower", yes=44, no=17, excused=1),
        _e("7ae", D2, "2026-02-13T18:04:00", "H Pursuant to HR 12-11 (a) Passed by Roll Call 45-14-3-0-0", "lower",
           yes=45, no=14, excused=3),
        _e("7ae", D2, "2026-02-13T18:15:00", "H Introduced and Referred to H05 - Agriculture Passed by Roll Call "
           "47-12-3-0-0", "lower", yes=47, no=12, excused=3),
        _e("82b", D4, "2026-02-11T18:35:16", "H Failed Introduction 39-21-2-0-0", "lower", yes=39, no=21, excused=2),
        _e("82b", D4, "2026-02-13T18:04:00", "H Pursuant to HR 12-11 (a) Passed by Roll Call 45-14-3-0-0", "lower",
           yes=45, no=14, excused=3),
        _e("82b", D4, "2026-02-13T18:15:00", "H Introduced and Referred to H05 - Agriculture Passed by Roll Call "
           "47-12-3-0-0", "lower", yes=47, no=12, excused=3),
        _e("82b", D4, "2026-02-22T04:13:47", "H 3rd Reading:Passed 44-17-1-0-0", "lower", yes=44, no=17, excused=1),
    ]


def wy_hb144():
    return [
        _e("d2e", D1, "2026-02-11T23:57:53", "H Introduced and Referred to H07 - Corporations 58-2-2-0-0", "lower",
           yes=58, no=2, excused=2),
        _e("d2e", D1, "2026-02-14T02:26:55", "H07 - Corporations:Recommend Amend and Do Pass 8-1-0-0-0", "lower",
           yes=8, no=1),
        _e("7ae", D2, "2026-02-23T15:58:00", "H COW:H Motion to move Bill up for Consideration Failed", "lower",
           yes=21, no=37, excused=4),
        _e("da0", D3, "2026-02-23T15:58:00", "H Motion to move Bill up in General File Failed by Roll", "lower",
           yes=21, no=37, excused=4),
        _e("82b", D4, "2026-02-11T23:57:53", "H Introduced and Referred to H07 - Corporations 58-2-2-0-0", "lower",
           yes=58, no=2, excused=2),
        _e("82b", D4, "2026-02-14T02:26:55", "H07 - Corporations:Recommend Amend and Do Pass 8-1-0-0-0", "lower",
           yes=8, no=1),
        _e("82b", D4, "2026-02-23T15:58:00", "H Motion to move Bill up in General File Failed by Roll", "lower",
           yes=21, no=37, excused=4),
    ]


def oh_sb293():
    return [
        _e("720", "2025-11-27T09:11:46", "2025-11-20T07:35:44", "Concurred in House amendments", "upper", yes=23, no=10),
        _e("720", "2025-11-27T09:11:46", "2025-11-20T02:02:03", "Passed", "lower", yes=61, no=30),
        _e("720", "2025-11-27T09:11:46", "2025-11-19T02:50:14", "Reported", "lower", yes=8, no=4),
        _e("720", "2025-11-27T09:11:46", "2025-11-06T01:02:25", "Passed", "upper", yes=23, no=10),
        _e("720", "2025-11-27T09:11:46", "2025-11-05T21:02:12", "Reported", "upper", yes=5, no=2),
        _e("5a5", "2026-07-13T23:26:20", "2025-11-21T03:35:44", "Concurred in House amendments", "upper", yes=23, no=10),
        _e("bea", "2026-10-20T10:22:00", "2025-11-19T02:50:14", "Reported", "lower", yes=8, no=4),
        _e("bea", "2026-10-20T10:22:00", "2025-11-05T21:02:12", "Reported", "upper", yes=5, no=2),
    ]


def oh_hb3_senate():
    return [
        _e("5a5", "2026-07-13T23:26:20", "2026-06-11T08:20:32", "Passed", "upper", yes=31, no=2),
        _e("5a5", "2026-07-13T23:26:20", "2026-06-10T22:41:40", "Reported", "upper", yes=6, no=0),
        _e("a66", "2026-10-01T11:13:15", "2026-06-10T08:20:32", "Passed", "upper", yes=31, no=2),
        _e("a66", "2026-10-01T11:13:15", "2026-06-10T07:40:40", "Reported", "upper", yes=6, no=0),
        _e("bea", "2026-10-20T10:22:00", "2026-06-10T07:40:40", "Reported", "upper", yes=6, no=0),
    ]


# ── 2. govbot's older copies ────────────────────────────────────────────────────────

def test_wyoming_hb116_eight_events_from_three_scrapes_are_the_five_votes_it_holds():
    kept = collapse_superseded_govbot_votes(wy_hb116(), by_tally=True)
    assert len(kept) == 5
    # the same-day 45-14-3 and 47-12-3 are two votes (other tallies), and the committee vote only the oldest scrape holds stays
    assert _tallies(kept) == sorted([
        ("lower", "2026-02-11", (("excused", 2), ("no", 21), ("yes", 39))),
        ("lower", "2026-02-13", (("excused", 3), ("no", 14), ("yes", 45))),
        ("lower", "2026-02-13", (("excused", 3), ("no", 12), ("yes", 47))),
        ("lower", "2026-02-18", (("no", 1), ("yes", 8))),
        ("lower", "2026-02-22", (("excused", 1), ("no", 17), ("yes", 44)))])


def test_wyoming_hb144_a_vote_re_worded_in_two_scrapes_is_one_vote():
    kept = collapse_superseded_govbot_votes(wy_hb144(), by_tally=True)
    assert len(kept) == 3
    assert [e["motion_text"] for e in kept if e["start_date"].startswith("2026-02-23")] == \
        ["H Motion to move Bill up in General File Failed by Roll"]


def test_the_wording_rule_alone_leaves_one_wyoming_duplicate_that_the_tally_rule_removes():
    # the per-state rule (same wording, same day) sees the identical copies, not "COW:H Motion ... for Consideration"
    assert len(collapse_superseded_govbot_votes(wy_hb144())) == 4
    assert len(collapse_superseded_govbot_votes(wy_hb144(), by_tally=True)) == 3


def test_ohio_sb293_a_vote_dated_a_day_later_in_a_later_scrape_is_one_vote_and_the_later_date_stays():
    kept = collapse_superseded_govbot_votes(oh_sb293(), by_tally=True)
    assert len(kept) == 5
    concurred = [e for e in kept if e["motion_text"].startswith("Concurred")]
    assert [e["start_date"][:10] for e in concurred] == ["2025-11-21"]
    # the Senate's 23-10 "Passed" two weeks earlier has the same tally and is another vote
    assert ("upper", "2025-11-06", (("no", 10), ("yes", 23))) in _tallies(kept)


def test_ohio_hb3_senate_passage_shifted_by_a_day_and_a_report_listed_in_three_scrapes():
    kept = collapse_superseded_govbot_votes(oh_hb3_senate(), by_tally=True)
    assert _tallies(kept) == [("upper", "2026-06-10", (("no", 0), ("yes", 6))),
                              ("upper", "2026-06-10", (("no", 2), ("yes", 31)))]


def test_the_same_tally_in_one_scrape_is_never_merged():
    # Alaska HB 289: two real same-day, same-tally votes a page apart in ONE scrape
    a = _e("x", D1, "2026-05-11", "(H) AM NO 4 FAILED Y19 N21 #1911", "lower", yes=19, no=21)
    b = _e("x", D1, "2026-05-11", "(H) AM NO 5 FAILED Y19 N21 #1912", "lower", yes=19, no=21)
    assert len(collapse_superseded_govbot_votes([a, b], by_tally=True)) == 2


def test_the_same_tally_two_days_apart_or_in_the_other_chamber_is_another_vote():
    old = _e("a", D1, "2026-05-11", "Passed", "lower", yes=40, no=10)
    two_days = _e("b", D2, "2026-05-13", "Passed", "lower", yes=40, no=10)
    other_chamber = _e("b", D2, "2026-05-11", "Passed", "upper", yes=40, no=10)
    other_tally = _e("b", D2, "2026-05-11", "Passed", "lower", yes=40, no=11)
    for newer in (two_days, other_chamber, other_tally):
        assert len(collapse_superseded_govbot_votes([old, newer], by_tally=True)) == 2, newer


def test_two_real_votes_on_neighbouring_days_with_one_tally_keep_both_through_two_scrapes():
    day1, day2 = "2026-05-11", "2026-05-12"
    events = [_e("a", D1, day1, "Favorable", "upper", yes=8, no=0), _e("a", D1, day2, "Favorable", "upper", yes=8, no=0),
              _e("b", D2, day1, "Favorable", "upper", yes=8, no=0), _e("b", D2, day2, "Favorable", "upper", yes=8, no=0)]
    kept = collapse_superseded_govbot_votes(events, by_tally=True)
    assert sorted(e["start_date"] for e in kept) == [day1, day2]


def test_events_without_a_scrape_batch_are_left_alone_by_the_tally_rule():
    a = _e("", "", "2026-05-11", "Passed", "lower", yes=3, no=1)
    b = _e("", "", "2026-05-11", "Passed again", "lower", yes=3, no=1)
    assert len(collapse_superseded_govbot_votes([a, b], by_tally=True)) == 2


# ── the check: counted for every state, and a vote govbot holds once is still reported ─

def _our(text, date, chamber, **counts):
    return {"start_date": date, "motion_text": text, "organization": {"classification": chamber},
            "counts": _counts(counts), "votes": []}


def _run(state, local_votes, govbot_votes, identifier="HB 144"):
    local = {"identifier": identifier, "session": "2026", "title": "t", "versions": [], "actions": [],
             "sponsorships": [], "votes": local_votes}
    govbot = {identifier: {"identifier": identifier, "title": "t", "latest_action_description": "",
                           "sponsorships": [], "votes": govbot_votes}}

    class Api:
        def identifiers(self, session): return {identifier}
        def bill(self, session, ident): return local
        def shared_date_count(self, session): return lambda *a: 0

    report = Report()
    result = run_govbot_coverage_check(report, None, state, "2026", govbot, api_bills=Api())
    return report, result


def test_wyoming_hb144_through_the_check_is_no_longer_missing_a_vote():
    ours = [_our("Introduced", "2026-02-11T23:57:53", "lower", yes=58, no=2, excused=2),
            _our("Committee", "2026-02-14T02:26:55", "lower", yes=8, no=1),
            _our("Motion", "2026-02-23T15:58:00", "lower", yes=21, no=37, excused=4)]
    report, result = _run("wy", ours, wy_hb144())
    assert not any(s == FAIL for s, _, _ in report.checks), report.checks
    # OPEN-1447 follow-up: copies that are identical rows from different runs go as exact duplicates first
    assert result["exact_duplicate_vote_rows_dropped"] + result["same_tally_vote_copies_dropped"] == 4


def test_new_hampshire_sb655_a_vote_govbot_holds_once_and_we_do_not_is_still_reported():
    # govbot lists the one 24-0 voice vote on SB 655 and on SB 665; we store it on SB 665 only (a real split)
    govbot_vote = _e("5d0", "2026-06-28", "2026-03-26T00:00:00", "Ought to Pass w/Amendment", "upper", yes=24, no=0)
    report, _ = _run("nh", [], [govbot_vote], identifier="SB 655")
    assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks), report.checks
    held = _our("Ought to Pass w/Amendment", "2026-03-26T00:00:00", "upper", yes=24, no=0)
    other = _e("bbc", "2026-09-10", "2026-03-26T00:00:00", "Ought to Pass w/Amendment", "upper", yes=24, no=0)
    report, _ = _run("nh", [held], [other], identifier="SB 665")
    assert not any(s == FAIL for s, _, _ in report.checks)


def test_new_hampshire_one_vote_repeated_five_times_in_five_scrapes_is_one_vote():
    events = [_e(f"b{i}", f"2026-0{i + 1}-01T00:00:00", "2026-03-26T00:00:00", "Ought to Pass", "upper", yes=24, no=0)
              for i in range(5)]
    assert len(collapse_superseded_govbot_votes(events, by_tally=True)) == 1


# ── the limit of the tally rule, shown instead of hidden; and one-to-one pairing ──────────

def test_two_real_votes_on_neighbouring_days_split_over_two_scrapes_are_taken_for_one_and_the_check_says_so(capsys):
    # the case the rule cannot tell apart from a re-dated vote: V1 only in the older scrape, V2 (same chamber, same
    # tally, the next day) only in the newer one, and we hold only V2. The vote is dropped, but the run lists the bill.
    v1 = _e("a", D1, "2026-05-11", "Favorable", "upper", yes=8, no=0)
    v2 = _e("b", D2, "2026-05-12", "Favorable", "upper", yes=8, no=0)
    report, result = _run("xx", [_our("Favorable", "2026-05-12", "upper", yes=8, no=0)], [v1, v2], identifier="SB 9")
    assert result["same_tally_vote_copies_dropped"] == 1
    assert result["bills_with_a_copy_dropped_a_day_off"] == ["SB 9"]
    assert "DAY OFF" in capsys.readouterr().out


def test_every_bill_that_lost_a_day_off_copy_is_listed_not_only_the_first_ten(capsys):
    ids = [f"SB {n}" for n in range(1, 13)]
    govbot = {i: {"identifier": i, "title": "t", "latest_action_description": "", "sponsorships": [], "votes": [
        _e("a", D1, "2026-05-11", "V", "upper", yes=8, no=0), _e("b", D2, "2026-05-12", "V", "upper", yes=8, no=0)]}
        for i in ids}
    local = lambda i: {"identifier": i, "session": "2026", "title": "t", "versions": [], "actions": [], "sponsorships": [],
                       "votes": [_our("V", "2026-05-12", "upper", yes=8, no=0)]}

    class Api:
        def identifiers(self, session): return set(ids)
        def bill(self, session, ident): return local(ident)
        def shared_date_count(self, session): return lambda *a: 0

    result = run_govbot_coverage_check(Report(), None, "xx", "2026", govbot, api_bills=Api())
    out = capsys.readouterr().out
    assert sorted(result["bills_with_a_copy_dropped_a_day_off"]) == sorted(ids)
    assert all(i in out.split("DAY OFF")[1] for i in ids)


def test_a_copy_dated_the_same_day_is_not_listed_for_the_day_off_audit():
    a = _e("a", D1, "2026-05-11", "Passed", "lower", yes=3, no=1)
    b = _e("b", D2, "2026-05-11", "Passed (re-worded)", "lower", yes=3, no=1)
    report, result = _run("xx", [_our("Passed", "2026-05-11", "lower", yes=3, no=1)], [a, b], identifier="SB 9")
    assert result["same_tally_vote_copies_dropped"] == 1 and result["bills_with_a_copy_dropped_a_day_off"] == []


def test_date_snapping_is_one_to_one_and_a_second_look_alike_is_still_unmatched():
    local = [_our("P", "2026-05-11", "lower", yes=9, no=1)]
    live = [_our("P", "2026-05-12", "lower", yes=9, no=1), _our("P again", "2026-05-12", "lower", yes=9, no=1)]
    snapped = qc._snap_live_vote_dates(local, live)
    assert [v["start_date"] for v in snapped] == ["2026-05-11", "2026-05-12"]
    report = Report()
    compare_bills(report, _bill(local), _bill(live), "XX B 2")
    assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks)


def test_leftover_votes_with_one_tally_pair_one_to_one_and_the_extra_one_is_reported():
    local = [_our("A", "2026-05-11", "lower", yes=9, no=1)]
    live = [_our("B", "2026-05-11", "lower", yes=9, no=1), _our("C", "2026-05-11", "lower", yes=9, no=1)]
    pairs, rest_local, rest_live = qc._pair_votes_by_tally(local, live)
    assert len(pairs) == 1 and rest_local == [] and len(rest_live) == 1


# ── 1. a zero count is no count; the one-day window; pairing on the tally ───────────────

def _bill(votes, sponsorships=()):
    return {"identifier": "HB 30", "title": "t", "latest_action_description": "x", "votes": votes,
            "sponsorships": list(sponsorships)}


def test_a_tally_that_differs_only_by_an_other_of_zero_matches():
    report = Report()
    compare_bills(report, _bill([_our("P", "2026-02-09", "lower", yes=60, no=30, **{"not voting": 2})]),
                  _bill([_our("P", "2026-02-09", "lower", yes=60, no=30, **{"not voting": 2}, other=0)]), "VA HB 30")
    assert not any(s in (WARN, FAIL) for s, _, _ in report.checks), report.checks


def test_a_tally_with_a_real_difference_in_other_yes_no_or_not_voting_still_warns():
    base = dict(yes=60, no=30, **{"not voting": 2})
    for changed in ({"other": 1}, {"yes": 61}, {"no": 29}, {"not voting": 3}):
        report = Report()
        compare_bills(report, _bill([_our("P", "2026-02-09", "lower", **base)]),
                      _bill([_our("P", "2026-02-09", "lower", **{**base, **changed})]), "VA HB 30")
        assert any(s == WARN and "vote tally differs" in l for s, l, _ in report.checks), changed


def test_a_vote_dated_one_day_off_with_the_same_tally_is_compared_not_unmatched():
    report = Report()
    compare_bills(report, _bill([_our("Passed", "2026-06-10T08:20:32", "upper", yes=31, no=2)]),
                  _bill([_our("Passed", "2026-06-11T08:20:32", "upper", yes=31, no=2)]), "OH HB 3")
    assert not any(s in (WARN, FAIL) for s, _, _ in report.checks), report.checks
    assert any(s == PASS and "vote tally matches" in l for s, l, _ in report.checks)


def test_a_vote_two_days_off_or_with_another_tally_is_still_unmatched():
    for date, counts in (("2026-06-12", dict(yes=31, no=2)), ("2026-06-11", dict(yes=30, no=3))):
        report = Report()
        compare_bills(report, _bill([_our("Passed", "2026-06-10", "upper", yes=31, no=2)]),
                      _bill([_our("Passed", date, "upper", **counts)]), "OH HB 3")
        assert any(s == WARN and "no shared vote date+chamber" in l for s, l, _ in report.checks), (date, counts)


def test_same_day_votes_whose_wording_differs_are_paired_by_tally_not_by_position():
    local = [_our("Reported", "2026-02-13", "lower", yes=8, no=1), _our("Passed", "2026-02-13", "lower", yes=47, no=12)]
    live = [_our("Passed by Roll Call", "2026-02-13", "lower", yes=47, no=12),
            _our("Recommend Do Pass", "2026-02-13", "lower", yes=8, no=1)]
    report = Report()
    compare_bills(report, _bill(local), _bill(live), "WY HB 116")
    assert not any(s in (WARN, FAIL) for s, _, _ in report.checks), report.checks


# ── 3. sponsors: only the kinds govbot lists ───────────────────────────────────────

def _sp(kind):
    return {"name": "x", "classification": kind, "primary": kind == "primary", "entity_type": "person"}


def test_wisconsin_govbot_lists_only_primaries_so_our_cosponsors_are_not_compared():
    report = Report()
    compare_bills(report, _bill([], [_sp("primary")] + [_sp("cosponsor")] * 4), _bill([], [_sp("primary")]), "WI AB 1")
    assert not any(s in (WARN, FAIL) for s, _, _ in report.checks), report.checks
    assert any("4 of ours not compared" in (d + l) for s, l, d in report.checks)


def test_a_real_sponsor_gap_in_a_kind_govbot_lists_is_still_reported():
    report = Report()
    compare_bills(report, _bill([], [_sp("primary")] + [_sp("cosponsor")] * 6),
                  _bill([], [_sp("primary"), _sp("cosponsor")]), "NY A 1")
    assert any(s == FAIL and "sponsorship count mismatch" in l for s, l, _ in report.checks)
    report = Report()
    compare_bills(report, _bill([], [_sp("primary")]), _bill([], [_sp("primary")] * 4), "NY A 2")
    assert any(s == FAIL and "sponsorship count mismatch" in l for s, l, _ in report.checks)


def test_sponsors_with_no_kind_on_either_side_are_compared_as_before():
    report = Report()
    compare_bills(report, _bill([], [{"name": "a"}, {"name": "b"}]), _bill([], [{"name": "a"}]), "XX B 1")
    assert any(s == WARN and "sponsorship count off by 1" in l for s, l, _ in report.checks)


# ── 4. no silent public-API fallback ───────────────────────────────────────────────

def test_virginia_2026_that_govbot_does_not_hold_fails_and_does_not_read_the_public_api(tmp_path):
    (tmp_path / "country:us" / "state:va" / "sessions" / "2026S1" / "bills").mkdir(parents=True)  # no "2026"
    report = Report()
    with patch("quality_check._ensure_govbot_repo", return_value=(True, str(tmp_path), "synced main @ abc1234")), \
         patch("quality_check.run_coverage_check") as live:
        result = run_coverage_check_with_fallback(report, MagicMock(), "va", "2026", api_key="key")
    live.assert_not_called()
    assert result["source"] == "none" and "2026" in result["source_fallback_reason"]
    assert any(s == FAIL and "coverage check did not run (govbot)" in l for s, l, _ in report.checks)


def test_a_jurisdiction_with_no_govbot_repo_also_stops_without_the_flag_and_falls_back_with_it():
    for flag, expected in ((False, "none"), (True, "live_api_fallback")):
        report = Report()
        with patch("quality_check._ensure_govbot_repo", return_value=(False, None, "repository not found")), \
             patch("quality_check.run_coverage_check", return_value={"live": 0, "local": 0}) as live:
            result = run_coverage_check_with_fallback(report, MagicMock(), "xx", "2026", api_key="key",
                                                      live_api_fallback=flag)
        assert result["source"] == expected
        assert live.called is flag


def test_the_cli_flag_is_off_by_default():
    import inspect
    assert inspect.signature(qc.run_coverage_check_with_fallback).parameters["live_api_fallback"].default is False
