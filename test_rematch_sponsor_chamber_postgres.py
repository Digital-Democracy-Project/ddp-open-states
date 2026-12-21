"""OPEN-1792: rematch-sponsor-chamber.py on a REAL PostgreSQL (opt-in), with core's own schema (its migrations), its own models
and its own importer rule, as test_fix_sponsor_words_postgres.py does for #813: a stand-in database does not check `uuid = text`
casts (OPEN-1774's lesson) or run a real transaction, and the tool's rule is core's method, so core must be importable.

Set OPEN1792_TEST_DB to a libpq URL of a PostGIS server where you may create and drop a database (any throwaway Postgres+PostGIS
16; on this Mac the test VM only: `DOCKER_HOST=unix:///Volumes/DDP-HOT/colima/test/docker.sock docker run -d --name open1792-db
-e POSTGRES_USER=test -e POSTGRES_PASSWORD=test postgis/postgis:16-3.4`), for example
OPEN1792_TEST_DB=postgres://test:test@open1792-db/postgres . The test creates the database `open1792_t`, runs core's migrations
in it and drops it at the end. Without the variable the tests skip. `openstates-core` with OPEN-1792 must be importable."""
import importlib.util
import os
import uuid
from urllib.parse import urlparse

import pytest

psycopg2 = pytest.importorskip("psycopg2")
openstates = pytest.importorskip("openstates")  # core's models need Django configured first: imported inside the fixtures


def core_has_the_rule():
    path = os.path.join(os.path.dirname(openstates.__file__), "importers", "bills.py")
    return "_resolve_sponsor_in_bill_chamber" in open(path).read()


ADMIN = os.environ.get("OPEN1792_TEST_DB")
pytestmark = [
    pytest.mark.skipif(not ADMIN, reason="set OPEN1792_TEST_DB to a PostGIS server's URL"),
    pytest.mark.skipif(not core_has_the_rule(), reason="this openstates-core does not carry OPEN-1792"),
]

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("rematch_pg", os.path.join(HERE, "rematch-sponsor-chamber.py"))
tool = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tool)

DBNAME = "open1792_t"
JID = "ocd-jurisdiction/country:us/state:nc/government"
OTHER_JID = "ocd-jurisdiction/country:us/state:sc/government"
CURRENT = {"title": "Member", "district": "1"}


def url_for(dbname):
    p = urlparse(ADMIN)
    return p._replace(path="/" + dbname).geturl()


@pytest.fixture(scope="module")
def django_db():
    admin = psycopg2.connect(ADMIN)
    admin.autocommit = True
    with admin.cursor() as cur:
        cur.execute(f"DROP DATABASE IF EXISTS {DBNAME}")
        cur.execute(f"CREATE DATABASE {DBNAME}")
    url = url_for(DBNAME)
    c = psycopg2.connect(url)
    c.autocommit = True
    with c.cursor() as cur:
        cur.execute("CREATE EXTENSION IF NOT EXISTS postgis")
    c.close()
    os.environ["DATABASE_URL"] = url
    from openstates.utils.django import init_django
    init_django()
    from django.core.management import call_command
    call_command("migrate", verbosity=0)
    yield url
    from django.db import connection
    connection.close()
    with admin.cursor() as cur:
        cur.execute(f"DROP DATABASE {DBNAME}")
    admin.close()


