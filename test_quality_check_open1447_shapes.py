"""
OPEN-1447, third follow-up: three more false failures of quality_check.py found by the re-run after PR #787
(New Hampshire, Tennessee, US; 2026-12-16). Every case is a bill, chamber, date, tally and govbot run copied from govbot's
own files on the Mac (counts only; no voter and no person is carried):

  1. New Hampshire (132 bills): govbot re-publishes one vote with a different `other` (absent / excused) count (HB 104:
     54, then 52; same yes and no, same day). `other` does not identify a vote when the yes/no pair is real and equal;
  2. Tennessee (1,270 bills): 0-0 "Placed on Calendar" lines with no roll call and no voters are not votes (Virginia's
     rule, OPEN-1375, now also for Tennessee);
  3. US Senate (7 bills): govbot's 2026-11-27 re-scrape wrote a second copy of each Senate vote with its clock time exactly
     12 hours later, a different calendar day when it crosses midnight UTC.
Not changed: New Hampshire SB 655 (a vote govbot holds once), Michigan SB 512 (yes 33 against 37: another vote),
a changed yes or no, an `other` change with no real yes/no pair.
"""

from quality_check import (
    FAIL, WARN, Report, collapse_superseded_govbot_votes, collapse_twelve_hour_govbot_copies,
    drop_govbot_placeholder_votes, run_govbot_coverage_check,
)


def _counts(c):
    return [{"option": k, "value": v} for k, v in c.items()]


def _e(batch, first_seen, date, text, chamber, **counts):
    return {"_batch": batch, "_first_seen": first_seen, "start_date": date, "motion_text": text,
            "organization": {"classification": chamber}, "counts": _counts(counts), "votes": []}


def _our(text, date, chamber, **counts):
    return {"start_date": date, "motion_text": text, "organization": {"classification": chamber},
            "counts": _counts(counts), "votes": []}


def _run(state, local_votes, govbot_votes, identifier="HB 1"):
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


def _statuses(report):
    return [s for s, _, _ in report.checks]


# ── 1. New Hampshire: a changed `other` count is the same vote ─────────────────────────

NH_DAY = "2026-01-08T15:37:59-05:00"


def nh_hb104():
    """govbot's seven copies of the ITL vote on HB 104 (real batches and first-seen times): other 54, 54, then 52 five times."""
    runs = [("69d80d24", "2026-01-09T08:23:09", 54), ("f9d01d7c", "2026-01-31T08:22:34", 54),
            ("b6e4eb34", "2026-07-25T06:44:55", 52), ("a8db9e84", "2026-08-03T07:49:24", 52),
            ("8e7b172e", "2026-08-04T06:50:18", 52), ("4dee3a94", "2026-08-06T06:53:17", 52),
            ("4feca23a", "2026-08-27T15:32:37", 52)]
    return [_e(b, t, NH_DAY, "ITL", "lower", yes=159, no=182, other=o) for b, t, o in runs]


def test_new_hampshire_hb104_seven_copies_with_other_54_then_52_are_one_vote_and_the_newest_stays():
    kept = collapse_superseded_govbot_votes(nh_hb104(), by_tally=True)
    assert len(kept) == 1
    assert kept[0]["_batch"] == "4feca23a"


def test_new_hampshire_hb104_through_the_check_is_no_longer_missing_a_vote():
    ours = [_our("ITL", NH_DAY, "lower", yes=159, no=182, other=52)]
    report, result = _run("nh", ours, nh_hb104(), identifier="HB 104")
    assert FAIL not in _statuses(report), report.checks
    # the five identical 52-copies go as exact duplicates, the 54 pair is the one the new rule collapses
    assert result["exact_duplicate_vote_rows_dropped"] + result["same_tally_vote_copies_dropped"] == 6
    assert result["same_tally_vote_copies_dropped"] == 1


def test_a_changed_other_count_with_the_same_yes_and_no_is_one_vote():
    old = _e("a", "2026-07-14", "2026-03-01", "Passed", "upper", yes=20, no=10, other=3)
    for other in (2, 4, 0):
        new = _e("b", "2026-11-27", "2026-03-01", "Passed", "upper", yes=20, no=10, other=other)
        assert collapse_superseded_govbot_votes([old, new], by_tally=True) == [new], other


