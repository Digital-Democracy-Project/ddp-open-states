"""
OPEN-1447, fourth follow-up (2026-12-16).

  1. New York (130 bills): govbot re-publishes an Assembly vote with a different `excused` count (A 1260 "Assembly Vote"
     2025-05-19: excused 7 in the 2025-12-03 scrape, 11 in the 2026-07-14 one, yes 143 both). Counts only; no voter carried.
     These are DIFFERENT scrapes, not "same-scrape repeats". A changed yes or no is still another vote (NY S 6736).
  2. --coverage pulls govbot before comparing: `git pull --ff-only origin main`, never a reset; a clone with local changes
     is not touched; a pull that fails is a warning and the existing copy is used, said in the output. The real-git tests
     use local repositories in tmp_path only: no network.
"""
import subprocess

from unittest.mock import patch

import quality_check as qc
from quality_check import FAIL, WARN, Report, collapse_superseded_govbot_votes, run_coverage_check_with_fallback
from test_quality_check_open1447_shapes import _e, _our, _run

NY_DAY = "2025-05-19T00:00:00-04:00"


def ny_a1260():
    return [_e("603ca080", "2025-12-03T10:15:12+00:00", NY_DAY, "Assembly Vote", "lower", yes=143, excused=7),
            _e("b17b2aba", "2026-07-14T02:01:18-05:00", NY_DAY, "Assembly Vote", "lower", yes=143, excused=11)]


def test_new_york_a_changed_excused_count_with_the_same_yes_is_one_vote_and_the_newest_stays():
    kept = collapse_superseded_govbot_votes(ny_a1260(), by_tally=True)
    assert [e["_batch"] for e in kept] == ["b17b2aba"]


def test_new_york_a1260_through_the_check_is_not_missing_a_vote():
    ours = [_our("Assembly Vote", NY_DAY, "lower", yes=143, excused=11)]
    report, result = _run("ny", ours, ny_a1260(), identifier="A 1260")
    assert not any("MISSING votes" in l for s, l, _ in report.checks if s == FAIL), report.checks
    assert result["same_tally_vote_copies_dropped"] == 1


def test_new_york_a_changed_yes_is_another_vote_and_is_still_reported():
    # NY S 6736: the one of the 131 repeat groups whose yes/no changed
    two = [_e("a", "2025-12-03", NY_DAY, "Assembly Vote", "lower", yes=143, excused=7),
           _e("b", "2026-07-14", NY_DAY, "Assembly Vote", "lower", yes=140, excused=7)]
    assert len(collapse_superseded_govbot_votes(two, by_tally=True)) == 2
    report, _ = _run("ny", [_our("Assembly Vote", NY_DAY, "lower", yes=140, excused=7)], two, identifier="S 6736")
    assert any(s == FAIL and "MISSING votes" in l for s, l, _ in report.checks), report.checks


def test_two_votes_of_one_scrape_with_different_excused_counts_are_never_merged():
    # the batch rule is untouched: two real votes written by ONE scrape stay two
    same_scrape = [_e("a", "2026-07-14", NY_DAY, "Assembly Vote", "lower", yes=143, excused=7),
                   _e("a", "2026-07-14", NY_DAY, "Assembly Vote", "lower", yes=143, excused=11)]
    assert len(collapse_superseded_govbot_votes(same_scrape, by_tally=True)) == 2


# ── the govbot pull ────────────────────────────────────────────────────────────