@pytest.fixture()
def db(django_db, monkeypatch):
    """Seeds North Carolina (and a South Carolina control) through core's models; yields a psycopg2 connection."""
    from django.db import connection
    from openstates.data.models import (Division, Jurisdiction, Organization, Person, Bill, BillSponsorship, BillAction,
                                        BillVersion, VoteEvent, PersonVote)
    with connection.cursor() as cur:
        cur.execute("SET default_transaction_read_only = off")  # the tool turns it on for this same connection
        cur.execute("TRUNCATE opencivicdata_division, opencivicdata_jurisdiction, opencivicdata_person CASCADE")
    Division.objects.create(id="ocd-division/country:us", name="USA")
    seeded = {}
    for jid in (JID, OTHER_JID):
        j = Jurisdiction.objects.create(id=jid, division_id="ocd-division/country:us", name=jid[-14:])
        session = j.legislative_sessions.create(name="2025", identifier="2025", start_date="2025-01-15", end_date="2026-12-31")
        upper = Organization.objects.create(name="Senate", classification="upper", jurisdiction=j)
        lower = Organization.objects.create(name="House", classification="lower", jurisdiction=j)
        seeded[jid] = (j, session, upper, lower)

    def member(org, name, current=True):
        p = Person.objects.create(name=name, family_name=name.split()[-1], current_role=CURRENT if current else None)
        p.memberships.create(organization=org, start_date="2025-01-15")
        return p

    ids = {}
    for jid in (JID, OTHER_JID):
        j, session, upper, lower = seeded[jid]
        # the real shapes: one senator and three representatives named Smith; one of each named Johnson; two senators Jones
        ids[jid] = {
            "kandie": member(upper, "Kandie Smith"), "carson": member(lower, "Carson Smith"),
            "charles": member(lower, "Charles Smith"), "patricia": member(lower, "Patricia Smith"),
            "jake": member(lower, "Jake Johnson"), "todd": member(upper, "Todd Johnson"),
            "dana": member(upper, "Dana Jones"), "dee": member(upper, "Dee Jones"), "abe": member(lower, "Abe Jones"),
            "zed": member(lower, "Zed Quill"),
        }
    n = 0
    for jid in (JID, OTHER_JID):
        j, session, upper, lower = seeded[jid]
        for chamber, org, names in (
            ("S", upper, ["Smith"] * 3 + ["Johnson", "Jones", "Quill", "Nobody"]),
            ("H", lower, ["Smith", "Johnson", "Johnson", "Jones", "Quill"]),
        ):
            for name in names:
                n += 1
                bill = Bill.objects.create(id=f"ocd-bill/{uuid.uuid4()}", legislative_session=session,
                                           identifier=f"{chamber} {n}", title="A bill", from_organization=org)
                BillSponsorship.objects.create(bill=bill, name=name, entity_type="person", primary=True, classification="primary")
                BillAction.objects.create(bill=bill, organization=org, description="Filed", date="2025-02-01", order=1)
                BillVersion.objects.create(bill=bill, note="v1", date="2025-02-01")
                ve = VoteEvent.objects.create(id=f"ocd-vote/{uuid.uuid4()}", legislative_session=session, bill=bill, organization=org,
                                              motion_text="m", start_date="2025-03-01", result="pass")
                PersonVote.objects.create(vote_event=ve, option="yes", voter_name=name)
        # a committee sponsor and an already-resolved sponsor: never touched
        bill = Bill.objects.create(id=f"ocd-bill/{uuid.uuid4()}", legislative_session=session, identifier="H 999", title="t",
                                   from_organization=lower)
        BillSponsorship.objects.create(bill=bill, name="Rules", entity_type="organization", primary=True, classification="primary")
        BillSponsorship.objects.create(bill=bill, name="Jake Johnson", entity_type="person", primary=False,
                                       classification="cosponsor", person=ids[jid]["jake"])
    monkeypatch.setattr(tool.base, "DATABASE_URL", django_db)
    c = psycopg2.connect(django_db)
    c.autocommit = True
    yield c, ids
    c.close()


def snapshot(conn):
    with conn.cursor() as cur:
        out = {}
        for t in ("opencivicdata_billsponsorship", "opencivicdata_bill", "opencivicdata_billversion", "opencivicdata_billaction",
                  "opencivicdata_voteevent", "opencivicdata_personvote"):
            cur.execute(f"SELECT * FROM {t} ORDER BY id")
            out[t] = cur.fetchall()
        return out