def test_michigan_sb512_senate_yes_33_against_37_is_another_vote_and_both_stay():
    # the real SB 512 Senate history (2025-12-02): the 07-22 scrape holds yes 33, the 07-14 and 11-27 scrapes yes 37
    events = [_e("5b118dc4", "2026-07-14", "2025-12-02", "S 37 NAYS 0", "upper", yes=37),
              _e("503ce18e", "2026-07-22", "2025-12-02", "S 37 NAYS 0", "upper", yes=33),
              _e("b6932710", "2026-11-27", "2025-12-02", "S 37 NAYS 0", "upper", yes=37)]
    kept = collapse_superseded_govbot_votes(events, by_tally=True)
    assert sorted(c["value"] for e in kept for c in e["counts"]) == [33, 37]


def test_a_changed_other_is_not_a_same_vote_when_there_is_no_yes_and_no_pair_or_a_changed_excused_or_present():
    voice_old = _e("a", "2026-07-14", "2026-03-01", "Voice", "upper", other=5)
    voice_new = _e("b", "2026-11-27", "2026-03-01", "Voice", "upper", other=6)
    assert len(collapse_superseded_govbot_votes([voice_old, voice_new], by_tally=True)) == 2
    old = _e("a", "2026-07-14", "2026-03-01", "Passed", "upper", yes=20, no=10, excused=2)
    changed_excused = _e("b", "2026-11-27", "2026-03-01", "Passed", "upper", yes=20, no=10, excused=3)
    assert len(collapse_superseded_govbot_votes([old, changed_excused], by_tally=True)) == 2
    present = _e("b", "2026-11-27", "2026-03-01", "Passed", "upper", yes=20, no=10, excused=2, present=1)
    assert len(collapse_superseded_govbot_votes([old, present], by_tally=True)) == 2


def test_new_hampshire_sb655_a_vote_govbot_holds_once_and_we_do_not_is_still_reported_after_the_other_rule():
    govbot_vote = _e("5d0", "2026-06-28", "2026-03-26T00:00:00", "Ought to Pass w/Amendment", "upper", yes=24, no=0)
    report, _ = _run("nh", [], [govbot_vote], identifier="SB 655")
    assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks), report.checks


# ── 2. Tennessee: 0-0 calendar lines with no voters are not votes ──────────────────────

TN_LINE = "HOUSE CALENDAR & RULES COMMITTEE: H. Placed on Regular Calendar for 4/7/2026"


def tn_calendar_line(batch="9ab", date="2026-03-31"):
    return _e(batch, "2026-04-02", date, TN_LINE, "lower", yes=0, no=0, other=0)


def test_tennessee_a_zero_zero_calendar_line_is_not_counted_as_a_vote_and_the_run_says_how_many(capsys):
    report, result = _run("tn", [], [tn_calendar_line()], identifier="HB 1")
    assert FAIL not in _statuses(report), report.checks
    assert result["placeholder_votes_dropped"] == 1
    assert "left out 1 govbot placeholder vote events" in capsys.readouterr().out


def test_the_same_zero_zero_line_in_another_state_is_still_reported():
    # only the states measured to hold no such events of ours are listed: Arizona's 0-0 events are real recorded votes
    report, result = _run("az", [], [tn_calendar_line()], identifier="HB 1")
    assert any(s == FAIL and "MISSING votes" in l for s, l, _ in report.checks), report.checks
    assert result["placeholder_votes_dropped"] == 0


def test_tennessee_a_real_vote_next_to_the_calendar_line_is_kept_and_compared():
    real = _e("9ab", "2026-04-02", "2026-04-07", "Passed", "lower", yes=95, no=0)
    kept, dropped = drop_govbot_placeholder_votes([tn_calendar_line(), real])
    assert (kept, dropped) == ([real], 1)
    report, _ = _run("tn", [], [tn_calendar_line(), real], identifier="HB 2")
    assert any(s == FAIL and "MISSING votes" in l for s, l, _ in report.checks), report.checks


