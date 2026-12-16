"""
OPEN-1340: Alaska's govbot vote_event_logs.jsonl keeps superseded copies of votes the legislature
edited, and quality_check.py's Tier 2 counted them as votes our ETL "is missing".

Every event below is a real Alaska 34 event (text, tally, page, scrape batch). Each rule has a test
that a wrong implementation fails: the copy kinds that must collapse (wording, journal page, date),
and the lookalikes that must NOT (same scrape, other amendment, other motion, other state).
"""

import json
import os

import quality_check as qc
from quality_check import (
    Report, FAIL, PASS, collapse_superseded_govbot_votes, run_govbot_coverage_check,
    _load_govbot_vote_events,
)

OLD, NEW = "2026-07-13T20:49:49-05:00", "2026-08-09T08:46:24+00:00"


def _ev(text, y, n, other=0, date="2026-05-11", chamber="lower", batch="batch-old", first_seen=OLD):
    counts = [{"option": "yes", "value": y}, {"option": "no", "value": n}, {"option": "other", "value": other}]
    return {"_batch": batch, "_first_seen": first_seen, "start_date": date, "motion_text": text,
            "organization": {"classification": chamber}, "counts": counts, "votes": []}


def _new(text, y, n, other=0, **kw):
    return _ev(text, y, n, other, batch="batch-new", first_seen=NEW, **kw)


def _texts(events):
    return sorted(e["motion_text"] for e in events)


# ── what collapses ──────────────────────────────────────────────────────────────

def test_a_reworded_republished_vote_is_one_vote_and_the_newer_wording_stays():
    # SB 63: "FOR" became "TO" and back
    events = [_ev("(H) RETURN TO SECOND TO FISCAL NOTE FAILED Y16 N24 #2497", 16, 24),
              _new("(H) RETURN TO SECOND FOR FISCAL NOTE FAILED Y16 N24 #2497", 16, 24),
              _ev("(H) PASSED Y37 N3 #2497", 37, 3)]
    assert _texts(collapse_superseded_govbot_votes(events)) == [
        "(H) PASSED Y37 N3 #2497", "(H) RETURN TO SECOND FOR FISCAL NOTE FAILED Y16 N24 #2497"]


def test_the_wording_variants_seen_in_alaska_all_collapse():
    pairs = [("(H) RESCIND ACTION (ADOPTED) RES CS PASSED Y21 N19 #1197",
              "(H) RESCIND ACTION (ADOPTING)RES CS PASSED Y21 N19 #1197", 21, 19),
             ("(H) CC RPT ADOPTED Y33 N7  CCS HB 55 #1354", "(H) CC REPORT ADOPTED Y33 N7  CCS HB 55 #1354", 33, 7),
             ("(H) RESCIND ACTION (FAILED) AM 10 FAILED Y20 N20 #730",
              "(H) RESCIND ACTION (FAILING)AM 10 FAILED Y20 N20 #730", 20, 20),
             ("(H) AMEND TO DEADLINE FOR ALL AMS TO 4:30 P.M. TODAY FAILED Y19 N21 #2659",
              "(H) AMEND DEADLINE FOR ALL AMS TO 4:30 P.M. TODAY FAILED Y19 N21 #2659", 19, 21),
             ("(S) RESCIND ACTION AM 4 VOTE Y10 N10 #2394", "(S) RESCIND ACTION AM 4 FAILED Y10 N10 #2394", 10, 10)]
    for old, new, y, n in pairs:
        assert len(collapse_superseded_govbot_votes([_ev(old, y, n), _new(new, y, n)])) == 1, old


def test_a_republished_vote_with_the_journal_page_shifted_is_one_vote_whatever_the_shift():
    # HB 25 (+1), SB 200 (+2), HB 302 (+7): the stale copy's page is not a usable signal
    for shift in (1, 2, 7):
        events = [_ev("(H) AM NO 4 FAILED Y14 N25 E1 # 2179", 14, 25, 1),
                  _new(f"(H) AM NO 4 FAILED Y14 N25 E1 # {2179 + shift}", 14, 25, 1)]
        kept = collapse_superseded_govbot_votes(events)
        assert len(kept) == 1 and kept[0]["_batch"] == "batch-new"