def _git(cwd, *args):
    return subprocess.run(["git", "-c", "user.name=x", "-c", "user.email=x@x", *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stdout.strip()


def _origin_and_clone(tmp_path, monkeypatch):
    """A local 'govbot' origin and a depth-1 clone of it where --coverage keeps it (fl-legislation)."""
    origin = tmp_path / "origin"
    origin.mkdir()
    _git(origin, "init", "-q", "-b", "main")
    (origin / "a.txt").write_text("one\n")
    _git(origin, "add", ".")
    _git(origin, "commit", "-qm", "one")
    data = tmp_path / "data"
    data.mkdir()
    clone = data / "fl-legislation"
    _git(tmp_path, "clone", "-q", "--depth", "1", f"file://{origin}", str(clone))
    monkeypatch.setattr(qc, "GOVBOT_DATA_DIR", str(data))
    return origin, clone


def test_the_pull_fast_forwards_a_shallow_clone_to_govbots_newest_commit_and_says_which(tmp_path, monkeypatch):
    origin, clone = _origin_and_clone(tmp_path, monkeypatch)
    (origin / "a.txt").write_text("two\n")
    _git(origin, "commit", "-qam", "two")
    ok, path, detail = qc._ensure_govbot_repo("fl")
    assert ok and path == str(clone)
    assert (clone / "a.txt").read_text() == "two\n"
    head = _git(clone, "log", "-1", "--format=%h %cs")
    assert detail == f"pulled main @ {head.split()[0]}, commit date {head.split()[1]}"
    assert qc.GOVBOT_NOT_UPDATED not in detail


def test_a_clone_with_local_changes_is_not_touched_and_the_detail_says_not_updated(tmp_path, monkeypatch):
    origin, clone = _origin_and_clone(tmp_path, monkeypatch)
    (origin / "b.txt").write_text("new\n")          # a change that would not even conflict with the edit below
    _git(origin, "add", ".")
    _git(origin, "commit", "-qm", "two")
    before = _git(clone, "rev-parse", "HEAD")
    (clone / "a.txt").write_text("my edit\n")
    ok, path, detail = qc._ensure_govbot_repo("fl")
    assert ok
    assert (clone / "a.txt").read_text() == "my edit\n"
    assert _git(clone, "rev-parse", "HEAD") == before and not (clone / "b.txt").exists()
    assert detail.startswith(qc.GOVBOT_NOT_UPDATED) and "local changes" in detail and "existing copy" in detail


def test_a_pull_that_cannot_fast_forward_keeps_the_old_copy_and_says_not_updated(tmp_path, monkeypatch):
    origin, clone = _origin_and_clone(tmp_path, monkeypatch)
    before = _git(clone, "rev-parse", "HEAD")
    _git(origin, "commit", "-q", "--amend", "-m", "rewritten", "--allow-empty")  # govbot rewrote its history
    (origin / "b.txt").write_text("x\n")
    _git(origin, "add", ".")
    _git(origin, "commit", "-q", "--amend", "-m", "rewritten again")
    ok, path, detail = qc._ensure_govbot_repo("fl")
    assert ok
    assert _git(clone, "rev-parse", "HEAD") == before          # never reset
    assert detail.startswith(qc.GOVBOT_NOT_UPDATED) and "pull --ff-only failed" in detail


def test_a_clean_clone_whose_head_is_ahead_of_origin_main_is_not_called_updated(tmp_path, monkeypatch):
    origin, clone = _origin_and_clone(tmp_path, monkeypatch)
    (clone / "local.txt").write_text("mine\n")
    _git(clone, "add", ".")
    _git(clone, "commit", "-qm", "local commit")     # clean tree, HEAD ahead: `pull --ff-only` says up to date
    ok, path, detail = qc._ensure_govbot_repo("fl")
    assert ok and detail.startswith(qc.GOVBOT_NOT_UPDATED) and "not govbot's origin/main" in detail


def test_an_unreachable_origin_is_a_warning_not_a_failed_check(tmp_path, monkeypatch):
    origin, clone = _origin_and_clone(tmp_path, monkeypatch)
    _git(clone, "remote", "set-url", "origin", f"file://{tmp_path}/gone")
    ok, path, detail = qc._ensure_govbot_repo("fl")
    assert ok and detail.startswith(qc.GOVBOT_NOT_UPDATED)


def test_the_update_runs_status_then_pull_ff_only_and_never_a_reset_or_hard():
    calls = []

    def fake(args, cwd=None, timeout=300):
        calls.append(args)
        return (True, "abc1234 2026-12-15") if args[0] == "log" else (True, "same" if args[0] == "rev-parse" else "")

    with patch("quality_check._run_git", side_effect=fake), patch("os.path.isdir", return_value=True):
        ok, _, detail = qc._ensure_govbot_repo("fl")
    assert calls == [["status", "--porcelain"], ["pull", "--ff-only", "origin", "main"], ["rev-parse", "HEAD"],
                     ["rev-parse", "origin/main"], ["log", "-1", "--format=%h %cs"]]
    assert ok and "abc1234" in detail and "2026-12-15" in detail


def test_the_coverage_output_names_the_govbot_commit_and_warns_when_it_was_not_updated(tmp_path, capsys):
    ours_dir = tmp_path
    note = f"{qc.GOVBOT_NOT_UPDATED} (pull --ff-only failed: no network); using the existing copy, main @ abc1234, commit date 2026-11-25"
    good = "pulled main @ def5678, commit date 2026-12-15"
    idx = {"HB 1": {"identifier": "HB 1", "title": "t", "latest_action_description": "", "sponsorships": [], "votes": []}}
    report = Report()
    with patch("quality_check._ensure_govbot_repo", return_value=(True, str(ours_dir), note)), \
            patch("quality_check.build_govbot_bill_index", return_value=idx), \
            patch("quality_check.run_govbot_coverage_check", return_value={}):
        run_coverage_check_with_fallback(report, None, "fl", "2026", "key")
    out = capsys.readouterr().out
    assert "Source: govbot" in out and "abc1234" in out and "2026-11-25" in out
    assert any(s == WARN and "govbot copy not updated" in l for s, l, _ in report.checks), report.checks
    report = Report()
    with patch("quality_check._ensure_govbot_repo", return_value=(True, str(ours_dir), good)), \
            patch("quality_check.build_govbot_bill_index", return_value=idx), \
            patch("quality_check.run_govbot_coverage_check", return_value={}):
        run_coverage_check_with_fallback(report, None, "fl", "2026", "key")
    assert "def5678" in capsys.readouterr().out
    assert not any(s == WARN for s, _, _ in report.checks)