def sponsors(conn, state="nc"):
    """{(chamber letter, name): [person name or None, ...]} for the person-type sponsors of the state."""
    with conn.cursor() as cur:
        cur.execute("""SELECT left(b.identifier, 1), sp.name, p.name FROM opencivicdata_billsponsorship sp
                       JOIN opencivicdata_bill b ON b.id = sp.bill_id
                       JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
                       LEFT JOIN opencivicdata_person p ON p.id = sp.person_id
                       WHERE s.jurisdiction_id LIKE %s AND sp.entity_type = 'person' ORDER BY 1, 2, 3""", (f"%state:{state}/%",))
        out = {}
        for ch, name, person in cur.fetchall():
            out.setdefault((ch, name), []).append(person)
        return out


def commit_args(tmp_path, n, name="wb", db_name=DBNAME):
    return ["--state", "NC", "--commit", "--max-rows", str(n), "--expect-rows", str(n), "--confirm-db", db_name,
            "--list", str(tmp_path / name)]


def trial_n(db, capsys):
    tool.main(["--state", "NC"])
    out = capsys.readouterr().out
    return int(out.split("rows to change: ")[1].split(" ")[0]), out


def test_a_trial_writes_nothing_and_says_who_each_name_resolves_to_or_why_not(db, capsys):
    conn, ids = db
    before = snapshot(conn)
    n, out = trial_n(db, capsys)
    assert snapshot(conn) == before
    assert "Trial: nothing written." in out
    # S Smith x3, S Johnson, S Quill?, H Johnson x2, H Jones, H Quill?: Quill and the full-name row resolve by the plain lookup
    assert "'Smith': 3 rows resolves to Kandie Smith" in out
    assert "'Johnson': 1 rows resolves to Todd Johnson" in out
    assert "'Johnson': 2 rows resolves to Jake Johnson" in out
    assert "'Smith': 1 rows stays blank: 3 lower members fit the name" in out
    assert "'Jones': 1 rows stays blank: 2 upper members fit the name" in out
    assert "'Nobody': 1 rows not touched: no member of the session fits the name" in out
    assert "'Quill': 1 rows not touched: the plain session lookup already resolves it" in out
    assert n == 3 + 1 + 2 + 1  # S Smith x3, S Johnson, H Johnson x2, H Jones (one representative Jones)


def test_the_tool_sets_the_person_and_only_the_person_then_a_second_run_changes_nothing(db, tmp_path, capsys):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    before = snapshot(conn)
    tool.main(commit_args(tmp_path, n))
    out = capsys.readouterr().out
    after = snapshot(conn)
    # every table but the sponsorships is byte-for-byte equal (bills.updated_at included), and only person_id moved there
    for t in before:
        if t != "opencivicdata_billsponsorship":
            assert after[t] == before[t], t
    cols = ["id", "name", "entity_type", "primary", "classification", "bill_id", "organization_id", "person_id"]
    with conn.cursor() as cur:
        cur.execute("SELECT column_name FROM information_schema.columns WHERE table_name = 'opencivicdata_billsponsorship' "
                    "ORDER BY ordinal_position")
        cols = [r[0] for r in cur.fetchall()]
    pid = cols.index("person_id")
    moved = 0
    for b, a in zip(before["opencivicdata_billsponsorship"], after["opencivicdata_billsponsorship"]):
        assert [x for i, x in enumerate(b) if i != pid] == [x for i, x in enumerate(a) if i != pid]
        moved += b[pid] != a[pid]
    assert moved == n and f"updated {n} rows" in out
    got = sponsors(conn)
    assert got[("S", "Smith")] == ["Kandie Smith"] * 3 and got[("H", "Smith")] == [None]
    assert got[("S", "Johnson")] == ["Todd Johnson"] and got[("S", "Jones")] == [None]
    # the South Carolina control is not touched
    assert sponsors(conn, "sc")[("S", "Smith")] == [None] * 3
    # a second run: nothing to change, nothing written, a no-op way-back so a task runner ends green
    n2, _ = trial_n(db, capsys)
    assert n2 == 0
    snap = snapshot(conn)
    tool.main(commit_args(tmp_path, 0, name="wb2"))
    assert "nothing to change" in capsys.readouterr().out and snapshot(conn) == snap
    assert (tmp_path / "wb2" / "undo.sql").exists()