def test_a_republished_vote_dated_wrongly_keeps_the_older_copy_with_the_right_date():
    # HB 193 AM NO 8: 2026-05-16 on the legislature's page, 2026-07-22 in the later scrape
    text = "(H) AM NO 8 FAILED Y17 N22 A1 # 2660"
    kept = collapse_superseded_govbot_votes([_ev(text, 17, 22, 1, date="2026-05-16"),
                                             _new(text, 17, 22, 1, date="2026-07-22")])
    assert [e["start_date"] for e in kept] == ["2026-05-16"]


def test_a_vote_kept_through_three_scrapes_collapses_to_one_event():
    mid = lambda text, y, n: _ev(text, y, n, batch="batch-mid", first_seen="2026-07-25T00:00:00+00:00")
    events = [_ev("(H) CC RPT ADOPTED Y33 N7  CCS HB 55 #1354", 33, 7),
              mid("(H) CC REPORT ADOPTED Y33 N7  CCS HB 55 #1354", 33, 7),
              _new("(H) CC REPORT ADOPTED Y33 N7  CCS HB 55 #1355", 33, 7)]
    for order in (events, events[::-1]):
        kept = collapse_superseded_govbot_votes(list(order))
        assert len(kept) == 1 and kept[0]["_batch"] == "batch-new"


# ── what must NOT collapse ──────────────────────────────────────────────────────

def test_two_votes_of_one_scrape_are_never_merged_even_when_identical_one_page_apart():
    # HB 289 #1911 / #1912: both on the legislature's page, same scrape, same text and tally
    events = [_ev("(S) CBRF SECTION(S) ADP VOTE Y20 N- #1911", 20, 0, date="2026-03-11", chamber="upper"),
              _ev("(S) CBRF SECTION(S) ADP VOTE Y20 N- #1912", 20, 0, date="2026-03-11", chamber="upper")]
    assert len(collapse_superseded_govbot_votes(events)) == 2


def test_a_later_scrape_with_another_amendment_number_is_a_different_vote():
    events = [_ev("(H) AM NO 4 FAILED Y19 N21 # 2100", 19, 21), _new("(H) AM NO 5 FAILED Y19 N21 # 2100", 19, 21)]
    assert len(collapse_superseded_govbot_votes(events)) == 2


def test_a_later_scrape_with_a_different_motion_and_the_same_tally_is_a_different_vote():
    # HB 289 2026-02-23: "PASSED" and "CBRF SECTION(S) FAILED" both Y24 N16, pages 1697 / 1698
    events = [_ev("(H) PASSED Y24 N16 #1697", 24, 16), _new("(H) CBRF SECTION(S) FAILED Y24 N16 #1698", 24, 16)]
    assert len(collapse_superseded_govbot_votes(events)) == 2


def test_the_other_chamber_or_another_tally_or_another_day_is_a_different_vote():
    base = "(H) PASSED Y24 N16 #1697"
    assert len(collapse_superseded_govbot_votes([_ev(base, 24, 16), _new(base, 24, 16, chamber="upper")])) == 2
    # same words, but the roll call counted differently (the tally is the vote itself)
    assert len(collapse_superseded_govbot_votes([_ev(base, 24, 16), _new(base, 25, 15)])) == 2
    # same wording, other day, other text (a page-less different motion): not a twin
    assert len(collapse_superseded_govbot_votes(
        [_ev("(H) PASSED Y24 N16 #1697", 24, 16), _new("(H) PASSED Y24 N16 # 1750", 24, 16, date="2026-03-02")])) == 2


