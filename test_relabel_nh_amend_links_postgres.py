"""OPEN-1790: relabel-nh-amend-links.py on a REAL PostgreSQL (opt-in). The stand-in database of test_relabel_nh_amend_links.py cannot
see the WHERE itself or the `uuid[]` casts (OPEN-1774's merged tool failed on `uuid = text` where its stand-in passed), and it cannot
see what an UPDATE does to a row's physical place.

Set OPEN1790_TEST_DB to a libpq connection string for a scratch PostgreSQL database you may create a schema in (any throwaway
Postgres 14+; on this Mac the test VM only: `DOCKER_HOST=unix:///Volumes/DDP-HOT/colima/test/docker.sock docker run -d --name
open1790-pg -e POSTGRES_PASSWORD=x -p 127.0.0.1:55433:5432 postgres:16`, then
OPEN1790_TEST_DB='host=127.0.0.1 port=55433 user=postgres password=x dbname=postgres'). The test makes the schema open1790_t with
minimal copies of the tables the tool reads or writes and drops it at the end. Without the variable the tests skip."""
import importlib.util
import os
import uuid

import pytest

psycopg2 = pytest.importorskip("psycopg2")
pytest.importorskip("openstates.scrape")

DSN = os.environ.get("OPEN1790_TEST_DB")
pytestmark = pytest.mark.skipif(not DSN, reason="set OPEN1790_TEST_DB to a scratch PostgreSQL database")

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("relabel_pg", os.path.join(HERE, "relabel-nh-amend-links.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

NH = "ocd-jurisdiction/country:us/state:nh/government"
MO = "ocd-jurisdiction/country:us/state:mo/government"
SCHEMA = "open1790_t"
AMEND = "https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?sy=2026&txtFormat=amend&id=2026-{:04d}h"
PDF, HTML = "application/pdf", "text/html"
STAMP = "2026-01-01 00:00:00+00"


@pytest.fixture()
def conn():
    c = psycopg2.connect(DSN)
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA IF EXISTS {SCHEMA} CASCADE; CREATE SCHEMA {SCHEMA}; SET search_path TO {SCHEMA}")
        cur.execute("""
            CREATE TABLE opencivicdata_legislativesession (id uuid PRIMARY KEY, jurisdiction_id text, identifier text);
            CREATE TABLE opencivicdata_bill (id uuid PRIMARY KEY, identifier text, legislative_session_id uuid, updated_at timestamptz);
            CREATE TABLE opencivicdata_voteevent (id uuid PRIMARY KEY, legislative_session_id uuid);
            CREATE TABLE opencivicdata_personvote (id uuid PRIMARY KEY, vote_event_id uuid);
            CREATE TABLE opencivicdata_billaction (id uuid PRIMARY KEY, bill_id uuid);
            CREATE TABLE opencivicdata_billsponsorship (id uuid PRIMARY KEY, bill_id uuid);
            CREATE TABLE ddp_bill_version_document (id serial PRIMARY KEY, source_url text);
            CREATE TABLE opencivicdata_billversion (id uuid PRIMARY KEY, bill_id uuid);
            CREATE TABLE opencivicdata_billversionlink (id uuid PRIMARY KEY, media_type varchar(100), url varchar(2000), version_id uuid);
        """)
    yield c
    c.rollback()
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute(f"DROP SCHEMA {SCHEMA} CASCADE")
    c.close()


def make(conn, n=40):
    """n NH 2026 amend links (pdf), one per version, plus rows that must NOT change; returns (ids to relabel, ids that must not change)."""
    mine, keep = [], {}
    with conn.cursor() as cur:
        sessions = {}
        for jur, ident in ((NH, "2026"), (NH, "2025"), (MO, "2026")):
            sessions[(jur, ident)] = str(uuid.uuid4())
            cur.execute("INSERT INTO opencivicdata_legislativesession VALUES (%s, %s, %s)", (sessions[(jur, ident)], jur, ident))

        def add(sess, url, media, label, n_links=1):
            bill, version = str(uuid.uuid4()), str(uuid.uuid4())
            cur.execute("INSERT INTO opencivicdata_bill VALUES (%s, %s, %s, %s)", (bill, label, sessions[sess], STAMP))
            cur.execute("INSERT INTO opencivicdata_billversion VALUES (%s, %s)", (version, bill))
            cur.execute("INSERT INTO opencivicdata_billaction VALUES (%s, %s)", (str(uuid.uuid4()), bill))
            out = []
            for k in range(n_links):
                lid = str(uuid.uuid4())
                cur.execute("INSERT INTO opencivicdata_billversionlink VALUES (%s, %s, %s, %s)", (lid, media, url + ("" if k == 0 else "&k=%d" % k), version))
                out.append(lid)
            return out

        for i in range(n):
            mine += add((NH, "2026"), AMEND.format(i), PDF, f"HB {i}")
        keep["mo"] = add((MO, "2026"), AMEND.format(1), PDF, "MO 1")  # another state's amend link
        keep["nh2025"] = add((NH, "2025"), AMEND.format(2), PDF, "HB 2025")  # NH 2025
        keep["html"] = add((NH, "2026"), AMEND.format(3), HTML, "HB html")  # already text/html
        keep["pdfaspx"] = add((NH, "2026"), "https://gc.nh.gov/bill_Status/pdf.aspx?id=9&q=billVersion", PDF, "HB pdfaspx")
        keep["otherhost"] = add((NH, "2026"), "https://example.org/x?txtFormat=amend", PDF, "HB host")
        keep["amendment_word"] = add((NH, "2026"), AMEND.format(4).replace("txtFormat=amend&", "txtFormat=amendment&"), PDF, "HB w")
        keep["notparam"] = add((NH, "2026"), AMEND.format(5).replace("&txtFormat=amend", "&nottxtFormat=amend").replace("?sy", "?xsy"), PDF, "HB np")
        keep["tail"] = add((NH, "2026"), AMEND.format(6).replace("txtFormat=amend&", "txtFormat=amend2&"), PDF, "HB tail")
        keep["billtext"] = add((NH, "2026"), "https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?sy=2026&v=HI&id=1&txtFormat=pdf", PDF, "HB bt")
        cur.execute("INSERT INTO ddp_bill_version_document (source_url) VALUES ('https://gc.nh.gov/a'), ('https://gc.nh.gov/b')")
    return mine, keep


def snapshot(conn):
    with conn.cursor() as cur:
        out = {}
        for t in ("opencivicdata_billversionlink", "opencivicdata_bill", "opencivicdata_billversion", "opencivicdata_billaction",
                  "ddp_bill_version_document"):
            cur.execute(f"SELECT t::text FROM {t} t ORDER BY 1")
            out[t] = [r[0] for r in cur.fetchall()]
    conn.rollback()
    return out


def media(conn, ids):
    with conn.cursor() as cur:
        cur.execute("SELECT id::text, media_type FROM opencivicdata_billversionlink WHERE id = ANY(%s::uuid[])", (ids,))
        out = dict(cur.fetchall())
    conn.rollback()
    return out


def planned(conn):
    conn.autocommit = False
    with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
        cur.execute(tool.PLAN_SQL, (NH, "2026"))
        p = tool.plan([dict(r) for r in cur.fetchall()])
    conn.rollback()
    return p


def do_commit(conn, p, tmp_path, name="wb"):
    conn.autocommit = False
    return tool.commit(conn, p, NH, str(tmp_path / name))


def test_the_plan_matches_exactly_the_nh_2026_pdf_amend_links(conn):
    mine, keep = make(conn)
    p = planned(conn)
    assert sorted(str(r["id"]) for r in p["rows"]) == sorted(mine)  # not another state, NH 2025, text/html, pdf.aspx, other host
    assert p["others"] == 0 and p["with_document"] == 0 and p["versions"] == len(mine)


def test_commit_on_real_postgres_changes_only_media_type_of_those_rows(conn, tmp_path):
    mine, keep = make(conn)
    before_all = snapshot(conn)
    p = planned(conn)
    do_commit(conn, p, tmp_path)
    after_all = snapshot(conn)
    got = media(conn, mine)
    assert set(got.values()) == {HTML} and len(got) == len(mine)
    for k, ids in keep.items():  # a row that must not change
        assert media(conn, ids) == {i: (HTML if k == "html" else PDF) for i in ids}, k
    # every table but the link table is identical (bills.updated_at included: the whole bill row text is compared)
    for t in ("opencivicdata_bill", "opencivicdata_billversion", "opencivicdata_billaction", "ddp_bill_version_document"):
        assert after_all[t] == before_all[t], t
    # the link rows differ only in the media type: same ids, versions and addresses
    strip = lambda rows: sorted(r.replace(PDF, "X").replace(HTML, "X") for r in rows)  # noqa: E731
    assert strip(after_all["opencivicdata_billversionlink"]) == strip(before_all["opencivicdata_billversionlink"])
    assert (tmp_path / "wb" / "undo.sql").exists()


def test_the_plan_flags_a_link_whose_address_already_has_a_document(conn):
    mine, keep = make(conn)  # (main() aborts on the flag: see the stand-in test; here the real EXISTS subquery is proven)
    with conn.cursor() as cur:
        cur.execute("INSERT INTO ddp_bill_version_document (source_url) SELECT url FROM opencivicdata_billversionlink WHERE id = %s", (mine[0],))
    p = planned(conn)
    assert p["with_document"] == 1 and [str(r["id"]) for r in p["rows"] if r["has_document"]] == [mine[0]]


def test_second_run_changes_nothing(conn, tmp_path):
    make(conn)
    do_commit(conn, planned(conn), tmp_path)
    snap = snapshot(conn)
    assert planned(conn)["rows"] == []
    assert snapshot(conn) == snap


def test_undo_sql_restores_exactly_and_is_one_transaction(conn, tmp_path):
    mine, keep = make(conn)
    before_all = snapshot(conn)
    do_commit(conn, planned(conn), tmp_path)
    assert snapshot(conn) != before_all
    sql = (tmp_path / "wb" / "undo.sql").read_text()
    assert sql.count("BEGIN;") == 1 and sql.strip().endswith("COMMIT;")
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute(sql)
    assert snapshot(conn) == before_all
    # the way-back is for same-day use; run twice it changes nothing more
    with conn.cursor() as cur:
        cur.execute(sql)
    assert snapshot(conn) == before_all


def test_an_unexpected_count_difference_aborts_and_rolls_back(conn, tmp_path, monkeypatch):
    mine, keep = make(conn)
    before_all = snapshot(conn)
    # a wrongly written UPDATE that also removes an action row (a data-modifying CTE in front of the same UPDATE): the counts catch it
    monkeypatch.setattr(tool, "UPDATE_SQL", "WITH d AS (DELETE FROM opencivicdata_billaction WHERE id IN "
                        "(SELECT id FROM opencivicdata_billaction LIMIT 1) RETURNING 1) " + tool.UPDATE_SQL)
    p = planned(conn)
    with pytest.raises(SystemExit, match=r"actions: \d+ -> \d+"):
        do_commit(conn, p, tmp_path)
    conn.rollback()
    assert snapshot(conn) == before_all and not (tmp_path / "wb").exists() and not (tmp_path / "wb.partial").exists()


def test_a_version_with_a_second_link_is_refused_on_real_postgres(conn, tmp_path):
    mine, keep = make(conn)
    with conn.cursor() as cur:  # a second link appears on the first version before the commit
        cur.execute("SELECT version_id FROM opencivicdata_billversionlink WHERE id = %s", (mine[0],))
        vid = cur.fetchone()[0]
        cur.execute("INSERT INTO opencivicdata_billversionlink VALUES (%s, %s, %s, %s)", (str(uuid.uuid4()), PDF, "https://gc.nh.gov/z", vid))
    p = planned(conn)
    assert p["others"] == 1
    with pytest.raises(SystemExit, match="another link"):
        do_commit(conn, p, tmp_path)
    conn.rollback()
    assert set(media(conn, mine).values()) == {PDF}


def test_the_row_order_of_a_version_is_not_in_play_one_link_per_version(conn, tmp_path):
    # an UPDATE writes a new row version (it can move on the page), so the guard is that each version holds this one link only:
    # read every touched version back the way api-v3 does (no ORDER BY) and see exactly one row, the relabelled one
    mine, keep = make(conn)
    do_commit(conn, planned(conn), tmp_path)
    with conn.cursor() as cur:
        cur.execute("SELECT version_id, count(*), min(media_type) FROM opencivicdata_billversionlink WHERE id = ANY(%s::uuid[]) "
                    "GROUP BY version_id", (mine,))
        rows = cur.fetchall()
        cur.execute("SELECT count(*) FROM opencivicdata_billversionlink WHERE version_id IN (SELECT version_id FROM "
                    "opencivicdata_billversionlink WHERE id = ANY(%s::uuid[]))", (mine,))
        total = cur.fetchone()[0]
    conn.rollback()
    assert len(rows) == len(mine) and all(c == 1 and m == HTML for _, c, m in rows) and total == len(mine)
