"""
OPEN-1447 follow-up: three more false failures of quality_check.py found by the re-run after PR #787
(Delaware, Hawaii, Michigan; 2026-12-16). Every case is a bill, chamber, date, tally and govbot run copied from govbot's
own files and our replica on the Mac (counts only; no voter and no person is carried):

  1. Delaware: govbot labels EVERY sponsor "primary" (12,492 of 12,492), cosponsors included, so comparing only
     "the kinds govbot lists" set our 2-8 primaries against its whole list of 8-31. The sponsors are now counted on the
     basis (our primaries, or all of ours) that comes closer to govbot's list, and the line says so;
  2. Hawaii: govbot's `bill` id is the same for every scrape, so every event looks like one batch and 480 identical rows
     (written by different govbot runs) were each counted as a vote. Identical rows from different runs are one vote;
  3. Michigan: a later govbot scrape adds the excused / not-voting counts to a vote an earlier scrape listed with
     yes and no only (689 groups). The same yes and no with added detail is the same vote.
Not changed: Wisconsin / New York / New Hampshire (govbot lists only primaries), a vote govbot holds once (New
Hampshire SB 655), two votes with different yes / no counts, two identical rows from one govbot run.
"""

from quality_check import (
    FAIL, PASS, WARN, Report, collapse_exact_duplicate_govbot_votes, collapse_superseded_govbot_votes, compare_bills,
    run_govbot_coverage_check,
)


def _counts(c):
    return [{"option": k, "value": v} for k, v in c.items()]


def _e(batch, first_seen, date, text, chamber, **counts):
    return {"_batch": batch, "_first_seen": first_seen, "start_date": date, "motion_text": text,
            "organization": {"classification": chamber}, "counts": _counts(counts), "votes": []}


def _our(text, date, chamber, **counts):
    return {"start_date": date, "motion_text": text, "organization": {"classification": chamber},
            "counts": _counts(counts), "votes": []}


def _bill(votes=(), sponsorships=()):
    return {"identifier": "HB 100", "title": "t", "latest_action_description": "x", "votes": list(votes),
            "sponsorships": list(sponsorships)}


def _sp(kind):
    return {"name": "x", "classification": kind, "primary": kind == "primary", "entity_type": "person"}


def _run(state, local_votes, govbot_votes, identifier="HB 100"):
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


# ── 1. Delaware: govbot labels every sponsor "primary" ─────────────────────────────

def _de(our_primary, our_co, govbot_total):
    report = Report()
    compare_bills(report, _bill(sponsorships=[_sp("primary")] * our_primary + [_sp("cosponsor")] * our_co),
                  _bill(sponsorships=[_sp("primary")] * govbot_total), "DE HB 100")
    return report


def test_delaware_hb100_ours_8_in_all_govbot_8_all_labelled_primary_matches_on_the_totals():
    report = _de(2, 6, 8)        # replica 2 primary + 6 cosponsor; govbot 8, all "primary"
    assert not any(s in (WARN, FAIL) for s in _statuses(report)), report.checks
    assert any("sponsorship count matches (8)" in l and "govbot labels every sponsor 'primary'" in l
               for s, l, _ in report.checks), report.checks


def test_delaware_hb102_ours_4_in_all_govbot_4_matches_on_the_totals():
    report = _de(2, 2, 4)
    assert not any(s in (WARN, FAIL) for s in _statuses(report)), report.checks


def test_delaware_a_real_total_gap_is_still_reported_and_says_which_basis_it_used():
    for primary, co, govbot in [(8, 31, 31), (2, 33, 28), (2, 14, 14)]:   # HB 1: 39 v 31, SCR 5: 35 v 28, SJR 2: 16 v 14
        report = _de(primary, co, govbot)
        fails = [(l, d) for s, l, d in report.checks if s == FAIL and "sponsorship count mismatch" in l]
        assert fails, (primary, co, govbot, report.checks)
        assert f"local={primary + co} live={govbot}" in fails[0][1]
        assert "compared all of our sponsors" in fails[0][1]


def test_wisconsin_govbot_lists_only_primaries_still_compares_our_primaries():
    # govbot lists one sponsor (the author); ours holds the author and four cosponsors: primaries match, totals do not
    report = Report()
    compare_bills(report, _bill(sponsorships=[_sp("primary")] + [_sp("cosponsor")] * 4),
                  _bill(sponsorships=[_sp("primary")]), "WI AB 1")
    assert not any(s in (WARN, FAIL) for s in _statuses(report)), report.checks
    assert any("4 of ours not compared" in (d + l) for s, l, d in report.checks)
    assert not any("compared all of our sponsors" in (d + l) for s, l, d in report.checks)