def test_one_older_copy_is_used_by_one_newer_copy_only():
    text = "(H) PASSED Y37 N3 #2497"
    # two later copies identical to one older vote: one is its twin, the other is a vote of its own
    events = [_ev(text, 37, 3), _new(text, 37, 3), _new(text, 37, 3)]
    assert len(collapse_superseded_govbot_votes(events)) == 2
    # the same when the twin's date moved, so the older copy is the one kept
    moved = [_ev(text, 37, 3, date="2026-05-11"), _new(text, 37, 3, date="2026-07-22"),
             _new(text, 37, 3, date="2026-07-22")]
    assert len(collapse_superseded_govbot_votes(moved)) == 2


def test_events_without_batch_information_are_returned_unchanged():
    events = [_ev("(H) PASSED Y37 N3 #2497", 37, 3, batch="", first_seen=""),
              _ev("(H) PASSED Y37 N3 #2497", 37, 3, batch="", first_seen="")]
    assert collapse_superseded_govbot_votes(events) == events


# ── reading the batch from govbot's file ────────────────────────────────────────

def test_the_loader_carries_the_scrape_batch_and_first_seen(tmp_path):
    bill_dir = tmp_path / "HB25"
    os.makedirs(bill_dir)
    ve = {"motion_text": "(H) PASSED Y1 N0 #1", "start_date": "2026-04-14", "bill": "d68733a0",
          "organization": '~{"classification": "lower"}', "counts": [], "votes": []}
    (bill_dir / "vote_event_logs.jsonl").write_text(json.dumps({"first_seen": OLD, "vote_event": ve}) + "\n")
    [event] = _load_govbot_vote_events(str(bill_dir))
    assert (event["_batch"], event["_first_seen"]) == ("d68733a0", OLD)


# ── the check: Alaska stops counting them, nobody else does ─────────────────────

def _our_vote(text, y, n, date="2026-05-11", chamber="lower"):
    return {"start_date": date, "motion_text": text, "organization": {"classification": chamber},
            "counts": [{"option": "yes", "value": y}, {"option": "no", "value": n}], "votes": []}


def _run(monkeypatch, state):
    local = {"identifier": "SB 63", "session": "34", "title": "t", "versions": [], "actions": [],
             "sponsorships": [],
             "votes": [_our_vote("(H) RETURN TO SECOND FOR FISCAL NOTE FAILED Y16 N24 #2497", 16, 24)]}
    govbot = {"SB 63": {"identifier": "SB 63", "title": "t", "latest_action_description": "", "sponsorships": [],
                        "votes": [_ev("(H) RETURN TO SECOND TO FISCAL NOTE FAILED Y16 N24 #2497", 16, 24),
                                  _new("(H) RETURN TO SECOND FOR FISCAL NOTE FAILED Y16 N24 #2497", 16, 24)]}}

    class Api:
        def identifiers(self, session): return {"SB 63"}
        def bill(self, session, identifier): return local
        def shared_date_count(self, session): return lambda *a: 0

    report = Report()
    result = run_govbot_coverage_check(report, None, state, "34", govbot, api_bills=Api())
    return report, result


def test_alaska_does_not_report_a_superseded_copy_as_a_missing_vote(monkeypatch):
    report, result = _run(monkeypatch, "ak")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert any(s == PASS and "vote event count matches (1)" in l for s, l, _ in report.checks)
    assert result["superseded_vote_copies_dropped"] == 1


def test_another_state_gets_only_the_same_tally_rule_not_the_per_state_one(monkeypatch):
    # OPEN-1447: the old copy goes for every state (same chamber, same tally, within a day), but it is not counted as
    # one of the per-state "superseded copies" of Alaska, Florida, South Carolina and Pennsylvania
    report, result = _run(monkeypatch, "ky")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert result["superseded_vote_copies_dropped"] == 0
    assert result["same_tally_vote_copies_dropped"] == 1


def test_a_genuine_repeat_on_another_day_survives_whichever_order_the_events_come_in():
    # the later scrape holds the persisted old vote AND a real repeat (same words and tally, another day
    # and journal page): the repeat is not the old vote's twin
    old = _ev("(H) AM NO 4 FAILED Y19 N21 # 2100", 19, 21, date="2026-05-11")
    persisted = _new("(H) AM NO 4 FAILED Y19 N21 # 2100", 19, 21, date="2026-05-11")
    repeat = _new("(H) AM NO 4 FAILED Y19 N21 # 2300", 19, 21, date="2026-05-14")
    for newer in ([persisted, repeat], [repeat, persisted]):
        kept = collapse_superseded_govbot_votes([old] + newer)
        assert sorted(e["start_date"] for e in kept) == ["2026-05-11", "2026-05-14"]


