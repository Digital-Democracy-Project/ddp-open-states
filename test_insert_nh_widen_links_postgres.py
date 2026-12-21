"""OPEN-1774 follow-up: insert-nh-widen-links.py's write path on a REAL PostgreSQL (opt-in). The stand-in database of
test_insert_nh_widen_links.py does not check types or place rows, so it could not see two defects of the merged tool:
`uuid = text` ("operator does not exist": the id lists were sent as text) and heap order (a later row landing on an earlier page).

Set OPEN1774_TEST_DB to a libpq connection string for a scratch PostgreSQL database you may create a schema in (any
throwaway Postgres 14+; on this Mac the test VM only: `DOCKER_HOST=unix:///Volumes/DDP-HOT/colima/test/docker.sock docker run
-d --name open1774-pg -e POSTGRES_PASSWORD=x -p 127.0.0.1:55432:5432 postgres:16`, then
OPEN1774_TEST_DB='host=127.0.0.1 port=55432 user=postgres password=x dbname=postgres'). The test makes the schema
open1774_t with minimal copies of the tables the tool touches, and drops it at the end. Without the variable the tests skip."""
import importlib.util
import os
import random
import uuid

import pytest

psycopg2 = pytest.importorskip("psycopg2")
pytest.importorskip("openstates.scrape")