def test_the_closer_basis_never_turns_a_clean_match_into_a_failure():
    # our primaries equal govbot's list AND our totals are far off: still a pass on the primaries
    report = _de(3, 20, 3)
    assert not any(s in (WARN, FAIL) for s in _statuses(report)), report.checks


# ── 2. Hawaii: identical rows written by different govbot runs ────────────────────

RUN1, RUN2 = "2026-07-02", "2026-09-17"
HI = "~{\"from\": \"2026\"}"      # the one `bill` id Hawaii's govbot writes for every scrape


def hi_gm503():
    return [
        _e(HI, RUN1, "2026-04-17", "Confirmed.", "upper", yes=23, no=0, **{"not voting": 2}),
        _e(HI, RUN1, "2026-02-25", "The recommendation of the committee(s) on LBT is to ADVISE AND CONSENT.",
           "upper", yes=4, no=0, **{"not voting": 1}),
        _e(HI, RUN2, "2026-04-17", "Confirmed.", "upper", yes=23, no=0, **{"not voting": 2}),
    ]


def test_hawaii_gm503_the_confirmed_vote_written_by_two_runs_is_one_vote_and_the_newer_row_stays():
    kept = collapse_exact_duplicate_govbot_votes(hi_gm503())
    assert [(e["start_date"], e["_first_seen"]) for e in kept] == [("2026-02-25", RUN1), ("2026-04-17", RUN2)]


def test_hawaii_identical_rows_of_one_run_are_never_merged():
    one_run = [_e(HI, RUN1, "2026-04-17", "Confirmed.", "upper", yes=23, no=0),
               _e(HI, RUN1, "2026-04-17", "Confirmed.", "upper", yes=23, no=0)]
    assert len(collapse_exact_duplicate_govbot_votes(one_run)) == 2


def test_hawaii_rows_that_differ_in_wording_tally_chamber_or_day_are_not_exact_duplicates():
    base = _e(HI, RUN1, "2026-04-17", "Confirmed.", "upper", yes=23, no=0)
    for other in [_e(HI, RUN2, "2026-04-17", "Confirmed", "upper", yes=23, no=0),          # wording
                  _e(HI, RUN2, "2026-04-17", "Confirmed.", "upper", yes=22, no=1),         # tally
                  _e(HI, RUN2, "2026-04-17", "Confirmed.", "lower", yes=23, no=0),         # chamber
                  _e(HI, RUN2, "2026-04-18", "Confirmed.", "upper", yes=23, no=0)]:        # day
        assert len(collapse_exact_duplicate_govbot_votes([base, other])) == 2, other


def test_rows_without_a_govbot_run_are_left_alone():
    a = _e("", "", "2026-04-17", "Confirmed.", "upper", yes=23, no=0)
    assert len(collapse_exact_duplicate_govbot_votes([a, dict(a)])) == 2


def test_hawaii_gm503_through_the_check_is_no_longer_missing_a_vote():
    ours = [_our("The recommendation", "2026-02-25", "upper", yes=4, no=0, **{"not voting": 1}),
            _our("Confirmed.", "2026-04-17", "upper", yes=23, no=0, **{"not voting": 2})]
    report, result = _run("hi", ours, hi_gm503(), identifier="GM 503")
    assert not any(s == FAIL for s in _statuses(report)), report.checks
    assert result["exact_duplicate_vote_rows_dropped"] == 1


# ── 3. Michigan: a later scrape adds excused / not-voting detail ────────────────────

MI_OLD, MI_NEW = "2026-07-14", "2026-11-27"
ROLL = "passed; given immediate effect Roll Call #"


def _mi(batch, first_seen, date, chamber, roll, **counts):
    return _e(batch, first_seen, date, f"{ROLL}{roll}", chamber, **counts)


def mi_cases():
    """(label, [old copies], detailed copy): real Michigan histories, Roll Call number, date, yes / no."""
    return [
        ("SB 966 #288", [_mi("223700e3", MI_OLD, "2026-07-03", "lower", 288, yes=95, no=13, other=0),
                         _mi("ffb589dd", "2026-08-25", "2026-07-03", "lower", 288, yes=95, no=13, other=0)],
         _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 288, yes=95, no=13, other=0, excused=0, **{"not voting": 2})),
        ("HB 6262 #378", [_mi("67dc8061", "2026-09-24", "2026-09-23", "lower", 378, yes=77, no=26, other=0),
                          _mi("75be892e", "2026-09-25", "2026-09-23", "lower", 378, yes=77, no=26, other=0)],
         _mi("a5d8bc7f", MI_NEW, "2026-09-23", "lower", 378, yes=77, no=26, other=0, excused=0, **{"not voting": 7})),
        ("SB 616 #294", [_mi("223700e3", MI_OLD, "2026-07-03", "lower", 294, yes=102, no=6, other=0),
                         _mi("ffb589dd", "2026-08-25", "2026-07-03", "lower", 294, yes=102, no=6, other=0)],
         _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 294, yes=102, no=6, other=0, excused=0, **{"not voting": 2})),
        ("SB 512 #340", [_mi("223700e3", MI_OLD, "2025-12-16", "lower", 340, yes=97, no=8, other=0),
                         _mi("796b7941", "2026-10-14", "2025-12-16", "lower", 340, yes=97, no=8, other=0)],
         _mi("a5d8bc7f", MI_NEW, "2025-12-16", "lower", 340, yes=97, no=8, other=0, excused=0, **{"not voting": 5})),
    ]