def test_undo_sql_puts_every_person_back_and_nothing_else(db, tmp_path, capsys):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    before = snapshot(conn)
    tool.main(commit_args(tmp_path, n))
    capsys.readouterr()
    assert snapshot(conn) != before
    wb = tmp_path / "wb"
    assert len((wb / "sponsorships_before.csv").read_text().splitlines()) == n + 1
    with conn.cursor() as cur:
        cur.execute((wb / "undo.sql").read_text())
    assert snapshot(conn) == before  # the round trip: the database is as it was


def test_the_undo_leaves_a_row_that_holds_another_person_now(db, tmp_path, capsys):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    tool.main(commit_args(tmp_path, n))
    capsys.readouterr()
    with conn.cursor() as cur:
        cur.execute("UPDATE opencivicdata_billsponsorship SET person_id = %s WHERE name = 'Smith' AND person_id = %s",
                    (ids[JID]["carson"].id, ids[JID]["kandie"].id))
        cur.execute((tmp_path / "wb" / "undo.sql").read_text())
        cur.execute("SELECT count(*) FROM opencivicdata_billsponsorship WHERE person_id = %s", (ids[JID]["carson"].id,))
        assert cur.fetchone()[0] >= 1  # a later change is not undone


def test_wrong_expect_cap_or_database_name_writes_nothing(db, tmp_path, capsys):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    before = snapshot(conn)
    for argv in (commit_args(tmp_path, n, "a")[:6] + [str(n + 1)] + commit_args(tmp_path, n, "a")[7:],
                 ["--state", "NC", "--commit", "--max-rows", str(n - 1), "--expect-rows", str(n), "--confirm-db", DBNAME,
                  "--list", str(tmp_path / "b")],
                 commit_args(tmp_path, n, "c", db_name="other")):
        with pytest.raises(SystemExit):
            tool.main(argv)
    assert snapshot(conn) == before


def test_a_row_that_changed_since_the_plan_aborts_the_run(db, tmp_path, capsys, monkeypatch):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    real = tool.decide

    def decide_then_someone_writes(rows, jurisdiction):
        out = real(rows, jurisdiction)
        with conn.cursor() as cur:
            cur.execute("UPDATE opencivicdata_billsponsorship SET person_id = %s WHERE id = %s",
                        (ids[JID]["carson"].id, out[0][0][0]))
        return out

    monkeypatch.setattr(tool, "decide", decide_then_someone_writes)
    before = snapshot(conn)
    with pytest.raises(SystemExit) as e:
        tool.main(commit_args(tmp_path, n))
    assert "changed or vanished" in str(e.value)
    assert not (tmp_path / "wb").exists()
    after = snapshot(conn)
    assert sum(1 for b, a in zip(before["opencivicdata_billsponsorship"], after["opencivicdata_billsponsorship"]) if a != b) == 1


def test_a_stop_rule_count_moving_in_the_transaction_rolls_everything_back(db, tmp_path, capsys, monkeypatch):
    conn, ids = db
    n, _ = trial_n(db, capsys)
    real = tool.counts
    calls = []

    def counts_that_lie_after(cur, jurisdiction):
        out = real(cur, jurisdiction)
        calls.append(1)
        if len(calls) == 2:  # the "after" read inside the transaction
            out["actions"] += 1
        return out

    monkeypatch.setattr(tool, "counts", counts_that_lie_after)
    before = snapshot(conn)
    with pytest.raises(SystemExit) as e:
        tool.main(commit_args(tmp_path, n))
    assert "actions" in str(e.value) and "nothing written" in str(e.value)
    assert snapshot(conn) == before


def test_the_core_session_the_tool_uses_cannot_write(db, tmp_path, capsys):
    from django.db import connection
    trial_n(db, capsys)
    with connection.cursor() as cur:
        with pytest.raises(Exception):
            cur.execute("UPDATE opencivicdata_billsponsorship SET person_id = NULL")