DSN = os.environ.get("OPEN1774_TEST_DB")
pytestmark = pytest.mark.skipif(not DSN, reason="set OPEN1774_TEST_DB to a scratch PostgreSQL database")

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("widen_pg", os.path.join(HERE, "insert-nh-widen-links.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

NH = "ocd-jurisdiction/country:us/state:nh/government"
SCHEMA = "open1774_t"
NEW_URL = "https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?sy=2026&v=HI&id=22782026&txtFormat=pdf"


@pytest.fixture()
def conn():
    c = psycopg2.connect(DSN)
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA IF EXISTS {SCHEMA} CASCADE; CREATE SCHEMA {SCHEMA}; SET search_path TO {SCHEMA}")
        cur.execute("""
            CREATE TABLE opencivicdata_legislativesession (id uuid PRIMARY KEY, jurisdiction_id text);
            CREATE TABLE opencivicdata_bill (id uuid PRIMARY KEY, legislative_session_id uuid);
            CREATE TABLE opencivicdata_voteevent (id uuid PRIMARY KEY, legislative_session_id uuid);
            CREATE TABLE opencivicdata_personvote (id uuid PRIMARY KEY, vote_event_id uuid);
            CREATE TABLE opencivicdata_billaction (id uuid PRIMARY KEY, bill_id uuid);
            CREATE TABLE ddp_bill_version_document (id uuid PRIMARY KEY, source_url text);
            CREATE TABLE opencivicdata_billversion (id uuid PRIMARY KEY, bill_id uuid);
            CREATE TABLE opencivicdata_billversionlink (id uuid PRIMARY KEY, media_type text, url text, version_id uuid);
            CREATE TABLE opencivicdata_searchablebill (id serial PRIMARY KEY, version_link_id uuid);
        """)
    yield c
    c.rollback()  # a read left open would hold the schema's locks
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA {SCHEMA} CASCADE")
    c.close()


def make_versions(conn, n, churn):
    """n bills with one version and one old link each, on a link table filled dense and vacuumed so that pages carry small
    gaps in the free-space map (what churn from earlier runs leaves). Returns the plan's `chosen` list."""
    rnd = random.Random(7)
    sess, chosen = str(uuid.uuid4()), []
    with conn.cursor() as cur:
        cur.execute("INSERT INTO opencivicdata_legislativesession VALUES (%s, %s)", (sess, NH))
        for i in range(n):
            bill, version = str(uuid.uuid4()), str(uuid.uuid4())
            old = [(str(uuid.uuid4()), "application/pdf", "o" * rnd.randint(30, 150)) for _ in range(rnd.randint(1, 3))]
            cur.execute("INSERT INTO opencivicdata_bill VALUES (%s, %s)", (bill, sess))
            cur.execute("INSERT INTO opencivicdata_billversion VALUES (%s, %s)", (version, bill))
            for lid, media, url in old:
                cur.execute("INSERT INTO opencivicdata_billversionlink VALUES (%s, %s, %s, %s)", (lid, media, url, version))
            chosen.append(dict(bill=dict(identifier=f"HB {i}"), version=dict(id=version), url=NEW_URL + f"&n={i}",
                               old=[dict(id=lid, media_type=m, url=u) for lid, m, u in old]))
        if churn:  # after the versions' own rows, so the gaps are the filler's page ends
            for _ in range(1500):  # dense filler rows of every size, so the pages end with gaps of every size
                cur.execute("INSERT INTO opencivicdata_billversionlink VALUES (%s, 'application/pdf', %s, %s)",
                            (str(uuid.uuid4()), "x" * rnd.randint(30, 500), str(uuid.uuid4())))
            cur.execute("VACUUM opencivicdata_billversionlink")
        for c in chosen:  # the plan's own rule: a version's old links in the table's physical order
            cur.execute("SELECT id, media_type, url FROM opencivicdata_billversionlink WHERE version_id = %s ORDER BY ctid",
                        (c["version"]["id"],))
            c["old"] = [dict(id=i, media_type=m, url=u) for i, m, u in cur.fetchall()]
    return chosen


def read_back(conn, chosen, sql):
    with conn.cursor() as cur:
        cur.execute(sql, ([c["version"]["id"] for c in chosen],))
        out = {}
        for vid, lid, media, url in cur.fetchall():
            out.setdefault(vid, []).append((media, url))
    conn.rollback()
    return out


def run_commit(conn, chosen, tmp_path):
    conn.autocommit = False
    return tool.commit(conn, dict(chosen=chosen), NH, str(tmp_path / "wayback"))


def test_commit_runs_on_real_postgres_and_puts_the_new_link_first(conn, tmp_path):
    # the merged tool stopped at its first statement here with "operator does not exist: uuid = text"
    chosen = make_versions(conn, 5, churn=False)
    before = run_commit(conn, chosen, tmp_path)
    assert before["versions"] == 5 and before["links"] == sum(len(c["old"]) for c in chosen)  # the run's own count statements ran
    for sql in (tool.CURRENT_LINKS_SQL, tool.UNORDERED_LINKS_SQL):
        got = read_back(conn, chosen, sql)
        for c in chosen:
            assert got[c["version"]["id"]] == [("application/pdf", c["url"])] + [(ln["media_type"], ln["url"]) for ln in c["old"]]
    assert (tmp_path / "wayback" / "undo.sql").exists()


def test_a_refused_link_row_on_real_postgres_writes_nothing(conn, tmp_path):
    chosen = make_versions(conn, 3, churn=False)
    with conn.cursor() as cur:  # a searchablebill row points at an old link: the run must refuse (REFERENCED_SQL, uuid[] compare)
        cur.execute("INSERT INTO opencivicdata_searchablebill (version_link_id) VALUES (%s)", (chosen[0]["old"][0]["id"],))
    conn.autocommit = False
    with pytest.raises(SystemExit, match="referenced"):
        tool.commit(conn, dict(chosen=chosen), NH, str(tmp_path / "wayback"))
    conn.rollback()
    conn.autocommit = True
    assert [r for r in read_back(conn, chosen, tool.CURRENT_LINKS_SQL).values()][0][0][1] == chosen[0]["old"][0]["url"]
    assert not (tmp_path / "wayback").exists()


def test_new_link_first_holds_when_the_table_has_gaps_on_earlier_pages(conn, tmp_path):
    # a plain insert of new-then-old rows on this table puts some old row on an earlier page than the new one (the merged tool's
    # guard then aborted the run, 4 of 9 times on the NH copy); insert_in_order reads each ctid and re-inserts the version
    chosen = make_versions(conn, 300, churn=True)
    conn.autocommit = False
    with conn.cursor() as cur:
        misplaced = 0
        for c in chosen[:150]:  # the setup check: plain inserts DO land out of order here (rolled back below)
            cur.execute(tool.DELETE_LINK_SQL, ([ln["id"] for ln in c["old"]],))
            ids = [str(uuid.uuid4()) for _ in range(len(c["old"]) + 1)]
            rows = [(ids[0], "application/pdf", c["url"])] + [(i, ln["media_type"], ln["url"]) for i, ln in zip(ids[1:], c["old"])]
            for r in rows:
                cur.execute(tool.INSERT_LINK_SQL, (*r, c["version"]["id"]))
            cur.execute(tool.CURRENT_LINKS_SQL, ([c["version"]["id"]],))
            misplaced += [r[1] for r in cur.fetchall()] != ids
    conn.rollback()
    assert misplaced > 0, "the test table no longer makes a plain insert land out of order: the test proves nothing"
    run_commit(conn, chosen, tmp_path)
    for sql in (tool.CURRENT_LINKS_SQL, tool.UNORDERED_LINKS_SQL):
        got = read_back(conn, chosen, sql)
        for c in chosen:
            assert got[c["version"]["id"]] == [("application/pdf", c["url"])] + [(ln["media_type"], ln["url"]) for ln in c["old"]]