def test_events_without_a_batch_never_take_part_when_others_have_one():
    text = "(H) PASSED Y37 N3 #2497"
    events = [_ev(text, 37, 3, batch="", first_seen=""), _new(text, 37, 3), _ev(text, 37, 3, batch="", first_seen="")]
    assert len(collapse_superseded_govbot_votes(events)) == 3


def test_two_scrapes_with_the_same_first_seen_are_not_ordered_so_nothing_collapses():
    a = _ev("(H) CC RPT ADOPTED Y33 N7  CCS HB 55 #1354", 33, 7, batch="b1", first_seen=OLD)
    b = _ev("(H) CC REPORT ADOPTED Y33 N7  CCS HB 55 #1354", 33, 7, batch="b2", first_seen=OLD)
    assert len(collapse_superseded_govbot_votes([a, b])) == 2


# ── Florida (OPEN-1364) ─────────────────────────────────────────────────────────

def _fl(text, votes, batch, first_seen, date="2026-01-14", y=17, n=0):
    ev = _ev(text, y, n, date=date, batch=batch, first_seen=first_seen)
    ev["votes"] = [{"voter_name": f"M{i}", "option": "yes"} for i in range(votes)]
    return ev


def test_florida_hb79_the_same_committee_vote_scraped_twice_is_one_vote():
    # HB 79: 17 voters in the first scrape, 0 in the re-scrape, same day, same text, same tally
    text = "Favorable With Committee Substitute (Civil Justice & Claims Subcommittee)"
    events = [_fl(text, 17, "b9e9fb48", "2026-02-12T13:31:11+00:00"), _fl(text, 0, "7f070e1e", "2026-07-27T02:56:28-05:00")]
    for order in (events, events[::-1]):
        assert len(collapse_superseded_govbot_votes(list(order), date_may_move=False)) == 1


def test_florida_same_wording_and_tally_on_two_days_are_two_votes():
    # SB 892: "Favorable" 8-0 on 2026-01-20 and on 2026-01-28 (two committees), found in two scrapes
    a = _fl("Favorable", 8, "66eab4f8", "2026-01-21T00:00:00+00:00", date="2026-01-20T03:30:00-05:00", y=8)
    b = _fl("Favorable", 8, "c8050700", "2026-01-31T00:00:00+00:00", date="2026-01-28T03:45:00-05:00", y=8)
    assert len(collapse_superseded_govbot_votes([a, b], date_may_move=False)) == 2
    # Alaska's rule (the default) would call them twins: the guard is what keeps them apart
    assert len(collapse_superseded_govbot_votes([a, b])) == 1


def test_florida_two_different_votes_at_one_minute_are_not_collapsed():
    # SB 7040: Third Reading and Returning Messages, one minute apart: different wording
    a = _fl("Third Reading", 39, "b1", "2026-01-21T00:00:00+00:00", y=39)
    b = _fl("Returning Messages", 39, "b2", "2026-07-27T00:00:00+00:00", y=39)
    assert len(collapse_superseded_govbot_votes([a, b], date_may_move=False)) == 2


def test_the_florida_check_drops_the_copy_and_counts_it(monkeypatch):
    report, result = _run(monkeypatch, "fl")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert result["superseded_vote_copies_dropped"] == 1