def test_tennessee_the_calendar_event_we_store_reads_as_more_votes_not_a_failure():
    # the replica holds 50 such events (41 calendar lines): govbot's twin is left out, so the bill reads "local has MORE votes"
    real = _e("9ab", "2026-04-02", "2026-04-07", "Passed", "lower", yes=95, no=0)
    ours = [_our(TN_LINE, "2026-03-31", "lower", yes=0, no=0), _our("Passed", "2026-04-07", "lower", yes=95, no=0)]
    report, _ = _run("tn", ours, [tn_calendar_line(), real], identifier="HB 3")
    assert FAIL not in _statuses(report), report.checks
    assert any(s == WARN and "local has MORE votes" in l for s, l, _ in report.checks), report.checks


# ── 3. US Senate: a second copy re-stamped exactly 12 hours later ──────────────────────

RUN1, RUN2 = "2025-11-27", "2026-11-27"


def us_hr5371():
    """The real HR 5371 Senate 60-40 votes of 2025-11-09 / 11-10: our time is govbot's first copy; the second copy is
    +12 h, on the next calendar day when it crosses midnight UTC (three of the six do; one pair stays on 11-10)."""
    t = dict(yes=60, no=40, absent=0)
    return [
        _e("a", RUN1, "2025-11-09T13:27:00+00:00", "On Cloture on the Motion to Proceed H.R. 5371", "upper", **t),
        _e("b", RUN2, "2025-11-10T01:27:00+00:00", "On Cloture on the Motion to Proceed H.R. 5371", "upper", **t),
        _e("a", RUN1, "2025-11-10T10:41:00+00:00", "On the Motion to Proceed H.R. 5371", "upper", **t),
        _e("b", RUN2, "2025-11-10T22:41:00+00:00", "On the Motion to Proceed H.R. 5371", "upper", **t),
        _e("a", RUN1, "2025-11-10T13:43:00+00:00", "On the Cloture Motion H.R. 5371", "upper", **t),
        _e("b", RUN2, "2025-11-11T01:43:00+00:00", "On the Cloture Motion H.R. 5371", "upper", **t),
        _e("a", RUN1, "2025-11-10T13:58:00+00:00", "On Passage of the Bill H.R. 5371", "upper", **t),
        _e("b", RUN2, "2025-11-11T01:58:00+00:00", "On Passage of the Bill H.R. 5371", "upper", **t),
    ]


def test_us_hr5371_the_copies_re_stamped_twelve_hours_later_same_day_or_across_midnight_are_dropped_the_earlier_row_stays():
    log = []
    kept = collapse_twelve_hour_govbot_copies(us_hr5371(), dropped_log=log)
    assert sorted(e["start_date"] for e in kept) == [
        "2025-11-09T13:27:00+00:00", "2025-11-10T10:41:00+00:00", "2025-11-10T13:43:00+00:00", "2025-11-10T13:58:00+00:00"]
    assert len(log) == 4 and all(k["start_date"] < d["start_date"] for k, d in log)


def test_us_s2806_and_s2296_the_re_stamped_copies_go_whether_they_stay_on_the_day_or_cross_midnight():
    t = dict(yes=37, no=61, absent=2)
    s2806 = [_e("a", RUN1, "2025-09-29T12:54:00+00:00", "On Cloture on the Motion to Proceed S. 2806", "upper", **t),
             _e("b", RUN2, "2025-09-30T00:54:00+00:00", "On Cloture on the Motion to Proceed S. 2806", "upper", **t)]
    assert [e["start_date"] for e in collapse_twelve_hour_govbot_copies(s2806)] == ["2025-09-29T12:54:00+00:00"]
    u = dict(yes=84, no=14, absent=2)
    p = dict(yes=77, no=20, absent=3)
    s2296 = [_e("a", RUN1, "2025-09-02T09:27:00+00:00", "On Cloture on the Motion to Proceed S. 2296", "upper", **u),
             _e("b", RUN2, "2025-09-02T21:27:00+00:00", "On Cloture on the Motion to Proceed S. 2296", "upper", **u),
             _e("a", RUN1, "2025-10-09T12:59:00+00:00", "On Passage of the Bill S. 2296", "upper", **p),
             _e("b", RUN2, "2025-10-10T00:59:00+00:00", "On Passage of the Bill S. 2296", "upper", **p)]
    kept = collapse_twelve_hour_govbot_copies(s2296)
    assert sorted(e["start_date"] for e in kept) == ["2025-09-02T09:27:00+00:00", "2025-10-09T12:59:00+00:00"]