def test_michigan_a_vote_listed_by_three_scrapes_with_later_added_detail_is_one_vote():
    for label, old, detailed in mi_cases():
        kept = collapse_superseded_govbot_votes(old + [detailed], by_tally=True)
        assert kept == [detailed], label


def test_michigan_added_detail_through_the_check_is_no_longer_missing_a_vote():
    for label, old, detailed in mi_cases():
        held = {c["option"]: c["value"] for c in detailed["counts"]}
        ours = [_our(detailed["motion_text"], detailed["start_date"], "lower", yes=held["yes"], no=held["no"])]
        report, result = _run("mi", ours, old + [detailed], identifier="SB 1")
        assert not any(s == FAIL for s in _statuses(report)), (label, report.checks)
        # the identical old copies go as exact duplicates (different govbot runs), the detailed copy replaces the rest
        assert result["exact_duplicate_vote_rows_dropped"] + result["same_tally_vote_copies_dropped"] == len(old), label


def test_michigan_a_changed_yes_or_no_is_not_added_detail():
    old = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 294, yes=100, no=4, other=0)    # SB 616's 07-22 scrape
    new = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 294, yes=102, no=6, other=0, **{"not voting": 2})
    assert len(collapse_superseded_govbot_votes([old, new], by_tally=True)) == 2


def test_michigan_a_changed_other_count_is_now_the_same_vote_but_a_vote_with_no_yes_and_no_is_not_added_detail():
    # OPEN-1447 (third follow-up, New Hampshire HB 104: other 54 then 52): `other` does not identify a vote when the
    # yes/no pair is real and equal; a changed yes or no (SB 616 100-4 against 102-6) and a vote with no yes and no are still apart
    old = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 1, yes=20, no=10, other=2)
    changed = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 1, yes=20, no=10, other=3)
    assert collapse_superseded_govbot_votes([old, changed], by_tally=True) == [changed]
    voice_old = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 2, other=5)
    voice_new = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 2, other=5, excused=3)
    assert len(collapse_superseded_govbot_votes([voice_old, voice_new], by_tally=True)) == 2


def test_michigan_a_newer_row_that_adds_a_present_or_absent_count_is_not_added_detail():
    old = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 6, yes=20, no=10)
    for option in ("present", "absent"):
        new = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 6, yes=20, no=10, **{option: 1})
        assert len(collapse_superseded_govbot_votes([old, new], by_tally=True)) == 2, option


def test_michigan_detail_that_goes_away_is_not_added_detail_and_one_scrape_is_never_merged():
    detailed = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 3, yes=20, no=10, **{"not voting": 2})
    plain = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 3, yes=20, no=10)
    assert len(collapse_superseded_govbot_votes([detailed, plain], by_tally=True)) == 1   # older plain copy dropped
    older_with_more = _mi("223700e3", MI_OLD, "2026-07-03", "lower", 4, yes=20, no=10, **{"not voting": 2})
    newer_plain = _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 4, yes=20, no=10)
    assert len(collapse_superseded_govbot_votes([older_with_more, newer_plain], by_tally=True)) == 2
    same_run = [_mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 5, yes=20, no=10),
                _mi("a5d8bc7f", MI_NEW, "2026-07-03", "lower", 5, yes=20, no=10, **{"not voting": 2})]
    assert len(collapse_superseded_govbot_votes(same_run, by_tally=True)) == 2


def test_new_hampshire_sb655_a_vote_govbot_holds_once_and_we_do_not_is_still_reported():
    govbot_vote = _e("5d0", "2026-06-28", "2026-03-26T00:00:00", "Ought to Pass w/Amendment", "upper", yes=24, no=0)
    report, _ = _run("nh", [], [govbot_vote], identifier="SB 655")
    assert any(s == FAIL and "local is MISSING votes vs live" in l for s, l, _ in report.checks), report.checks