def test_the_florida_check_keeps_same_wording_votes_on_two_days(monkeypatch):
    # wired through run_govbot_coverage_check: Florida passes date_may_move=False, Alaska does not
    text = "Favorable"
    mk = lambda **kw: _ev(text, 8, 0, chamber="upper", **kw)
    two = [mk(date="2026-01-20", batch="b1", first_seen=OLD), mk(date="2026-01-28", batch="b2", first_seen=NEW)]
    local = {"identifier": "SB 892", "session": "2026", "title": "t", "versions": [], "actions": [], "sponsorships": [],
             "votes": [_our_vote(text, 8, 0, date="2026-01-20", chamber="upper"),
                       _our_vote(text, 8, 0, date="2026-01-28", chamber="upper")]}
    govbot = {"SB 892": {"identifier": "SB 892", "title": "t", "latest_action_description": "", "sponsorships": [],
                         "votes": two}}

    class Api:
        def identifiers(self, session): return {"SB 892"}
        def bill(self, session, identifier): return local
        def shared_date_count(self, session): return lambda *a: 0

    fl = run_govbot_coverage_check(Report(), None, "fl", "2026", govbot, api_bills=Api())
    ak = run_govbot_coverage_check(Report(), None, "ak", "2026", govbot, api_bills=Api())
    assert fl["superseded_vote_copies_dropped"] == 0
    assert ak["superseded_vote_copies_dropped"] == 1


# ── South Carolina (OPEN-1366) ──────────────────────────────────────────────────

def _sc_run(state):
    # H 3013: the House passage roll call (votehistory KEY=27124) was written by two govbot scrapes
    text, day = "Passage of Bill", "2026-03-31"
    ours = _our_vote(text, 112, 0, date=day)
    ours["counts"].append({"option": "other", "value": 12})
    local = {"identifier": "H 3013", "session": "2025-2026", "title": "t", "versions": [], "actions": [],
             "sponsorships": [], "votes": [ours]}
    old = _ev(text, 112, 0, 12, date=day, batch="e995d79a", first_seen="2026-07-14T00:13:41-05:00")
    new = _ev(text, 112, 0, 12, date=day, batch="0142a9c4", first_seen="2026-07-21T03:25:31+00:00")
    govbot = {"H 3013": {"identifier": "H 3013", "title": "t", "latest_action_description": "",
                         "sponsorships": [], "votes": [old, new]}}

    class Api:
        def identifiers(self, session): return {"H 3013"}
        def bill(self, session, identifier): return local
        def shared_date_count(self, session): return lambda *a: 0

    report = Report()
    return report, run_govbot_coverage_check(report, None, state, "2025-2026", govbot, api_bills=Api())


def test_south_carolina_one_roll_call_rewritten_by_a_rescrape_is_one_vote():
    report, result = _sc_run("sc")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert result["superseded_vote_copies_dropped"] == 1


def test_the_same_two_govbot_events_for_an_unlisted_state_go_by_the_same_tally_rule_only():
    report, result = _sc_run("ky")
    assert not any(s == FAIL for s, _, _ in report.checks)
    assert result["superseded_vote_copies_dropped"] == 0
    # OPEN-1447 follow-up: the two rows are identical (chamber, day, wording, tally), written by two govbot runs: they
    # go as exact duplicates before the tally rule looks at them
    assert result["exact_duplicate_vote_rows_dropped"] + result["same_tally_vote_copies_dropped"] == 1


# ── Pennsylvania (OPEN-1727) ────────────────────────────────────────────────────
# govbot's PA log keeps the old copy next to a re-scraped one that gained an amendment number
# (HB 102, 2025-06-17 Judiciary, RCS#783) or an "other" count (HB 1176, 2025-11-18 FINAL PASSAGE, RC#277).

PA_OLD, PA_NEW = "2025-11-27T08:38:16+00:00", "2026-10-24T08:58:40+00:00"


def _pa(text, y, n, other, new, date, chamber="lower"):
    return _ev(text, y, n, other, date=date, chamber=chamber, batch="pa-new" if new else "pa-old",
               first_seen=PA_NEW if new else PA_OLD)