def test_the_twelve_hour_rule_needs_the_same_chamber_wording_tally_and_exact_twelve_hours():
    base = _e("a", RUN1, "2025-11-09T13:27:00+00:00", "On Passage of the Bill", "upper", yes=60, no=40)
    near = dict(base, _batch="b", start_date="2025-11-10T01:27:00+00:00")
    assert len(collapse_twelve_hour_govbot_copies([base, near])) == 1
    same_day = {**base, "_batch": "b", "start_date": "2025-11-09T01:27:00+00:00"}   # 12 h EARLIER, same day: the earlier row is the copy's twin
    assert [e["start_date"] for e in collapse_twelve_hour_govbot_copies([base, same_day])] == ["2025-11-09T01:27:00+00:00"]
    for label, other in {
        "another chamber": {**near, "organization": {"classification": "lower"}},
        "another tally": {**near, "counts": _counts(dict(yes=60, no=41))},
        "another wording": {**near, "motion_text": "On the Motion to Proceed"},
        "twelve hours and five minutes": {**near, "start_date": "2025-11-10T01:32:00+00:00"},
        "eleven hours": {**near, "start_date": "2025-11-10T00:27:00+00:00"},
        "thirty-six hours": {**near, "start_date": "2025-11-11T01:27:00+00:00"},
        "no clock": {**near, "start_date": "2025-11-10"},
    }.items():
        assert len(collapse_twelve_hour_govbot_copies([base, other])) == 2, label
    empty_tally = _e("a", RUN1, "2025-11-09T13:27:00+00:00", "Voice", "upper")
    assert len(collapse_twelve_hour_govbot_copies([empty_tally, dict(empty_tally, start_date="2025-11-10T01:27:00+00:00")])) == 2


def test_us_hr5371_through_the_check_is_no_longer_missing_the_re_stamped_copies(capsys):
    ours = [_our("On Cloture on the Motion to Proceed H.R. 5371", "2025-11-09T13:27:00+00:00", "upper", yes=60, no=40, absent=0),
            _our("On the Motion to Proceed H.R. 5371", "2025-11-10T10:41:00+00:00", "upper", yes=60, no=40, absent=0)]
    report, result = _run("us", ours, us_hr5371()[:4], identifier="HR 5371")
    assert FAIL not in _statuses(report), report.checks
    assert result["twelve_hour_vote_copies_dropped"] == 2   # the next-day copy and the same-day copy
    assert "re-stamped exactly 12 hours later" in capsys.readouterr().out


# ── pm-review round 1: Michigan SB 616, the clock basis, and the tally order ───────────

def test_michigan_sb616_house_100_4_against_102_6_stays_two_votes_after_the_other_rule():
    # real SB 616 House roll call #294 (2026-07-03): the 07-22 scrape holds 100-4, the others 102-6 (later with not-voting added)
    roll = "passed; given immediate effect Roll Call #294"
    events = [_e("223700e3", "2026-07-14", "2026-07-03", roll, "lower", yes=102, no=6, other=0),
              _e("503ce18e", "2026-07-22", "2026-07-03", roll, "lower", yes=100, no=4, other=0),
              _e("ffb589dd", "2026-08-25", "2026-07-03", roll, "lower", yes=102, no=6, other=0),
              _e("a5d8bc7f", "2026-11-27", "2026-07-03", roll, "lower", yes=102, no=6, other=0, excused=0, **{"not voting": 2})]
    kept = collapse_superseded_govbot_votes(events, by_tally=True)
    assert sorted((c["option"], c["value"]) for e in kept for c in e["counts"] if c["option"] == "yes") == [("yes", 100), ("yes", 102)]


