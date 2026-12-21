"""OPEN-1791: fix-sponsor-words.py on a REAL PostgreSQL (opt-in), as test_insert_nh_widen_links_postgres.py does for #809: a stand-in
database does not check `uuid = text` casts (OPEN-1774's lesson) or run a real transaction.

Set OPEN1791_TEST_DB to a libpq connection string for a scratch PostgreSQL database you may create a schema in (any throwaway
Postgres 14+; on this Mac the test VM only: `DOCKER_HOST=unix:///Volumes/DDP-HOT/colima/test/docker.sock docker run -d --name
open1791-pg -e POSTGRES_PASSWORD=x -p 127.0.0.1:55433:5432 postgres:16`, then
OPEN1791_TEST_DB='host=127.0.0.1 port=55433 user=postgres password=x dbname=postgres'). The test makes the schema open1791_t with minimal
copies of the tables the tool reads (the real column types for the ones it writes) and drops it at the end. Without the variable the
tests skip. The tool imports core's map, so `openstates-core` with OPEN-1791 must be importable."""
import importlib.util
import os
import uuid

import pytest

psycopg2 = pytest.importorskip("psycopg2")
pytest.importorskip("openstates.utils.sponsor_words")

DSN = os.environ.get("OPEN1791_TEST_DB")
pytestmark = pytest.mark.skipif(not DSN, reason="set OPEN1791_TEST_DB to a scratch PostgreSQL database")

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("fix_sponsor_words_pg", os.path.join(HERE, "fix-sponsor-words.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

SCHEMA = "open1791_t"
JID = "ocd-jurisdiction/country:us/state:{}/government"
# per state: the (word, primary) shapes of the replica (2026-12-21), a few rows of each
SHAPES = {
    "ca": ([("author", True)] * 3 + [("author", False)] * 2 + [("coauthor", False)] * 4
           + [("principal coauthor", False)] * 2 + [("primary", True)]),
    "in": [("author", True)] * 2 + [("sponsor", True)] * 2 + [("coauthor", False)] * 3 + [("cosponsor", False)],
    "co": [("sponsor", True)] * 3 + [("cosponsor", False)] * 2,
    "nv": [("sponsor", True)] * 2 + [("cosponsor", False)],
    "tx": [("primary", True)] * 3 + [("cosponsor", False)] * 5,  # a standard-word state: must not move
}
CHANGED = {"ca": 3 + 2 + 4 + 2, "in": 2 + 2 + 3, "co": 3, "nv": 2, "tx": 0}


@pytest.fixture()
def db(monkeypatch):
    c = psycopg2.connect(DSN)
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA IF EXISTS {SCHEMA} CASCADE; CREATE SCHEMA {SCHEMA}; SET search_path TO {SCHEMA}")
        cur.execute("""
            CREATE TABLE opencivicdata_legislativesession (id uuid PRIMARY KEY, jurisdiction_id text);
            CREATE TABLE opencivicdata_bill (id varchar(45) PRIMARY KEY, legislative_session_id uuid, updated_at timestamptz);
            CREATE TABLE opencivicdata_billsponsorship (id uuid PRIMARY KEY, name varchar(2000) NOT NULL,
                entity_type varchar(20) NOT NULL, "primary" boolean NOT NULL, classification varchar(100) NOT NULL,
                bill_id varchar(45) NOT NULL, organization_id varchar(53), person_id varchar(47));
            CREATE TABLE opencivicdata_billversion (id uuid PRIMARY KEY, bill_id varchar(45));
            CREATE TABLE opencivicdata_billaction (id uuid PRIMARY KEY, bill_id varchar(45));
            CREATE TABLE opencivicdata_voteevent (id uuid PRIMARY KEY, legislative_session_id uuid);
            CREATE TABLE opencivicdata_personvote (id uuid PRIMARY KEY, vote_event_id uuid);
        """)
        n = 0
        for state, shapes in SHAPES.items():
            sid = str(uuid.uuid4())
            cur.execute("INSERT INTO opencivicdata_legislativesession VALUES (%s, %s)", (sid, JID.format(state)))
            for i, (word, primary) in enumerate(shapes):
                n += 1
                bill = f"ocd-bill/{state}-{i}"
                cur.execute("INSERT INTO opencivicdata_bill VALUES (%s, %s, '2026-01-01T00:00:00Z')", (bill, sid))
                cur.execute("INSERT INTO opencivicdata_billsponsorship VALUES (%s, %s, 'person', %s, %s, %s, NULL, NULL)",
                            (str(uuid.uuid4()), f"Member {n} O'Neil", primary, word, bill))
                cur.execute("INSERT INTO opencivicdata_billversion VALUES (%s, %s)", (str(uuid.uuid4()), bill))
                cur.execute("INSERT INTO opencivicdata_billaction VALUES (%s, %s)", (str(uuid.uuid4()), bill))
            ve = str(uuid.uuid4())
            cur.execute("INSERT INTO opencivicdata_voteevent VALUES (%s, %s)", (ve, sid))
            cur.execute("INSERT INTO opencivicdata_personvote VALUES (%s, %s)", (str(uuid.uuid4()), ve))
    monkeypatch.setattr(tool.base, "DATABASE_URL", f"{DSN} options=-csearch_path={SCHEMA}")
    yield c
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA {SCHEMA} CASCADE")
    c.close()


def snapshot(conn):
    with conn.cursor() as cur:
        out = {}
        for t in ("opencivicdata_billsponsorship", "opencivicdata_bill", "opencivicdata_billversion", "opencivicdata_billaction",
                  "opencivicdata_voteevent", "opencivicdata_personvote"):
            cur.execute(f"SELECT * FROM {SCHEMA}.{t} ORDER BY id")
            out[t] = cur.fetchall()
        return out


def by_state_word(conn):
    with conn.cursor() as cur:
        cur.execute(f"""SELECT right(left(s.jurisdiction_id, -11), 2), sp.classification, sp."primary", count(*)
                        FROM {SCHEMA}.opencivicdata_billsponsorship sp JOIN {SCHEMA}.opencivicdata_bill b ON b.id = sp.bill_id
                        JOIN {SCHEMA}.opencivicdata_legislativesession s ON s.id = b.legislative_session_id
                        GROUP BY 1, 2, 3 ORDER BY 1, 2, 3""")
        return cur.fetchall()


ALL = ["--states", "CA,IN,CO,NV"]
N = sum(CHANGED.values())


def commit_args(tmp_path, name="wb", expect=N, db_name=None):
    return [*ALL, "--commit", "--max-rows", str(N), "--expect-rows", str(expect), "--confirm-db", db_name or DB_NAME,
            "--list", str(tmp_path / name)]


DB_NAME = psycopg2.extensions.parse_dsn(DSN).get("dbname") if DSN else None


def test_a_trial_writes_nothing_and_prints_each_word_to_its_new_word(db, capsys):
    before = snapshot(db)
    tool.main(ALL)
    out = capsys.readouterr().out
    assert snapshot(db) == before
    assert f"rows to change: {N}" in out and "Trial: nothing written." in out
    assert "CA: 'author' (primary false) -> 'cosponsor': 2" in out and "IN: 'sponsor' (primary true) -> 'primary': 2" in out
    assert "TX" not in out  # not asked for


def test_the_commit_changes_classification_only_and_every_other_count_and_column_is_equal(db, tmp_path, capsys):
    before = snapshot(db)
    tool.main(commit_args(tmp_path))
    after = snapshot(db)
    assert "updated %d rows" % N in capsys.readouterr().out
    for table in before:
        if table != "opencivicdata_billsponsorship":
            assert after[table] == before[table], table  # bills (incl. updated_at), versions, actions, votes: identical
    # per sponsorship row: only column 4 (classification) may differ, and only as the rule says
    for b, a in zip(before["opencivicdata_billsponsorship"], after["opencivicdata_billsponsorship"]):
        assert b[:4] == a[:4] and b[5:] == a[5:]  # id, name, entity_type, primary, bill_id, organization_id, person_id
    assert [r for r in by_state_word(db)] == [
        ("ca", "cosponsor", False, 8), ("ca", "primary", True, 4),
        ("co", "cosponsor", False, 2), ("co", "primary", True, 3),
        ("in", "cosponsor", False, 4), ("in", "primary", True, 4),
        ("nv", "cosponsor", False, 1), ("nv", "primary", True, 2),
        ("tx", "cosponsor", False, 5), ("tx", "primary", True, 3)]
    assert sorted(os.listdir(tmp_path / "wb")) == ["sponsorships_before.csv", "undo.sql"]


def test_a_second_run_changes_nothing(db, tmp_path, capsys):
    tool.main(commit_args(tmp_path))
    capsys.readouterr()
    after_first = snapshot(db)
    tool.main(commit_args(tmp_path, "wb2", expect=0))
    assert "nothing to change" in capsys.readouterr().out
    assert snapshot(db) == after_first
    # a no-op way-back, so the task runner (which requires undo.sql of a successful commit run) ends the second run green

    assert "UPDATE" not in (tmp_path / "wb2" / "undo.sql").read_text()
    assert (tmp_path / "wb2" / "sponsorships_before.csv").read_text().splitlines() == ["id,bill_id,name,old_word,primary"]


def test_the_undo_file_puts_the_original_words_back_exactly(db, tmp_path):
    before = snapshot(db)
    tool.main(commit_args(tmp_path))
    assert snapshot(db) != before
    with db.cursor() as cur:
        cur.execute(f"SET search_path TO {SCHEMA}")
        cur.execute((tmp_path / "wb" / "undo.sql").read_text())
    assert snapshot(db) == before


def test_a_count_that_moves_aborts_and_rolls_back_everything_and_prints_both(db, tmp_path):
    """A trigger makes the update delete an action (stands in for any side effect): the run must abort, nothing written."""
    with db.cursor() as cur:
        cur.execute(f"""CREATE FUNCTION {SCHEMA}.eat() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN
            DELETE FROM {SCHEMA}.opencivicdata_billaction WHERE bill_id = NEW.bill_id; RETURN NEW; END $$;
            CREATE TRIGGER t BEFORE UPDATE ON {SCHEMA}.opencivicdata_billsponsorship FOR EACH ROW EXECUTE FUNCTION {SCHEMA}.eat()""")
    before = snapshot(db)
    with pytest.raises(SystemExit) as err:
        tool.main(commit_args(tmp_path))
    assert "actions:" in str(err.value) and "counts before" in str(err.value) and "counts after" in str(err.value)
    assert snapshot(db) == before and not (tmp_path / "wb").exists()


@pytest.mark.parametrize("kwargs,text", [({"expect": N + 1}, "--expect-rows"), ({"db_name": "other"}, "--confirm-db")])
def test_a_wrong_expected_count_or_database_name_writes_nothing(db, tmp_path, kwargs, text):
    before = snapshot(db)
    with pytest.raises(SystemExit) as err:
        tool.main(commit_args(tmp_path, **kwargs))
    assert text in str(err.value) and snapshot(db) == before


def test_a_row_changed_after_the_plan_aborts(db, tmp_path, monkeypatch):
    real_plan = tool.plan

    def plan_then_edit(rows, rule):
        out = real_plan(rows, rule)
        with db.cursor() as cur:  # another session changes one planned row between the plan and the commit
            cur.execute(f"UPDATE {SCHEMA}.opencivicdata_billsponsorship SET name = 'Someone Else' WHERE id = %s::uuid", (rows[0][0],))
        return out
    monkeypatch.setattr(tool, "plan", plan_then_edit)
    before = snapshot(db)
    with pytest.raises(SystemExit) as err:
        tool.main(commit_args(tmp_path))
    assert "changed or vanished" in str(err.value)
    assert [r[4] for r in snapshot(db)["opencivicdata_billsponsorship"]] == [r[4] for r in before["opencivicdata_billsponsorship"]]