HB102_OLD = _pa("Committee vote (Judiciary): Adopt Amendment", 25, 1, 0, False, "2025-06-17T04:00:00+00:00")
HB102_NEW = _pa("Committee vote (Judiciary): Adopt Amendment A01141", 25, 1, 0, True, "2025-06-17T04:00:00+00:00")
HB1176_OLD = _pa("FINAL PASSAGE", 49, 0, 0, False, "2025-11-18T20:54:00+00:00", "upper")
HB1176_NEW = _pa("FINAL PASSAGE", 49, 0, 1, True, "2025-11-18T20:54:00+00:00", "upper")


def _pa_collapse(events):
    return collapse_superseded_govbot_votes(events, date_may_move=False, added_detail=True)


def test_pennsylvania_hb102_an_added_amendment_number_makes_the_old_copy_a_twin():
    for order in ([HB102_OLD, HB102_NEW], [HB102_NEW, HB102_OLD]):
        kept = _pa_collapse(list(order))
        assert [e["motion_text"] for e in kept] == [HB102_NEW["motion_text"]]


def test_pennsylvania_hb1176_an_added_other_count_makes_the_old_copy_a_twin():
    kept = _pa_collapse([HB1176_OLD, HB1176_NEW])
    assert [_vote_other(e) for e in kept] == [1]


def _vote_other(e):
    return next(c["value"] for c in e["counts"] if c["option"] == "other")


def test_pennsylvania_still_keeps_votes_that_differ_in_yes_no_or_a_shrunk_other_count():
    other_yes = _pa("FINAL PASSAGE", 48, 0, 1, True, "2025-11-18T20:54:00+00:00", "upper")
    assert len(_pa_collapse([HB1176_OLD, other_yes])) == 2
    # the newer copy may not LOSE an other count
    had_other = _pa("FINAL PASSAGE", 49, 0, 1, False, "2025-11-18T20:54:00+00:00", "upper")
    fewer = _pa("FINAL PASSAGE", 49, 0, 0, True, "2025-11-18T20:54:00+00:00", "upper")
    assert len(_pa_collapse([had_other, fewer])) == 2


def test_pennsylvania_an_older_amendment_number_must_not_change():
    old = _pa("Committee vote (Judiciary): Adopt Amendment A01141", 25, 1, 0, False, "2025-06-17T04:00:00+00:00")
    new = _pa("Committee vote (Judiciary): Adopt Amendment A01142", 25, 1, 0, True, "2025-06-17T04:00:00+00:00")
    assert len(_pa_collapse([old, new])) == 2


def test_pennsylvania_another_motion_or_another_day_is_not_a_twin_even_with_the_looser_test():
    other_motion = _pa("Committee vote (Judiciary): Report Bill As Amended", 25, 1, 0, True, "2025-06-17T04:00:00+00:00")
    assert len(_pa_collapse([HB102_OLD, other_motion])) == 2
    other_day = _pa("Committee vote (Judiciary): Adopt Amendment A01141", 25, 1, 0, True, "2025-06-18T04:00:00+00:00")
    assert len(_pa_collapse([HB102_OLD, other_day])) == 2


def test_pennsylvania_a_short_text_that_gained_an_amendment_number_is_a_twin_but_not_by_the_default_test():
    # "Adopt Amendment" vs "Adopt Amendment A01141" scores 0.82 on the wording ratio (< 0.85): the numbers are
    # taken out before comparing, only for the states that ask for it
    old = _pa("Adopt Amendment", 25, 1, 0, False, "2025-06-17T04:00:00+00:00")
    new = _pa("Adopt Amendment A01141", 25, 1, 0, True, "2025-06-17T04:00:00+00:00")
    assert len(_pa_collapse([old, new])) == 1
    assert len(collapse_superseded_govbot_votes([old, new], date_may_move=False)) == 2


def test_pennsylvania_a_number_repeated_in_the_newer_text_is_still_a_twin():
    # HB 1540: "Constitutionality of A01113" was re-scraped as "Constitutionality of A01113 A01113"
    old = _pa("Committee vote (Labor & Industry): Constitutionality of A01113", 12, 14, 0, False, "2025-06-17T04:00:00+00:00")
    new = _pa("Committee vote (Labor & Industry): Constitutionality of A01113 A01113", 12, 14, 0, True,
              "2025-06-17T04:00:00+00:00")
    assert len(_pa_collapse([old, new])) == 1


