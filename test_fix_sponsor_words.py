"""OPEN-1791: fix-sponsor-words.py. The rule is core's own function (imported, not copied); the plan, the stop-rule comparison,
the way-back files and the argument rules, without a database (test_fix_sponsor_words_postgres.py runs it on a real Postgres)."""
import importlib.util
import os
import re

import pytest

pytest.importorskip("psycopg2")
sponsor_words = pytest.importorskip("openstates.utils.sponsor_words")  # openstates-core with OPEN-1791

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("fix_sponsor_words", os.path.join(HERE, "fix-sponsor-words.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

# every distinct (word, primary) pair stored across all states on the replica (2026-12-21) -> the word that must be stored
REPLICA_PAIRS = {
    ("author", True): "primary", ("author", False): "cosponsor", ("coauthor", False): "cosponsor",
    ("cosponsor", False): "cosponsor", ("primary", True): "primary", ("principal coauthor", False): "cosponsor",
    ("sponsor", True): "primary",
}


def test_the_tool_uses_cores_own_function_not_a_copy():
    assert tool.load_rule() is sponsor_words.normalize_sponsorship


@pytest.mark.parametrize("pair,word", sorted(REPLICA_PAIRS.items()))
def test_every_stored_pair_gets_the_word_the_importer_gives(pair, word):
    assert tool.load_rule()(*pair)[0] == word


def row(i, word, primary, state="CA", bill="ocd-bill/1"):
    return (f"id{i}", bill, f"Member {i}", word, primary, state)


def test_the_plan_changes_only_non_standard_words_and_counts_them_by_pair():
    rows = [row(1, "author", True), row(2, "author", False), row(3, "coauthor", False), row(4, "principal coauthor", False),
            row(5, "sponsor", True, "CO")]
    changes, flags = tool.plan(rows, tool.load_rule())
    assert flags == []
    assert tool.moved(changes) == {("author", "primary"): 1, ("author", "cosponsor"): 1, ("coauthor", "cosponsor"): 1,
                                   ("principal coauthor", "cosponsor"): 1, ("sponsor", "primary"): 1}


def test_a_standard_word_is_never_in_the_plan():
    rows = [row(1, "primary", True), row(2, "cosponsor", False)]
    assert tool.plan(rows, tool.load_rule()) == ([], [])


def test_a_row_whose_flag_the_rule_would_also_change_is_reported_not_planned_silently():
    changes, flags = tool.plan([row(1, "coauthor", True)], tool.load_rule())
    assert flags == [("id1", "coauthor", True)] and len(changes) == 1


def test_the_expected_split_by_word_moves_exactly_the_planned_rows():
    changes, _ = tool.plan([row(1, "author", True), row(2, "coauthor", False), row(3, "coauthor", False)], tool.load_rule())
    before = {"author": 1, "coauthor": 2, "cosponsor": 10, "primary": 5}
    assert tool.expected_by_word(before, changes) == {"cosponsor": 12, "primary": 6}


def test_compare_flags_any_other_difference_and_a_wrong_split():
    changes, _ = tool.plan([row(1, "author", True)], tool.load_rule())
    same = {"bills": 3, "versions": 4}
    assert tool.compare(same, dict(same), {"author": 1}, {"primary": 1}, changes) == []
    assert tool.compare(same, {"bills": 3, "versions": 3}, {"author": 1}, {"primary": 1}, changes) == ["versions: 4 -> 3"]
    assert "by word" in tool.compare(same, dict(same), {"author": 1}, {"cosponsor": 1}, changes)[0]


def test_the_way_back_keeps_the_original_word_and_the_undo_is_one_transaction(tmp_path):
    changes, _ = tool.plan([row(1, "author", True), row(2, "principal coauthor", False), row(3, "author", False)], tool.load_rule())
    tool.write_wayback(str(tmp_path / "wb"), changes)
    csv_text = (tmp_path / "wb" / "sponsorships_before.csv").read_text().splitlines()
    assert csv_text[0] == "id,bill_id,name,old_word,primary"
    assert "id2,ocd-bill/1,Member 2,principal coauthor,false" in csv_text and "id1,ocd-bill/1,Member 1,author,true" in csv_text
    undo = (tmp_path / "wb" / "undo.sql").read_text()
    assert undo.rstrip().endswith("COMMIT;") and "\nBEGIN;\n" in undo and undo.count("BEGIN;") == 1
    assert "SET classification = 'principal coauthor' WHERE classification = 'cosponsor' AND id IN ('id2')" in undo
    assert not re.search(r"updated_at|\bprimary\b\s*=", undo)


@pytest.mark.parametrize("argv", [["--states", "CA", "--commit"], ["--states", "CA", "--commit", "--max-rows", "1"],
                                  ["--states", "California"], ["--states", ""], []])
def test_bad_arguments_exit_before_any_connection(argv, monkeypatch):
    monkeypatch.setattr(tool.psycopg2, "connect", lambda *a, **k: pytest.fail("connected"))
    with pytest.raises(SystemExit) as err:
        tool.main(argv)
    assert err.value.code == 2


def test_an_existing_way_back_directory_is_never_overwritten(tmp_path, monkeypatch):
    monkeypatch.setattr(tool.psycopg2, "connect", lambda *a, **k: pytest.fail("connected"))
    with pytest.raises(SystemExit) as err:
        tool.main(["--states", "CA", "--commit", "--max-rows", "1", "--expect-rows", "1", "--confirm-db", "x", "--list", str(tmp_path)])
    assert err.value.code == 2


def test_the_tool_has_no_network_and_never_writes_updated_at_or_the_flag():
    src = open(os.path.join(HERE, "fix-sponsor-words.py")).read()
    code = "\n".join(ln for ln in src.split("\n") if not ln.lstrip().startswith(("#", '"""')))
    assert not re.search(r"^\s*(import|from)\s+(requests|urllib|http|socket|boto3)", code, re.M)
    sets = re.findall(r"SET\s+([^=]+?)\s*=", " ".join(tool.UPDATE_SQL.split()), re.I)
    assert sets == ["classification"]


def test_a_word_with_a_quote_is_escaped_in_the_undo_file(tmp_path):
    changes, _ = tool.plan([row(1, "co'author", False)], tool.load_rule())
    tool.write_wayback(str(tmp_path / "wb"), changes)
    assert "SET classification = 'co''author' WHERE classification = 'cosponsor'" in (tmp_path / "wb" / "undo.sql").read_text()