def test_the_twelve_hour_rule_reads_z_and_offset_times_and_leaves_one_naive_one_aware_pair_alone():
    t = dict(yes=60, no=40)
    z = [_e("a", RUN1, "2025-11-09T13:27:00Z", "Passage", "upper", **t), _e("b", RUN2, "2025-11-10T01:27:00Z", "Passage", "upper", **t)]
    assert len(collapse_twelve_hour_govbot_copies(z)) == 1
    off = [_e("a", RUN1, "2026-03-01T20:00:00-05:00", "Passage", "upper", **t),
           _e("b", RUN2, "2026-03-02T08:00:00-05:00", "Passage", "upper", **t)]
    assert len(collapse_twelve_hour_govbot_copies(off)) == 1
    naive = [_e("a", RUN1, "2025-11-09T13:27:00", "Passage", "upper", **t), _e("b", RUN2, "2025-11-10T01:27:00+00:00", "Passage", "upper", **t)]
    assert len(collapse_twelve_hour_govbot_copies(naive)) == 2
    both_naive = [_e("a", RUN1, "2025-11-09T13:27:00", "Passage", "upper", **t), _e("b", RUN2, "2025-11-10T01:27:00", "Passage", "upper", **t)]
    assert len(collapse_twelve_hour_govbot_copies(both_naive)) == 1


def test_the_twelve_hour_rule_groups_a_tally_whatever_order_its_counts_arrive_in():
    a = _e("a", RUN1, "2025-11-09T13:27:00+00:00", "Passage", "upper", yes=60, no=40)
    b = dict(_e("b", RUN2, "2025-11-10T01:27:00+00:00", "Passage", "upper", yes=60, no=40), counts=_counts({"no": 40, "yes": 60}))
    assert len(collapse_twelve_hour_govbot_copies([a, b])) == 1


# ── pm-review round 2: every affected bill is listed, and the 12 h rule is on absolute time ───

def test_the_twelve_hour_run_lists_every_affected_bill_not_the_first_twenty(capsys):
    base = dict(yes=60, no=40)
    govbot = {}
    for i in range(23):
        ident = f"HR {i + 1}"
        govbot[ident] = {"identifier": ident, "title": "t", "latest_action_description": "", "sponsorships": [],
                         "votes": [_e("a", RUN1, "2025-11-09T13:27:00+00:00", "Passage", "upper", **base),
                                   _e("b", RUN2, "2025-11-10T01:27:00+00:00", "Passage", "upper", **base)]}

    class Api:
        def identifiers(self, session): return set(govbot)
        def bill(self, session, ident):
            return {"identifier": ident, "session": "2026", "title": "t", "versions": [], "actions": [], "sponsorships": [],
                    "votes": [_our("Passage", "2025-11-09T13:27:00+00:00", "upper", **base)]}
        def shared_date_count(self, session): return lambda *a: 0

    result = run_govbot_coverage_check(Report(), None, "us", "2026", govbot, api_bills=Api())
    out = capsys.readouterr().out
    assert result["twelve_hour_vote_copies_dropped"] == 23
    assert all(f"HR {i + 1}" in out.split("on 23 bills:")[1] for i in range(23)), out


def test_the_twelve_hour_rule_is_on_absolute_time_whatever_the_written_dates_are():
    t = dict(yes=60, no=40)
    # 2026-03-01 23:00 at -12:00 is 11:00 UTC on 03-02; 2026-03-03 13:00 at +14:00 is 23:00 UTC on 03-02: 12 h apart, dates two days apart as written
    a = _e("a", RUN1, "2026-03-01T23:00:00-12:00", "Passage", "upper", **t)
    b = _e("b", RUN2, "2026-03-03T13:00:00+14:00", "Passage", "upper", **t)
    assert collapse_twelve_hour_govbot_copies([a, b]) == [a]
    c = _e("b", RUN2, "2026-03-03T13:30:00+14:00", "Passage", "upper", **t)      # 12 h 30 min: not a copy
    assert len(collapse_twelve_hour_govbot_copies([a, c])) == 2