def test_the_default_twin_test_still_rejects_an_added_other_count():
    # what Alaska, Florida and South Carolina run: a changed tally is not a twin
    assert len(collapse_superseded_govbot_votes([HB1176_OLD, HB1176_NEW])) == 2
    assert len(collapse_superseded_govbot_votes([HB1176_OLD, HB1176_NEW], date_may_move=False)) == 2


def _pa_run(state):
    ours = [_our_vote(HB102_NEW["motion_text"], 25, 1, date="2025-06-17T04:00:00+00:00"),
            _our_vote("FINAL PASSAGE", 49, 0, date="2025-11-18T20:54:00+00:00", chamber="upper")]
    ours[1]["counts"].append({"option": "other", "value": 1})
    local = {"identifier": "HB 102", "session": "2025-2026", "title": "t", "versions": [], "actions": [],
             "sponsorships": [], "votes": ours}
    govbot = {"HB 102": {"identifier": "HB 102", "title": "t", "latest_action_description": "", "sponsorships": [],
                         "votes": [HB102_OLD, HB102_NEW, HB1176_OLD, HB1176_NEW]}}

    class Api:
        def identifiers(self, session): return {"HB 102"}
        def bill(self, session, identifier): return local
        def shared_date_count(self, session): return lambda *a: 0

    report = Report()
    return report, run_govbot_coverage_check(report, None, state, "2025-2026", govbot, api_bills=Api())


def test_the_pennsylvania_check_drops_both_kinds_of_old_copy_and_reports_no_missing_vote():
    report, result = _pa_run("pa")
    assert result["superseded_vote_copies_dropped"] == 2
    assert not any(s == FAIL for s, _, _ in report.checks)


def test_alaska_florida_and_south_carolina_state_rule_is_unchanged_and_the_tally_rule_now_takes_the_added_other_count():
    # the HB 102 wording copy collapsed for them before OPEN-1447 (ratio 0.92). The HB 1176 other-count copy did not,
    # so it showed as a missing vote; since the OPEN-1447 follow-up the same-tally rule (every state) takes a copy that
    # only ADDS an other count to the same yes and no, so it no longer does
    for state in ("ak", "fl", "sc"):
        report, result = _pa_run(state)
        assert result["superseded_vote_copies_dropped"] == 1, state
        assert result["same_tally_vote_copies_dropped"] == 1, state
        assert not any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks), state


def test_pennsylvania_hb1924_a_different_motion_under_the_same_committee_prefix_is_not_a_twin():
    # old "Report Bill As Amended" 26-0 must not be taken for a copy of the new "Adopt Amendment A01974" 26-0:
    # the long shared committee name makes the wording ratio high, so the PA test asks for identical wording
    prefix = "Committee vote (Consumer Protection, Technology & Utilities): "
    old = _pa(prefix + "Report Bill As Amended", 26, 0, 0, False, "2025-10-29T04:00:00+00:00")
    new = _pa(prefix + "Adopt Amendment A01974", 26, 0, 0, True, "2025-10-29T04:00:00+00:00")
    assert len(_pa_collapse([old, new])) == 2


def test_pennsylvania_the_older_numbers_must_stay_in_order_and_count():
    prefix = "Committee vote (Rules): "
    mk = lambda text, new: _pa(prefix + text, 20, 5, 0, new, "2025-06-17T04:00:00+00:00")
    # a repeated number that disappears, or numbers that swap places, is not "only added"
    assert len(_pa_collapse([mk("Table Amendment A01634 to SB 160 A01634", False), mk("Table Amendment A01634 to SB 160", True)])) == 2
    assert len(_pa_collapse([mk("Amendment A01 to A02", False), mk("Amendment A02 to A01", True)])) == 2
    # lowercase numbers behave like uppercase ones
    assert len(_pa_collapse([mk("Adopt Amendment", False), mk("Adopt Amendment a01141", True)])) == 1
