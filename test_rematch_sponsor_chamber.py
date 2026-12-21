"""OPEN-1792: rematch-sponsor-chamber.py, without a database: the stop-rule comparison, the way-back files and the argument
rules (test_rematch_sponsor_chamber_postgres.py runs the whole tool on a real PostgreSQL with core's own schema and rule)."""
import importlib.util
import os
import re

import pytest

pytest.importorskip("psycopg2")

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("rematch_sponsor_chamber", os.path.join(HERE, "rematch-sponsor-chamber.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

BEFORE = {"bills": 10, "sponsorships": 30, "versions": 12, "actions": 40, "vote events": 5, "person votes": 90,
          "sponsorships with a person": 20, "sponsorships without a person": 10}
CHANGES = [("11111111-1111-1111-1111-111111111111", "ocd-bill/1", "Smith", "ocd-person/a"),
           ("22222222-2222-2222-2222-222222222222", "ocd-bill/2", "Smith", "ocd-person/a"),
           ("33333333-3333-3333-3333-333333333333", "ocd-bill/3", "O'Neil", "ocd-person/b")]


def after(**kw):
    out = dict(BEFORE)
    out["sponsorships with a person"] += 3
    out["sponsorships without a person"] -= 3
    out.update(kw)
    return out


def test_the_expected_after_counts_pass():
    assert tool.compare(BEFORE, after(), CHANGES) == []


@pytest.mark.parametrize("table", ["bills", "sponsorships", "versions", "actions", "vote events", "person votes"])
def test_any_other_count_moving_is_a_problem(table):
    problems = tool.compare(BEFORE, after(**{table: BEFORE[table] + 1}), CHANGES)
    assert problems and table in problems[0]


def test_the_split_must_move_by_exactly_the_planned_rows():
    assert tool.compare(BEFORE, after(**{"sponsorships with a person": 24, "sponsorships without a person": 6}), CHANGES)
    assert tool.compare(BEFORE, BEFORE, CHANGES)  # nothing written although planned


def test_the_way_back_files_hold_every_row_and_an_undo_that_checks_the_person(tmp_path):
    d = tmp_path / "wb"
    tool.write_wayback(str(d), CHANGES)
    csv_lines = (d / "sponsorships_before.csv").read_text().splitlines()
    assert csv_lines[0] == "id,bill_id,name,person_id_before,person_id_after" and len(csv_lines) == 4
    undo = (d / "undo.sql").read_text()
    assert undo.count("BEGIN;") == 1 and undo.rstrip().endswith("COMMIT;")
    assert "SET person_id = NULL WHERE person_id = 'ocd-person/a' AND id IN ('1111" in undo
    assert "'ocd-person/b'" in undo
    for rid, *_ in CHANGES:
        assert rid in undo


def test_the_way_back_is_never_overwritten(tmp_path):
    (tmp_path / "wb").mkdir()
    with pytest.raises(FileExistsError):
        tool.write_wayback(str(tmp_path / "wb"), CHANGES)


def run(argv, capsys):
    with pytest.raises(SystemExit) as e:
        tool.main(argv)
    return e.value.code, capsys.readouterr().err


def test_only_north_carolina_is_accepted(capsys):
    code, err = run(["--state", "SC"], capsys)
    assert code == 2 and "NC" in err


def test_commit_needs_the_cap_the_expected_count_the_database_and_a_list(capsys):
    code, err = run(["--state", "NC", "--commit"], capsys)
    assert code == 2
    for flag in ("--max-rows", "--expect-rows", "--confirm-db", "--list"):
        assert flag in err


def test_an_existing_way_back_directory_is_refused(tmp_path, capsys):
    (tmp_path / "wb").mkdir()
    code, err = run(["--state", "NC", "--commit", "--max-rows", "1", "--expect-rows", "1", "--confirm-db", "x",
                     "--list", str(tmp_path / "wb")], capsys)
    assert code == 2 and "already exists" in err


def test_the_tool_changes_person_id_and_nothing_else():
    statements = [v for k, v in vars(tool).items() if k.endswith("_SQL") and isinstance(v, str)]
    statements += [v for v in tool.COUNT_SQL.values()]
    writes = [x for x in statements if re.match(r"\s*(UPDATE|INSERT|DELETE)", x)]
    assert len(writes) == 1 and writes[0].startswith("UPDATE opencivicdata_billsponsorship SET person_id = %s ")
    assert not any("updated_at" in x for x in statements)
