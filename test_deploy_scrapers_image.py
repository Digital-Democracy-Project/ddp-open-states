"""deploy-scrapers-image.sh's task-definition step (OPEN-633, OPEN-639).

Each image is registered on two families: `ddp-scrapers` (collection and probe tasks) and `ddp-scrapers-db` (load and
archive tasks). Only the DB family may carry the database login (OPEN-639): ECS injects a definition's secrets into
every task started from it, and collection tasks parse outside websites. The secret is added once, when asked, and
every later revision copies it forward.

Runs the script's own embedded Python (the heredoc that turns the current definitions into the ones it registers)
against stand-in task definitions, so no AWS call is made.

OPEN-860: the image is built on the Mac's test Docker VM, never the main one. Those tests run the real script (or its
"0a. Which Docker" block) with stand-in `colima-test.sh`, `docker`, `aws` and `git` commands that only record what they
are asked, so nothing is built, pushed or registered."""

import json
import os
import re
import subprocess
import sys
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ARN = "arn:aws:secretsmanager:us-east-1:111122223333:secret:rds!db-example"
NOT_FOUND = ("An error occurred (ClientException) when calling the DescribeTaskDefinition operation: "
             "Unable to describe task definition.")
ADDR = {"TASK_RDS_HOST": "db.example.internal", "TASK_RDS_PORT": "5432", "TASK_RDS_DBNAME": "openstates"}


def _snippet():
    text = open(os.path.join(HERE, "deploy-scrapers-image.sh")).read()
    m = re.search(r"TAG=\"\$TAG\" TMPBASE=\"\$TMPBASE\" python3 - <<'EOF'\n(.*?)\nEOF\n", text, re.S)
    assert m, "the register step's embedded Python was not found"
    return m.group(1)


def _register(tmp_path, current, db_current=None, **env):
    """Run the step; returns (process, the ddp-scrapers definition to register, the ddp-scrapers-db one)."""
    # the step reads and writes its files under $TMPBASE (OPEN-1418): the test's own folder
    names = {"cur.json": "taskdef-current.json", "db.json": "taskdef-db-current.json", "reg.json": "taskdef-register.json",
             "dbreg.json": "taskdef-db-register.json", "rc": "taskdef-db-describe.rc", "err": "taskdef-db-describe.err",
             "careg.json": "taskdef-ca-register.json"}
    paths = {k: str(tmp_path / v) for k, v in names.items()}
    src = _snippet()
    (tmp_path / names["cur.json"]).write_text(json.dumps(current))
    if isinstance(db_current, dict):
        (tmp_path / names["db.json"]).write_text(json.dumps(db_current))
        (tmp_path / names["rc"]).write_text("0\n")
        (tmp_path / names["err"]).write_text("")
    else:  # the describe failed; db_current is its error text (None: the family does not exist yet)
        (tmp_path / names["db.json"]).write_text("")
        (tmp_path / names["rc"]).write_text("254\n")
        (tmp_path / names["err"]).write_text(db_current or NOT_FOUND)
    for name in ("reg.json", "dbreg.json", "careg.json"):
        if os.path.exists(paths[name]):
            os.remove(paths[name])
    run_env = {k: v for k, v in os.environ.items()
               if not k.startswith("TASK_") and k not in ("DB_DROP_PLAIN_ENV", "COLLECTION_PLAIN_TO_SECRET", "ADD_SECRET_ENTRIES")}
    run_env.update(TAG="v99", TMPBASE=str(tmp_path), **env)
    # cwd = this folder: the step imports california_trial_taskdef from the clone it runs in (OPEN-1131)
    proc = subprocess.run([sys.executable, "-c", src], env=run_env, capture_output=True, text=True, cwd=HERE)
    if proc.returncode != 0:
        return proc, None, None
    return proc, json.loads((tmp_path / names["reg.json"]).read_text()), json.loads((tmp_path / names["dbreg.json"]).read_text())


def _current(family="ddp-scrapers", **container):
    return {"family": family, "revision": 72, "executionRoleArn": "arn:role/exec", "taskRoleArn": "arn:role/task",
            "containerDefinitions": [dict({"name": "scraper", "image": "repo/ddp-scrapers:v69",
                                           "environment": [{"name": "KEEP", "value": "1"}]},
                                          **container)]}


def _secrets(td):
    return {s["name"]: s["valueFrom"] for s in td["containerDefinitions"][0].get("secrets", [])}


def _env(td):
    return {e["name"]: e["value"] for e in td["containerDefinitions"][0].get("environment", [])}


def test_the_first_release_creates_the_db_family_from_ddp_scrapers(tmp_path):
    proc, main, db = _register(tmp_path, _current())
    assert proc.returncode == 0, proc.stderr
    assert main["family"] == "ddp-scrapers" and db["family"] == "ddp-scrapers-db"
    for td in (main, db):
        assert td["containerDefinitions"][0]["image"] == "repo/ddp-scrapers:v99"
        assert td["executionRoleArn"] == "arn:role/exec" and "revision" not in td
    assert _secrets(main) == {} and _secrets(db) == {}
    assert "RDS secret in ddp-scrapers: no" in proc.stdout and "RDS secret in ddp-scrapers-db: no" in proc.stdout


def test_the_secret_goes_on_the_db_family_only(tmp_path):
    proc, main, db = _register(tmp_path, _current(), _current("ddp-scrapers-db"), TASK_RDS_SECRET_ARN=ARN, **ADDR)
    assert proc.returncode == 0, proc.stderr
    assert _secrets(db) == {"RDS_USERNAME": ARN + ":username::", "RDS_PASSWORD": ARN + ":password::"}
    assert _env(db) == {"KEEP": "1", "RDS_HOST": "db.example.internal", "RDS_PORT": "5432", "RDS_DBNAME": "openstates"}
    # the collection family gets neither the secret nor the address
    assert _secrets(main) == {}
    assert _env(main) == {"KEEP": "1"}
    assert "RDS secret in ddp-scrapers: no" in proc.stdout and "RDS secret in ddp-scrapers-db: yes" in proc.stdout


def test_a_later_image_copies_the_db_secret_forward_without_being_asked(tmp_path):
    _, _, first_db = _register(tmp_path, _current(), _current("ddp-scrapers-db"), TASK_RDS_SECRET_ARN=ARN, **ADDR)
    proc, main, db = _register(tmp_path, _current(), dict(first_db, revision=73))
    assert proc.returncode == 0, proc.stderr
    assert _secrets(db) == _secrets(first_db) and _env(db) == _env(first_db)
    assert _secrets(main) == {}


def test_asking_again_replaces_rather_than_duplicates(tmp_path):
    _, _, first_db = _register(tmp_path, _current(), _current("ddp-scrapers-db"), TASK_RDS_SECRET_ARN=ARN, **ADDR)
    proc, _, db = _register(tmp_path, _current(), first_db, TASK_RDS_SECRET_ARN=ARN + "-new", **ADDR)
    assert proc.returncode == 0, proc.stderr
    assert sorted(_secrets(db)) == ["RDS_PASSWORD", "RDS_USERNAME"]
    assert all(v.startswith(ARN + "-new:") for v in _secrets(db).values())
    assert len(_env(db)) == 4


@pytest.mark.parametrize("entry", [
    {"secrets": [{"name": "RDS_PASSWORD", "valueFrom": ARN + ":password::"}]},
    {"secrets": [{"name": "RDS_HOST", "valueFrom": ARN + ":host::"}]},
    {"secrets": [{"name": "RDS_ANYTHING", "valueFrom": ARN + ":x::"}]},
    {"secrets": [{"name": "DATABASE_URL", "valueFrom": ARN}]},
    {"environment": [{"name": "RDS_HOST", "value": "db.example.internal"}]},
    {"environment": [{"name": "RDS_USERNAME", "value": "owner"}]},
    {"environment": [{"name": "DATABASE_URL", "value": "postgresql://x"}]},
])
def test_refuses_to_release_while_ddp_scrapers_carries_the_login(tmp_path, entry):
    proc, main, db = _register(tmp_path, _current(**entry), _current("ddp-scrapers-db"))
    assert proc.returncode != 0 and main is None and db is None
    assert "OPEN-639" in proc.stderr
    assert ":password::" not in proc.stderr and "db.example.internal" not in proc.stderr


@pytest.mark.parametrize("drop", ["TASK_RDS_HOST", "TASK_RDS_PORT", "TASK_RDS_DBNAME"])
def test_refuses_a_secret_without_its_full_address(tmp_path, drop):
    addr = {k: v for k, v in ADDR.items() if k != drop}
    proc, main, db = _register(tmp_path, _current(), _current("ddp-scrapers-db"), TASK_RDS_SECRET_ARN=ARN, **addr)
    assert proc.returncode != 0 and db is None
    assert drop in proc.stderr


def test_refuses_when_the_db_family_has_no_execution_role(tmp_path):
    db = _current("ddp-scrapers-db")
    del db["executionRoleArn"]
    proc, _, out = _register(tmp_path, _current(), db, TASK_RDS_SECRET_ARN=ARN, **ADDR)
    assert proc.returncode != 0 and out is None


@pytest.mark.parametrize("err", [
    "An error occurred (AccessDeniedException) when calling the DescribeTaskDefinition operation: not authorized",
    "An error occurred (ThrottlingException) when calling the DescribeTaskDefinition operation: Rate exceeded",
    "Could not connect to the endpoint URL",
    # the phrase alone is not enough: it must be ECS's own not-found answer, and the whole of it
    "An error occurred (AccessDeniedException) when calling the DescribeTaskDefinition operation: "
    "Unable to describe task definition.",
    NOT_FOUND + " Additionally, the request was throttled",
])
def test_any_other_failure_reading_the_db_family_stops_the_release(tmp_path, err):
    """Only AWS's "does not exist" answer creates ddp-scrapers-db; an access, throttling or network error must not
    rebuild it from ddp-scrapers (that would drop its secret)."""
    proc, main, db = _register(tmp_path, _current(), err, TASK_RDS_SECRET_ARN=ARN, **ADDR)
    assert proc.returncode != 0 and main is None and db is None
    assert "not rebuilt" in proc.stderr


# --- OPEN-880: scraper API keys out of plain settings. The values below are obviously fake; no test may let one reach
# the script's output.
KEYS = ("VA_API_KEY", "CONGRESS_GOV_API_KEY")
ARN_VA = "arn:aws:secretsmanager:us-east-1:111122223333:secret:scrapers-va-example"
ARN_CG = "arn:aws:secretsmanager:us-east-1:111122223333:secret:scrapers-cg-example"
ARNS = {"TASK_VA_API_KEY_SECRET_ARN": ARN_VA, "TASK_CONGRESS_GOV_API_KEY_SECRET_ARN": ARN_CG}
PLAIN = [{"name": "VA_API_KEY", "value": "fake-value-1"}, {"name": "CONGRESS_GOV_API_KEY", "value": "fake-value-2"},
         {"name": "KEEP", "value": "1"}]
TO_SECRET = ",".join(KEYS)


def _no_values(proc):
    assert "fake-value" not in proc.stdout + proc.stderr


def test_the_db_family_loses_the_named_plain_entries_only(tmp_path):
    proc, main, db = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db", environment=PLAIN),
                               DB_DROP_PLAIN_ENV=TO_SECRET)
    assert proc.returncode == 0, proc.stderr
    assert _env(db) == {"KEEP": "1"}
    assert set(_env(main)) == {"KEEP", *KEYS}  # the collection family is not touched by this variable
    assert "ddp-scrapers-db: plain entries removed: VA_API_KEY, CONGRESS_GOV_API_KEY" in proc.stdout
    _no_values(proc)


def test_nothing_is_removed_by_default(tmp_path):
    proc, main, db = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db", environment=PLAIN))
    assert proc.returncode == 0, proc.stderr
    assert set(_env(db)) == {"KEEP", *KEYS} and set(_env(main)) == {"KEEP", *KEYS}


def test_a_db_removal_of_a_name_not_present_says_so(tmp_path):
    proc, _, db = _register(tmp_path, _current(), _current("ddp-scrapers-db"), DB_DROP_PLAIN_ENV="VA_API_KEY")
    assert proc.returncode == 0, proc.stderr
    assert "(none were present)" in proc.stdout and _env(db) == {"KEEP": "1"}


def test_refuses_when_the_db_family_still_has_a_name_after_the_removal(tmp_path):
    """A secrets entry is not a plain entry, so the removal cannot clear it: the release stops."""
    db = _current("ddp-scrapers-db", secrets=[{"name": "VA_API_KEY", "valueFrom": ARN_VA}])
    proc, main, out = _register(tmp_path, _current(), db, DB_DROP_PLAIN_ENV="VA_API_KEY")
    assert proc.returncode != 0 and main is None and out is None
    assert "VA_API_KEY" in proc.stderr and "OPEN-880" in proc.stderr


def test_the_collection_family_moves_the_names_to_secrets(tmp_path):
    proc, main, db = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                               COLLECTION_PLAIN_TO_SECRET=TO_SECRET, **ARNS)
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": ARN_VA, "CONGRESS_GOV_API_KEY": ARN_CG}
    assert _env(main) == {"KEEP": "1"}
    assert _secrets(db) == {} and "KEEP" in _env(db)  # never on the db family
    assert "plain entry removed for: VA_API_KEY, CONGRESS_GOV_API_KEY" in proc.stdout
    _no_values(proc)


def test_each_name_gets_its_own_secret(tmp_path):
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                              COLLECTION_PLAIN_TO_SECRET="VA_API_KEY", TASK_VA_API_KEY_SECRET_ARN=ARN_VA)
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": ARN_VA}
    assert set(_env(main)) == {"KEEP", "CONGRESS_GOV_API_KEY"}  # only the named entry moves


def test_a_later_release_copies_the_collection_secrets_forward(tmp_path):
    _, first, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                            COLLECTION_PLAIN_TO_SECRET=TO_SECRET, **ARNS)
    proc, main, _ = _register(tmp_path, dict(first, revision=73), _current("ddp-scrapers-db"))
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == _secrets(first) and _env(main) == {"KEEP": "1"}


def test_asking_again_replaces_a_collection_secret(tmp_path):
    _, first, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                            COLLECTION_PLAIN_TO_SECRET=TO_SECRET, **ARNS)
    proc, main, _ = _register(tmp_path, first, _current("ddp-scrapers-db"), COLLECTION_PLAIN_TO_SECRET="VA_API_KEY",
                              TASK_VA_API_KEY_SECRET_ARN=ARN_VA + "-new")
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": ARN_VA + "-new", "CONGRESS_GOV_API_KEY": ARN_CG}
    assert len(main["containerDefinitions"][0]["secrets"]) == 2  # replaced, not appended beside the old one


def test_refuses_a_name_without_its_secret_arn(tmp_path):
    proc, main, db = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                               COLLECTION_PLAIN_TO_SECRET=TO_SECRET, TASK_VA_API_KEY_SECRET_ARN=ARN_VA)
    assert proc.returncode != 0 and main is None and db is None
    assert "TASK_CONGRESS_GOV_API_KEY_SECRET_ARN" in proc.stderr
    _no_values(proc)


def test_refuses_a_name_whose_secret_arn_is_empty(tmp_path):
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                              COLLECTION_PLAIN_TO_SECRET="VA_API_KEY", TASK_VA_API_KEY_SECRET_ARN="")
    assert proc.returncode != 0 and main is None
    assert "TASK_VA_API_KEY_SECRET_ARN" in proc.stderr


@pytest.mark.parametrize("var", ["COLLECTION_PLAIN_TO_SECRET", "DB_DROP_PLAIN_ENV"])
def test_refuses_an_entry_that_is_not_a_variable_name(tmp_path, var):
    proc, main, _ = _register(tmp_path, _current(), _current("ddp-scrapers-db"), **{var: "VA_API_KEY,fake-value-1"})
    assert proc.returncode != 0 and main is None
    _no_values(proc)


@pytest.mark.parametrize("name", KEYS)
def test_refuses_a_collection_definition_with_a_plain_value_and_a_secret_for_one_name(tmp_path, name):
    """Even with no variable given: a carried-forward secret plus a plain entry someone added back."""
    both = _current(environment=PLAIN, secrets=[{"name": name, "valueFrom": ARN_VA}])
    proc, main, db = _register(tmp_path, both, _current("ddp-scrapers-db"))
    assert proc.returncode != 0 and main is None and db is None
    assert name in proc.stderr and [k for k in KEYS if k != name][0] not in proc.stderr
    _no_values(proc)


def test_a_json_key_of_a_multi_key_secret_is_accepted(tmp_path):
    """valueFrom may name one key of a shared secret: <arn>:<json-key>::"""
    shared = "arn:aws:secretsmanager:us-east-1:111122223333:secret:shared-example"
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                              COLLECTION_PLAIN_TO_SECRET=TO_SECRET, TASK_VA_API_KEY_SECRET_ARN=shared + ":va_api_key::",
                              TASK_CONGRESS_GOV_API_KEY_SECRET_ARN=ARN_CG)
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": shared + ":va_api_key::", "CONGRESS_GOV_API_KEY": ARN_CG}


@pytest.mark.parametrize("bad", [
    "fake-value-1",
    "arn:aws:ssm:us-east-1:111122223333:parameter/x",
    "arn:aws:secretsmanager:us-east-1:111122223333:secret:",
    "arn:aws:secretsmanager:us-east-1:111122223333:secret:x:a:b",
    "arn:aws:secretsmanager:us-east-1:111122223333:secret:x:::",
    "arn:aws:secretsmanager:us-east-1:111122223333:secret:x:key:stage:id",
    "arn:aws:secretsmanager:us-east-1:111122223333:secret:x fake-value-1",
    " " + ARN_VA,
])
def test_refuses_a_value_that_is_not_a_secrets_manager_arn(tmp_path, bad):
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                              COLLECTION_PLAIN_TO_SECRET="VA_API_KEY", TASK_VA_API_KEY_SECRET_ARN=bad)
    assert proc.returncode != 0 and main is None
    assert "TASK_VA_API_KEY_SECRET_ARN" in proc.stderr
    _no_values(proc)
    assert bad.strip() not in proc.stderr


@pytest.mark.parametrize("var", ["COLLECTION_PLAIN_TO_SECRET", "DB_DROP_PLAIN_ENV"])
def test_refuses_the_same_name_twice(tmp_path, var):
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), _current("ddp-scrapers-db"),
                              **{var: "VA_API_KEY,VA_API_KEY"}, **ARNS)
    assert proc.returncode != 0 and main is None


def test_a_refused_release_prints_no_success_line(tmp_path):
    """The collection move is fine but the db family refuses: nothing may claim a change was made."""
    db = _current("ddp-scrapers-db", secrets=[{"name": "VA_API_KEY", "valueFrom": ARN_VA}])
    proc, main, _ = _register(tmp_path, _current(environment=PLAIN), db, COLLECTION_PLAIN_TO_SECRET=TO_SECRET,
                              DB_DROP_PLAIN_ENV="VA_API_KEY", **ARNS)
    assert proc.returncode != 0 and main is None
    assert "secrets entries set" not in proc.stdout and "plain entries removed" not in proc.stdout
    _no_values(proc)


# ---- OPEN-1526: ADD_SECRET_ENTRIES adds a NEW secrets entry on the shared ddp-scrapers family (the LegiScan key) ---------

LS = "LEGISCAN_API_KEY"
LS_VALUE = "arn:aws:secretsmanager:us-east-1:111122223333:secret:legislature-api-keys-example:LEGISCAN_API_KEY::"
ADD = {"ADD_SECRET_ENTRIES": LS, "TASK_LEGISCAN_API_KEY_SECRET_ARN": LS_VALUE}


def _add(tmp_path, current=None, **env):
    return _register(tmp_path, current or _current(), _current("ddp-scrapers-db"), **{**ADD, **env})


def test_a_new_secret_entry_is_added_to_ddp_scrapers_with_the_exact_value_from(tmp_path):
    proc, main, db = _add(tmp_path, _current(secrets=[{"name": "VA_API_KEY", "valueFrom": ARN_VA}]))
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": ARN_VA, LS: LS_VALUE} and _env(main) == {"KEEP": "1"}
    assert LS not in _secrets(db) and _secrets(db) == {}  # never on the db family
    assert LS in _secrets(_ca(tmp_path))                  # ca is copied from the new revision, like the other keys
    assert "secrets entry added: " + LS + " (<arn>)" in proc.stdout
    assert "111122223333" not in proc.stdout + proc.stderr and "legislature-api-keys" not in proc.stdout + proc.stderr


def test_adding_the_same_value_again_changes_nothing_and_says_so(tmp_path):
    _, first, _ = _add(tmp_path)
    proc, main, _ = _add(tmp_path, dict(first, revision=73))
    assert proc.returncode == 0, proc.stderr
    assert main["containerDefinitions"][0]["secrets"] == first["containerDefinitions"][0]["secrets"]  # one entry, not two
    assert "already present" in proc.stdout and "secrets entry added" not in proc.stdout


def test_a_different_value_for_an_existing_entry_stops_and_prints_no_value(tmp_path):
    _, first, _ = _add(tmp_path)
    proc, main, db = _add(tmp_path, first, TASK_LEGISCAN_API_KEY_SECRET_ARN=LS_VALUE.replace("example", "other"))
    assert proc.returncode != 0 and main is None and db is None
    assert LS in proc.stderr and "different value" in proc.stderr and "other" not in proc.stderr + proc.stdout


def test_a_later_release_copies_the_added_entry_forward_without_the_variable(tmp_path):
    _, first, _ = _add(tmp_path)
    proc, main, _ = _register(tmp_path, dict(first, revision=73), _current("ddp-scrapers-db"))
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {LS: LS_VALUE}


@pytest.mark.parametrize("name", ["RDS_PASSWORD", "RDS_HOST", "DATABASE_URL"])
def test_refuses_to_add_a_database_login_name(tmp_path, name):
    proc, main, _ = _add(tmp_path, ADD_SECRET_ENTRIES=name, **{"TASK_" + name + "_SECRET_ARN": ARN})
    assert proc.returncode != 0 and main is None and "ADD_SECRET_ENTRIES names an RDS_" in proc.stderr


def test_refuses_a_name_without_its_arn_or_with_a_bad_one_and_the_same_name_in_both_lists(tmp_path):
    proc, main, _ = _add(tmp_path, TASK_LEGISCAN_API_KEY_SECRET_ARN="")
    assert proc.returncode != 0 and main is None and "TASK_LEGISCAN_API_KEY_SECRET_ARN" in proc.stderr
    proc, main, _ = _add(tmp_path, TASK_LEGISCAN_API_KEY_SECRET_ARN="fake-value-1")
    assert proc.returncode != 0 and main is None and "fake-value-1" not in proc.stderr + proc.stdout
    proc, main, _ = _add(tmp_path, _current(environment=[{"name": LS, "value": "x"}]), COLLECTION_PLAIN_TO_SECRET=LS)
    assert proc.returncode != 0 and main is None and "the same entry" in proc.stderr


def test_a_plain_entry_of_the_same_name_is_not_silently_kept(tmp_path):
    proc, main, _ = _add(tmp_path, _current(environment=[{"name": LS, "value": "fake-value-1"}]))
    assert proc.returncode != 0 and main is None and "fake-value-1" not in proc.stderr + proc.stdout


def test_ca_and_db_registrations_are_byte_identical_whether_or_not_the_variable_exists_when_it_is_unset(tmp_path):
    """The ca and db definitions written with no ADD_SECRET_ENTRIES are the ones the script wrote before OPEN-1526: compare with a
    run whose environment holds a stray empty ADD_SECRET_ENTRIES (unset and empty are the same) and with the added entry absent from both."""
    cur = _current(secrets=[{"name": "VA_API_KEY", "valueFrom": ARN_VA}])
    _register(tmp_path, cur, _current("ddp-scrapers-db"))
    ca1, db1 = (tmp_path / "taskdef-ca-register.json").read_bytes(), (tmp_path / "taskdef-db-register.json").read_bytes()
    _register(tmp_path, cur, _current("ddp-scrapers-db"), ADD_SECRET_ENTRIES="")
    assert (tmp_path / "taskdef-ca-register.json").read_bytes() == ca1 and (tmp_path / "taskdef-db-register.json").read_bytes() == db1
    assert LS.encode() not in ca1 and LS.encode() not in db1
    _add(tmp_path, cur)  # positive control: with it set, ca differs and db does not
    assert (tmp_path / "taskdef-ca-register.json").read_bytes() != ca1 and (tmp_path / "taskdef-db-register.json").read_bytes() == db1


# ---- OPEN-1526: TASK_<NAME>_SECRET_FROM_ENTRY derives the new value from a live entry's secret (no ARN lookup in AWS) -----

SRC = LS_VALUE.replace(":LEGISCAN_API_KEY::", ":VA_API_KEY::")  # the live VA_API_KEY entry: <ARN>:VA_API_KEY::
FROM = {"ADD_SECRET_ENTRIES": LS, "TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY": "VA_API_KEY"}


def _derive(tmp_path, current=None, **env):
    cur = current or _current(secrets=[{"name": "VA_API_KEY", "valueFrom": SRC}, {"name": "INDIANA_API_KEY", "valueFrom": SRC.replace("VA_API_KEY", "INDIANA_API_KEY")}])
    return _register(tmp_path, cur, _current("ddp-scrapers-db"), **{**FROM, **env})


def test_the_value_is_derived_from_the_live_entry_as_the_same_arn_with_the_new_name_as_json_key(tmp_path):
    proc, main, db = _derive(tmp_path)
    assert proc.returncode == 0, proc.stderr
    assert _secrets(main) == {"VA_API_KEY": SRC, "INDIANA_API_KEY": SRC.replace("VA_API_KEY", "INDIANA_API_KEY"), LS: LS_VALUE}
    assert LS not in _secrets(db) and LS in _secrets(_ca(tmp_path))
    assert "secrets entry added: " + LS + " (<arn>, derived from VA_API_KEY)" in proc.stdout
    assert "111122223333" not in proc.stdout + proc.stderr and "legislature-api-keys" not in proc.stdout + proc.stderr


def test_any_of_the_five_keys_gives_the_same_derived_value(tmp_path):
    _, a, _ = _derive(tmp_path)
    _, b, _ = _derive(tmp_path, TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY="INDIANA_API_KEY")
    assert _secrets(a)[LS] == _secrets(b)[LS] == LS_VALUE


def test_deriving_again_when_the_entry_exists_says_already_present_and_another_value_stops(tmp_path):
    _, first, _ = _derive(tmp_path)
    proc, main, _ = _derive(tmp_path, dict(first, revision=73))
    assert proc.returncode == 0 and "already present" in proc.stdout and "derived from VA_API_KEY" in proc.stdout
    other = dict(first, containerDefinitions=[dict(first["containerDefinitions"][0], secrets=[
        {"name": "VA_API_KEY", "valueFrom": SRC.replace("example", "other")}, {"name": LS, "valueFrom": LS_VALUE}])])
    proc, main, _ = _derive(tmp_path, other)
    assert proc.returncode != 0 and main is None and "different value" in proc.stderr and "other" not in proc.stderr + proc.stdout


def test_a_source_entry_that_is_absent_plain_or_malformed_stops_with_names_only(tmp_path):
    proc, main, _ = _derive(tmp_path, _current(secrets=[{"name": "DC_API_KEY", "valueFrom": SRC}]))
    assert proc.returncode != 0 and main is None and "no secrets entry of that name" in proc.stderr and "VA_API_KEY" in proc.stderr
    proc, main, _ = _derive(tmp_path, _current(environment=[{"name": "VA_API_KEY", "value": "fake-value-1"}]))
    assert proc.returncode != 0 and main is None and "plain environment entry" in proc.stderr and "fake-value-1" not in proc.stderr + proc.stdout
    for bad in (SRC.split(":VA_API_KEY")[0], SRC.rsplit(":", 2)[0], "arn:aws:ssm:us-east-1:111122223333:parameter/x:k::", SRC + ":x", SRC.replace("111122223333", "1")):
        proc, main, _ = _derive(tmp_path, _current(secrets=[{"name": "VA_API_KEY", "valueFrom": bad}]))
        assert proc.returncode != 0 and main is None and "<secret ARN>:<json-key>::" in proc.stderr
        assert "111122223333" not in proc.stderr + proc.stdout


def test_both_variables_stop_and_a_non_name_source_stops(tmp_path):
    proc, main, _ = _derive(tmp_path, TASK_LEGISCAN_API_KEY_SECRET_ARN=LS_VALUE)
    assert proc.returncode != 0 and main is None and "exactly one" in proc.stderr
    proc, main, _ = _derive(tmp_path, TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY="fake-value-1")
    assert proc.returncode != 0 and main is None and "fake-value-1" not in proc.stderr + proc.stdout


def test_neither_variable_is_the_existing_without_its_secret_stop(tmp_path):
    proc, main, _ = _register(tmp_path, _current(), _current("ddp-scrapers-db"), ADD_SECRET_ENTRIES=LS)
    assert proc.returncode != 0 and main is None and "without its secret" in proc.stderr


def test_the_from_entry_variable_without_add_secret_entries_changes_nothing(tmp_path):
    cur = _current(secrets=[{"name": "VA_API_KEY", "valueFrom": SRC}])
    _register(tmp_path, cur, _current("ddp-scrapers-db"))
    before = [(tmp_path / f).read_bytes() for f in ("taskdef-register.json", "taskdef-db-register.json", "taskdef-ca-register.json")]
    _register(tmp_path, cur, _current("ddp-scrapers-db"), TASK_LEGISCAN_API_KEY_SECRET_FROM_ENTRY="VA_API_KEY")
    assert before == [(tmp_path / f).read_bytes() for f in ("taskdef-register.json", "taskdef-db-register.json", "taskdef-ca-register.json")]


# ---- OPEN-860: the build runs on the test Docker VM, and only there ----------------------------------------------------

TEST_HOST = "unix:///Volumes/DDP-HOT/colima/test/docker.sock"


def _script_text():
    return open(os.path.join(HERE, "deploy-scrapers-image.sh")).read()


def _stand_ins(tmp_path, check_rc=0, check_msg="", info_ok=True, prune_ok=True, host=None):
    """A stand-in colima-test.sh and a bin/ of recording `docker`, `aws`, `git`: every call is appended to calls.log with the
    DOCKER_HOST it saw. Returns (colima script path, bin dir, calls.log path)."""
    log = tmp_path / "calls.log"
    colima = tmp_path / "colima-test.sh"
    colima.write_text(
        '#!/usr/bin/env bash\ncase "$1" in\n'
        f'  check) echo "{check_msg}" >&2; exit {check_rc} ;;\n'
        f'  docker-host) echo "{TEST_HOST if host is None else host}" ;;\n'
        '  *) exit 2 ;;\nesac\n')
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("docker", "aws", "git"):
        rc = "0"
        if name == "docker":
            rc = f'$( [ "$1" = info ] && {"echo 0" if info_ok else "echo 1"} || ([ "$1" = builder ] && {"echo 0" if prune_ok else "echo 1"} || echo 0) )'
        (bin_dir / name).write_text(f'#!/usr/bin/env bash\necho "{name} $* [DOCKER_HOST=${{DOCKER_HOST:-}}]" >> "{log}"\nexit {rc}\n')
        os.chmod(bin_dir / name, 0o755)
    return colima, bin_dir, log


def _own_tmp(tmp_path):
    """OPEN-1418: a test run never touches the real /tmp working directory, logs, task-definition files or lock."""
    (tmp_path / "scratch").mkdir(exist_ok=True)
    return {"DDP_DEPLOY_TMP": str(tmp_path / "scratch"), "DDP_DEPLOY_LOCK_DIR": str(tmp_path / "scratch" / "lock")}


def _run_script(tmp_path, **kw):
    colima, bin_dir, log = _stand_ins(tmp_path, **kw)
    env = {"PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path), "DDP_COLIMA_TEST_SH": str(colima), **_own_tmp(tmp_path)}
    proc = subprocess.run(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=env, capture_output=True, text=True)
    return proc, (log.read_text() if log.exists() else "")


def _block():
    """The script's own "0a. Which Docker" block and its cleanup trap, run alone."""
    m = re.search(r'(# RUN-GUARD.*?\ntrap cleanup EXIT\n)', _script_text(), re.S)
    assert m, "the Which Docker block was not found"
    return m.group(1)


def _run_block(tmp_path, tail="exit 0", **kw):
    colima, bin_dir, log = _stand_ins(tmp_path, **kw)
    prelude = ('say() { printf "\\n==> %s\\n" "$*"; }\ndie() { printf "\\nSTOP: %s\\n" "$*" >&2; exit 1; }\n'
               f'TMPBASE={tmp_path}/scratch\nset -euo pipefail\n')
    env = {"PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path), "DDP_COLIMA_TEST_SH": str(colima), **_own_tmp(tmp_path)}
    proc = subprocess.run(["bash", "-c", prelude + _block() + tail], env=env, capture_output=True, text=True)
    return proc, (log.read_text() if log.exists() else "")


def test_test_vm_down_stops_the_script_before_any_docker_aws_or_git_call(tmp_path):
    proc, calls = _run_script(tmp_path, check_rc=3, check_msg="DDP-HOT is not mounted")
    assert proc.returncode != 0
    assert "the test Docker VM is not available" in proc.stderr and "Nothing was built" in proc.stderr
    assert "DDP-HOT is not mounted" in proc.stderr          # the colima-test.sh reason is passed on
    assert calls == ""                                       # no docker, no aws, no git: no build started, nothing pushed


def test_a_missing_colima_test_script_stops_it_too_and_never_falls_back(tmp_path):
    colima, bin_dir, log = _stand_ins(tmp_path)
    env = {"PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path), "DDP_COLIMA_TEST_SH": str(tmp_path / "nope.sh"), **_own_tmp(tmp_path)}
    proc = subprocess.run(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=env, capture_output=True, text=True)
    assert proc.returncode != 0 and "cannot be used" in proc.stderr
    assert not log.exists()
    # an empty override is not "off": it falls back to the default path under HOME, which does not exist here either
    env["DDP_COLIMA_TEST_SH"] = ""
    proc = subprocess.run(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=env, capture_output=True, text=True)
    assert proc.returncode != 0 and "cannot be used" in proc.stderr and not log.exists()


def test_a_test_vm_that_is_set_up_but_not_running_stops_it(tmp_path):
    proc, calls = _run_script(tmp_path, info_ok=False)
    assert proc.returncode != 0 and "set up but not running" in proc.stderr and "colima start" in proc.stderr
    # it asked the TEST VM and stopped there: nothing was built, pushed or cloned, and there was no AWS call
    assert calls.splitlines() == [f"docker info [DOCKER_HOST={TEST_HOST}]"]


def test_every_docker_call_goes_to_the_test_vm_and_the_build_cache_is_emptied_there_on_exit(tmp_path):
    proc, calls = _run_block(tmp_path)
    assert proc.returncode == 0, proc.stderr
    assert f"Docker: the test VM ({TEST_HOST})" in proc.stdout
    lines = calls.splitlines()
    assert lines == [f"docker info [DOCKER_HOST={TEST_HOST}]", f"docker builder prune -af [DOCKER_HOST={TEST_HOST}]"]
    assert "build cache on the test VM emptied" in proc.stdout


def test_the_build_cache_is_emptied_on_a_failure_too_and_a_failed_prune_only_says_so(tmp_path):
    proc, calls = _run_block(tmp_path, tail="die 'a later check failed'")
    assert proc.returncode == 1 and "a later check failed" in proc.stderr
    assert calls.splitlines()[-1] == f"docker builder prune -af [DOCKER_HOST={TEST_HOST}]"
    (tmp_path / "second").mkdir()
    proc, calls = _run_block(tmp_path / "second", prune_ok=False)
    assert proc.returncode == 0 and "could not empty the build cache on the test VM" in proc.stdout
    assert f"DOCKER_HOST={TEST_HOST} docker builder prune -af" in proc.stdout


def test_no_docker_command_runs_before_the_test_vm_is_chosen_and_the_default_host_is_never_set():
    text = _script_text()
    before = text.split('say "0a. Which Docker', 1)[0]
    assert not re.search(r"^\s*(docker|DOCKER_BUILDKIT=1 docker)\s", before, re.M)
    assert "unix:///var/run/docker.sock" not in text and ".colima/default" not in text
    assert "TEST_DOCKER_HOST=$(bash" in text and "export DOCKER_HOST" in text
    # the build line itself is unchanged: same flags, no cache
    assert "docker build --no-cache --platform linux/arm64" in text and "--secret id=github_token,env=GITHUB_PERSONAL_ACCESS_TOKEN" in text


def test_the_core_check_it_prints_runs_against_the_test_vm():
    assert "DOCKER_HOST=$TEST_DOCKER_HOST python3 check-core-pin-drift.py --image $IMG" in _script_text()


def test_a_docker_host_in_the_dev_env_file_never_moves_the_build_or_the_cleanup_to_another_vm(tmp_path):
    """The script sources the dev .env after choosing the test VM. If that file ever sets DOCKER_HOST (it does not today), the
    build and the cache cleanup must still go to the test VM. The stand-in .env has no GitHub token, so the script stops at
    that check, before it clones or removes anything."""
    colima, bin_dir, log = _stand_ins(tmp_path)
    env_dir = tmp_path / "Developer" / "repos" / "ddp-open-states-dev"
    env_dir.mkdir(parents=True)
    (env_dir / ".env").write_text("DOCKER_HOST=unix:///Users/x/.colima/default/docker.sock\n")
    env = {"PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path), "DDP_COLIMA_TEST_SH": str(colima), **_own_tmp(tmp_path)}
    proc = subprocess.run(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=env, capture_output=True, text=True)
    assert proc.returncode != 0 and "GITHUB_PERSONAL_ACCESS_TOKEN not set" in proc.stderr
    docker_calls = [l for l in log.read_text().splitlines() if l.startswith("docker ")]
    assert docker_calls == [f"docker info [DOCKER_HOST={TEST_HOST}]", f"docker builder prune -af [DOCKER_HOST={TEST_HOST}]"]


def test_the_test_host_is_restored_right_after_the_dev_env_file_is_sourced_and_the_cleanup_names_it_itself():
    """Two independent guards, each pinned on its own (the run above only sees them together): the test host is put back
    straight after `source "$DEV_ENV"`, before any docker call, and the cache cleanup names the test host in its own command."""
    text = _script_text()
    src = text.index('set -a; source "$DEV_ENV"; set +a\n')
    restore = text.index("DOCKER_HOST=$TEST_DOCKER_HOST; export DOCKER_HOST", src)
    first_docker_after = re.search(r"^\s*(DOCKER_BUILDKIT=1 )?docker\s|\|\s*docker\s", text[src:], re.M)
    assert first_docker_after and src + first_docker_after.start() > restore
    assert "if DOCKER_HOST=$TEST_DOCKER_HOST docker builder prune -af" in text


@pytest.mark.parametrize("host", ["", "tcp://main.example:2375", "/Volumes/DDP-HOT/colima/test/docker.sock", "unix://"])
def test_a_missing_or_odd_socket_from_the_helper_stops_it_before_any_docker_call(tmp_path, host):
    """An empty DOCKER_HOST means Docker's default daemon, the main VM, and `docker info` would succeed there: so only a real
    unix:// socket address passes."""
    proc, calls = _run_script(tmp_path, host=host)
    assert proc.returncode != 0 and "Nothing was built" in proc.stderr and "unix:// address" in proc.stderr
    assert calls == ""


def test_the_runbooks_manual_steps_stop_unless_the_test_host_is_really_set():
    runbook = open(os.path.join(HERE, "RUNBOOK.md")).read()
    manual = runbook.split("cd /tmp/ddp-open-states-deploy", 1)[1].split("set -a && source .env", 1)[0]
    assert 'check && export DOCKER_HOST="$(bash "$CT" docker-host)" && [ -n "$DOCKER_HOST" ] && docker info' in manual
    assert 'eval "$(bash' not in manual


# ---- OPEN-1131: California's image and family are part of the release ----------------------------------------------------


def _ca(tmp_path):
    return json.loads((tmp_path / "taskdef-ca-register.json").read_text())


def _no_login(td):
    names = [x["name"] for c in td["containerDefinitions"] for x in c.get("secrets", []) + c.get("environment", [])]
    return not any(n.startswith("RDS_") or n == "DATABASE_URL" for n in names)


def test_the_california_family_is_copied_from_the_new_collection_revision_with_its_own_image_and_size(tmp_path):
    cur = _current(secrets=[{"name": "VA_API_KEY", "valueFrom": ARN}])
    proc, main, _ = _register(tmp_path, cur, None)
    assert proc.returncode == 0, proc.stderr
    ca = _ca(tmp_path)

    assert ca["family"] == "ddp-scrapers-ca" and main["family"] == "ddp-scrapers"
    assert ca["containerDefinitions"][0]["image"] == "repo/ddp-scrapers:ca-v99"          # its own tag, on the same repository
    assert main["containerDefinitions"][0]["image"] == "repo/ddp-scrapers:v99"           # the shared family is unchanged by it
    assert (ca["cpu"], ca["memory"], ca["ephemeralStorage"]) == ("2048", "8192", {"sizeInGiB": 50})
    assert "cpu" not in main and "ephemeralStorage" not in main                           # the shared size is not touched
    # everything else is the new ddp-scrapers revision's: roles, environment, secrets
    for key in ("executionRoleArn", "taskRoleArn"):
        assert ca[key] == main[key]
    assert _env(ca) == _env(main) and _secrets(ca) == _secrets(main) == {"VA_API_KEY": ARN}
    assert "ddp-scrapers-ca: image repo/ddp-scrapers:ca-v99" in proc.stdout and "RDS login: no" in proc.stdout


def test_the_california_family_never_carries_the_database_login(tmp_path):
    # the db family gets the login on this release; the California one must not
    proc, main, db = _register(tmp_path, _current(), None, TASK_RDS_SECRET_ARN=ARN, **ADDR)
    assert proc.returncode == 0, proc.stderr
    assert not _no_login(db)                                                              # (the db family does hold it)
    assert _no_login(_ca(tmp_path)) and _no_login(main)


@pytest.mark.parametrize("where", ["secrets", "environment"])
def test_a_login_on_any_container_of_ddp_scrapers_stops_the_release_before_the_california_family_is_written(tmp_path, where):
    # the existing guard reads the scraper container only; California's reads every container, so a sidecar carrying the
    # login is refused too and nothing is written for the California family
    cur = _current()
    entry = {"name": "RDS_PASSWORD", "valueFrom": ARN} if where == "secrets" else {"name": "RDS_HOST", "value": "h"}
    cur["containerDefinitions"].append({"name": "log-router", "image": "x/log:1", where: [entry]})
    proc, main, _ = _register(tmp_path, cur, None)
    assert proc.returncode != 0 and main is None
    assert not (tmp_path / "careg.json").exists()


def test_the_california_family_follows_every_release_by_deriving_from_the_new_tag(tmp_path):
    proc, _, _ = _register(tmp_path, _current(), None)
    assert proc.returncode == 0
    assert _ca(tmp_path)["containerDefinitions"][0]["image"].endswith(":ca-v99")
    # a later release on another tag gives another California tag: never left on an old base
    proc, _, _ = _register(tmp_path, _current(), None)
    assert proc.returncode == 0


def _release_setup(tmp_path, fail_check=False, fail_ca_push=False, core_ref=None, missing=(), hold=False, rm_ca_at_build=False, hold_prune=False):
    """The stand-ins for a release run: returns (env, calls.log path). missing: files the stand-in clone lacks. hold: `docker info`
    blocks until tmp_path/go exists (and touches tmp_path/started first). rm_ca_at_build: the shared build deletes
    Dockerfile.california from the working directory, as the 12-08 failure looked."""
    bindir, home, log = tmp_path / "bin", tmp_path / "home", tmp_path / "calls.log"
    bindir.mkdir(exist_ok=True)
    (home / "Developer/repos/ddp-open-states-dev").mkdir(parents=True, exist_ok=True)
    (home / "Developer/repos/ddp-open-states-dev/.env").write_text("GITHUB_PERSONAL_ACCESS_TOKEN=x\n")
    (tmp_path / "colima-test.sh").write_text('case "$1" in docker-host) echo unix:///stub.sock;; esac\n')
    taskdef = json.dumps({"family": "ddp-scrapers", "revision": 1, "executionRoleArn": "arn:role/e",
                          "containerDefinitions": [{"name": "scraper", "image": "stub/ddp-scrapers:v69", "environment": []}]})
    files = " ".join(f"{HERE}/{f}" for f in ("Dockerfile", "Dockerfile.california", "check-california-image.sh", "check-california-in-container.sh", "california_trial_taskdef.py") if f not in missing)
    stubs = {
        "docker": ((f'case "$1" in info) touch "{tmp_path}/started"; while [ ! -f "{tmp_path}/go" ]; do sleep 0.1; done;; esac; ' if hold else "")
                  + ('case "$*" in *"-f Dockerfile ."*) rm -f Dockerfile.california;; esac; ' if rm_ca_at_build else "")
                  + (f'case "$1" in builder) touch "{tmp_path}/pruning"; while [ ! -f "{tmp_path}/go" ]; do sleep 0.1; done;; esac; ' if hold_prune else "")
                  + 'case "$*" in *"push"*ca-v*) ' + ("exit 1" if fail_ca_push else "true") + ';; *os-update*) printf "RC=0\\nSSL=0\\nbill: 1\\n";; *DDP_CORE_COMMIT*) echo '
                   '1111111111111111111111111111111111111111;; *mariadbd*) ' + ("exit 1" if fail_check else "true") + ';; esac; exit 0'),
        "git": f'[ "$1" = clone ] || exit 0; for last; do :; done; mkdir -p "$last"; cp {files} "$last"/',
        "aws": (f"case \"$*\" in *describe-images*) echo v68 v69;; *describe-task-definition*) echo '{taskdef}';; "
                "*register-task-definition*) echo 7;; esac; exit 0"),
    }
    for name, body in stubs.items():
        f = bindir / name
        f.write_text(f'#!/usr/bin/env bash\necho "{name} $*" >> "{log}"\n{body}\n')
        f.chmod(0o755)
    e = {"PATH": f"{bindir}:{os.environ['PATH']}", "HOME": str(home), "DDP_COLIMA_TEST_SH": str(tmp_path / "colima-test.sh"), **_own_tmp(tmp_path)}
    if core_ref is not None:
        e["DDP_CORE_REF"] = core_ref
    return e, log


def _release_run(tmp_path, **kw):
    """Run the REAL release script end to end with stand-in docker, aws, git and colima commands that only log what they are asked."""
    e, log = _release_setup(tmp_path, **kw)
    p = subprocess.run(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=e, capture_output=True, text=True, timeout=120)
    return p, (log.read_text().splitlines() if log.exists() else [])


def test_one_release_builds_checks_pushes_and_registers_both_images_and_all_three_families(tmp_path):
    p, calls = _release_run(tmp_path)
    scratch = tmp_path / "scratch"
    assert p.returncode == 0, p.stdout[-800:] + p.stderr

    def first(pred):
        return next(i for i, c in enumerate(calls) if pred(c))

    shared_build = first(lambda c: c.startswith("docker build") and "-f Dockerfile ." in c)
    ca_build = first(lambda c: c.startswith("docker build") and "-f Dockerfile.california" in c)
    ca_check = first(lambda c: c.startswith("docker run") and "--entrypoint mariadbd" in c)
    pushes = [i for i, c in enumerate(calls) if c.startswith("docker push")]
    registers = [i for i, c in enumerate(calls) if "register-task-definition" in c]
    # the California image is built ON the image just built, and checked, before anything is pushed
    assert "--build-arg BASE_IMAGE=350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:v70" in calls[ca_build]
    assert " -t 350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:ca-v70 " in calls[ca_build]
    assert shared_build < ca_build < ca_check < pushes[0]
    assert [calls[i].split()[-1] for i in pushes] == [
        "350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:v70", "350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:ca-v70"]
    # then all three families, California's first (nothing launches it yet), the collection family last
    assert len(registers) == 3 and pushes[-1] < registers[0]
    # each registration reads its OWN definition, in this order: California's, the db family's, then ddp-scrapers'
    assert [calls[i].split("--cli-input-json ")[1].split()[0] for i in registers] == [
        f"file://{scratch}/taskdef-ca-register.json", f"file://{scratch}/taskdef-db-register.json", f"file://{scratch}/taskdef-register.json"]
    assert "ddp-scrapers-ca:7" in p.stdout and "ddp-scrapers-db:7" in p.stdout and "ddp-scrapers:7" in p.stdout
    assert json.loads(open(f"{scratch}/taskdef-ca-register.json").read())["family"] == "ddp-scrapers-ca"
    assert "run-task" not in "\n".join(calls)                                            # nothing is launched


def test_a_california_image_that_fails_its_checks_stops_the_release_before_any_push_or_registration(tmp_path):
    p, calls = _release_run(tmp_path, fail_check=True)   # the stand-in docker fails the in-image MariaDB check
    assert p.returncode != 0
    assert any(c.startswith("docker build") and "-f Dockerfile.california" in c for c in calls)
    assert not any(c.startswith("docker push") for c in calls)
    assert not any("register-task-definition" in c for c in calls)


def test_a_failed_california_push_registers_nothing_and_launches_nothing(tmp_path):
    # the shared image may already be pushed (an unused tag; the next run takes the next free one), but no task-definition
    # revision is registered, so nothing that runs has changed
    p, calls = _release_run(tmp_path, fail_ca_push=True)
    assert p.returncode != 0
    assert [c.split()[-1].rsplit(":", 1)[1] for c in calls if c.startswith("docker push")] == ["v70", "ca-v70"]
    assert not any("register-task-definition" in c for c in calls) and "run-task" not in "\n".join(calls)


def test_the_cli_refuses_a_family_other_than_the_two_california_ones(tmp_path):
    (tmp_path / "cur.json").write_text(json.dumps(_current()))
    for family, ok in (("ddp-scrapers", False), ("ddp-scrapers-db", False), ("ddp-scrapers-ca", True)):
        p = subprocess.run([sys.executable, os.path.join(HERE, "california_trial_taskdef.py"), str(tmp_path / "cur.json"),
                            str(tmp_path / f"{family}.json"), "ca-v99", family], capture_output=True, text=True)
        assert (p.returncode == 0) == ok, family
        assert (tmp_path / f"{family}.json").exists() == ok       # a refused family writes nothing


# ── OPEN-1148: DDP_CORE_REF pins the core the image carries ───────────────────────────────────────────────────────────
STUB_CORE = "1" * 40   # what the stand-in docker reports as /opt/openstates-core/DDP_CORE_COMMIT


def _shared_build(calls):
    return next(c for c in calls if c.startswith("docker build") and "-f Dockerfile ." in c)


def test_without_a_core_ref_the_build_gets_main_exactly_as_before(tmp_path):
    p, calls = _release_run(tmp_path)
    assert p.returncode == 0, p.stdout[-800:] + p.stderr
    assert "--build-arg OPENSTATES_CORE_REF=main " in _shared_build(calls)
    assert "(DDP_CORE_REF=main)" in p.stdout
    # nothing else changed about the build line
    assert "--no-cache --platform linux/arm64 --secret id=github_token,env=GITHUB_PERSONAL_ACCESS_TOKEN" in _shared_build(calls)


@pytest.mark.parametrize("ref", ["release-2026-12", "v1.4.0", "feature/x"])
def test_a_branch_or_tag_is_passed_through_to_the_build(tmp_path, ref):
    p, calls = _release_run(tmp_path, core_ref=ref)
    assert p.returncode == 0, p.stdout[-800:] + p.stderr
    assert f"--build-arg OPENSTATES_CORE_REF={ref} " in _shared_build(calls)


def test_a_full_sha_is_passed_to_the_build_and_the_release_goes_ahead_when_the_image_records_it(tmp_path):
    p, calls = _release_run(tmp_path, core_ref=STUB_CORE)
    assert p.returncode == 0, p.stdout[-800:] + p.stderr
    assert f"--build-arg OPENSTATES_CORE_REF={STUB_CORE} " in _shared_build(calls)
    assert any(c.startswith("docker push") for c in calls)


def test_an_image_that_carries_another_core_than_the_sha_asked_for_is_never_pushed_or_registered(tmp_path):
    asked = "034a1d5c235d195d55bf20c5b859da991339daf2"
    p, calls = _release_run(tmp_path, core_ref=asked)   # the stand-in image reports 1111...
    assert p.returncode != 0
    assert f"DDP_CORE_REF is {asked} but the image carries {STUB_CORE}" in p.stderr
    assert not any(c.startswith("docker push") for c in calls)
    assert not any("register-task-definition" in c for c in calls) and "run-task" not in "\n".join(calls)


@pytest.mark.parametrize("ref", ["034a1d5c", "034a1d5", "a" * 39, "-x", "a b", "x;rm", "$(id)", ".." + "a" * 120])
def test_a_ref_that_is_not_a_name_or_a_full_sha_stops_before_anything_is_built(tmp_path, ref):
    p, calls = _release_run(tmp_path, core_ref=ref)
    assert p.returncode != 0
    assert "DDP_CORE_REF" in p.stderr and "Nothing was built" in p.stderr
    assert calls == []          # not one docker, aws or git call


def test_the_california_build_takes_no_core_arg_because_it_is_built_on_the_shared_image(tmp_path):
    p, calls = _release_run(tmp_path, core_ref=STUB_CORE)
    ca = next(c for c in calls if c.startswith("docker build") and "-f Dockerfile.california" in c)
    assert "OPENSTATES_CORE_REF" not in ca
    assert "OPENSTATES_CORE_REF" not in open(os.path.join(HERE, "Dockerfile.california")).read()


def _dockerfile_core_step(tmp_path):
    """The Dockerfile's core/scrapers fetch step as a bash script, its paths moved into tmp_path, run with a stand-in git."""
    text = open(os.path.join(HERE, "Dockerfile")).read()
    m = re.search(r"\nRUN --mount=type=secret,id=github_token \\\n(.*?)\n\n", text, re.S)
    assert m, "the core fetch step was not found"
    body = m.group(1).replace("\\\n", " ")
    body = body.replace("/run/secrets/github_token", str(tmp_path / "token")).replace("/opt/", f"{tmp_path}/opt/")
    return body.replace("rm -rf", "echo removed")


def _run_core_step(tmp_path, ref, head=None):
    (tmp_path / "token").write_text("TKN")
    (tmp_path / "opt").mkdir(exist_ok=True)
    bindir = tmp_path / "gbin"
    bindir.mkdir(exist_ok=True)
    log = tmp_path / "git.log"
    # stand-in git: logs every call; `rev-parse HEAD` answers `head`; init/clone make the folder
    (bindir / "git").write_text(
        '#!/usr/bin/env bash\necho "git $*" >> "%s"\n'
        'case "$*" in *"rev-parse HEAD"*) echo "%s";; esac\n'
        'if [ "$1" = init ]; then mkdir -p "$3"; fi\n'
        'if [ "$1" = clone ]; then for l; do :; done; mkdir -p "$l"; fi\nexit 0\n' % (log, head or ref))
    os.chmod(bindir / "git", 0o755)
    env = {"PATH": f"{bindir}:/usr/bin:/bin", "OPENSTATES_CORE_REF": ref, "OPENSTATES_SCRAPERS_REF": "main"}
    p = subprocess.run(["bash", "-e", "-c", _dockerfile_core_step(tmp_path)], env=env, capture_output=True, text=True)
    return p, (log.read_text().splitlines() if log.exists() else [])


def test_the_dockerfile_still_clones_a_branch_exactly_as_before(tmp_path):
    p, calls = _run_core_step(tmp_path, "main")
    assert p.returncode == 0, p.stderr
    assert any(c.startswith("git clone --branch main --depth 1 https://x-access-token:TKN@github.com/Digital-Democracy-Project/openstates-core.git") for c in calls)
    assert not any(" fetch " in c for c in calls)


def test_the_dockerfile_fetches_a_full_sha_directly_and_records_it(tmp_path):
    sha = "034a1d5c235d195d55bf20c5b859da991339daf2"
    p, calls = _run_core_step(tmp_path, sha)
    assert p.returncode == 0, p.stderr
    assert any(c.endswith(f"fetch -q --depth 1 https://x-access-token:TKN@github.com/Digital-Democracy-Project/openstates-core.git {sha}") for c in calls)
    assert any(c.endswith("checkout -q FETCH_HEAD") for c in calls)
    assert not any("clone --branch" in c and "openstates-core" in c for c in calls)
    assert (tmp_path / "opt/openstates-core/DDP_CORE_COMMIT").read_text().strip() == sha


def test_the_dockerfile_stops_when_the_checked_out_commit_is_not_the_sha(tmp_path):
    sha = "034a1d5c235d195d55bf20c5b859da991339daf2"
    p, _ = _run_core_step(tmp_path, sha, head="f" * 40)
    assert p.returncode != 0
    assert not (tmp_path / "opt/openstates-core/DDP_CORE_COMMIT").exists()


# ── OPEN-1418: one run at a time, a private working directory, early file checks ───────────────────────────────────────
def _leftovers(tmp_path):
    scratch = tmp_path / "scratch"
    return sorted(x.name for x in scratch.iterdir() if x.name.startswith("ddp-open-states-deploy.")) if scratch.exists() else []


def test_a_second_concurrent_run_refuses_at_once_and_leaves_the_first_runs_directory_alone(tmp_path):
    e, log = _release_setup(tmp_path, hold=True)
    script = os.path.join(HERE, "deploy-scrapers-image.sh")
    first = subprocess.Popen(["bash", script], env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        for _ in range(100):
            if (tmp_path / "started").exists():
                break
            time.sleep(0.1)
        assert (tmp_path / "started").exists(), "the first run never reached docker info"
        dirs = _leftovers(tmp_path)
        assert len(dirs) == 1
        (tmp_path / "scratch" / dirs[0] / "marker").write_text("first run")
        second = subprocess.run(["bash", script], env=e, capture_output=True, text=True, timeout=30)
        assert second.returncode != 0
        assert "another deploy-scrapers-image.sh run is in progress" in second.stderr and f"pid {first.pid}" in second.stderr
        assert second.stdout == ""                                        # it did nothing before refusing
        assert _leftovers(tmp_path) == dirs                              # no second directory, the first one untouched
        assert (tmp_path / "scratch" / dirs[0] / "marker").read_text() == "first run"
        assert (tmp_path / "scratch" / "lock" / "pid").read_text().strip() == str(first.pid)   # the refused run kept the lock
    finally:
        (tmp_path / "go").write_text("")
        out, err = first.communicate(timeout=60)
    assert first.returncode == 0, out[-500:] + err
    assert _leftovers(tmp_path) == [] and not (tmp_path / "scratch" / "lock").exists()


def test_a_clone_without_dockerfile_california_stops_at_the_early_check_before_any_build(tmp_path):
    p, calls = _release_run(tmp_path, missing=("Dockerfile.california",))
    assert p.returncode != 0 and "Dockerfile.california is missing from the working directory" in p.stderr
    assert "Nothing was pushed or registered" in p.stderr
    joined = "\n".join(calls)
    assert "docker build " not in joined and "docker login" not in joined and "describe-images" not in joined
    assert _leftovers(tmp_path) == []


@pytest.mark.parametrize("name", ["Dockerfile", "check-california-image.sh", "check-california-in-container.sh", "california_trial_taskdef.py"])
def test_every_file_the_later_steps_read_is_checked_early(tmp_path, name):
    p, calls = _release_run(tmp_path, missing=(name,))
    assert p.returncode != 0 and f"{name} is missing from the working directory" in p.stderr
    assert not any(c.startswith("docker build ") for c in calls)


def test_a_file_that_vanishes_during_the_shared_build_stops_step_4b_naming_the_directory(tmp_path):
    p, calls = _release_run(tmp_path, rm_ca_at_build=True)
    assert p.returncode != 0
    assert "Dockerfile.california is missing from the working directory" in p.stderr and "ddp-open-states-deploy." in p.stderr
    assert "checked again before the California build" in p.stderr
    assert sum(c.startswith("docker build ") for c in calls) == 1        # the shared build ran; the California build did not
    assert not any(c.startswith("docker push") for c in calls)
    assert _leftovers(tmp_path) == []


def test_a_normal_run_prints_the_same_steps_plus_only_the_directory_and_pid_line(tmp_path):
    p, calls = _release_run(tmp_path)
    assert p.returncode == 0, p.stdout[-800:] + p.stderr
    assert [l for l in p.stdout.splitlines() if l.startswith("==> ")] == [
        "==> 0a. Which Docker: the test VM on DDP-HOT, never the main VM (OPEN-860)",
        "==> 0. AWS access (IAM credentials come from the dev .env, as in every earlier deploy)",
        "==> 1. Fresh clone of main + build token (the token copy is deleted when this script exits)",
        "==> 2. Next unused tag (ECR is immutable)",
        "==> 3. Build (--no-cache is required: both forks are cloned from main at build time)",
        "==> 4. Verify inside the image BEFORE pushing",
        "==> 4b. California image (OPEN-1131): Dockerfile.california built ON "
        "350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:v70 and checked before anything is pushed",
        "==> Verify inside the image BEFORE pushing (no network, no download)",   # check-california-image.sh's own heading
        "==> 5. Push 350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:v70 and 350941939790.dkr.ecr.us-east-1.amazonaws.com/ddp-scrapers:ca-v70",
        "==> 6. Going live: register a new task-definition revision pointing at v70"] + [
        l for l in p.stdout.splitlines() if l.startswith("==> DONE")]
    new = [l for l in p.stdout.splitlines() if l.startswith("this run: ")]
    assert len(new) == 1 and re.fullmatch(r"this run: pid \d+, working directory \S+/scratch/ddp-open-states-deploy\.\w{6} \(removed on exit\)", new[0])
    assert "STOP" not in p.stderr


def test_the_lock_and_the_private_directory_are_removed_on_success_and_on_a_failed_step(tmp_path):
    for kw in ({}, {"fail_check": True}):
        p, _ = _release_run(tmp_path, **kw)
        assert (p.returncode == 0) == (not kw)
        assert _leftovers(tmp_path) == [] and not (tmp_path / "scratch" / "lock").exists()


def test_the_token_copy_lives_only_in_the_private_directory_that_is_removed(tmp_path):
    p, calls = _release_run(tmp_path)
    assert not list((tmp_path / "scratch").rglob(".env")) and _leftovers(tmp_path) == []


def test_a_test_run_never_touches_the_real_tmp_working_directory_logs_taskdefs_or_lock(tmp_path):
    """The script's own tests once ran with the fixed /tmp/ddp-open-states-deploy and /tmp/deploy-v70.log and wiped a real
    build's clone. A run with the test environment must leave every real path as it was (listing and mtimes)."""
    def snap():
        out = {}
        for pth in ["/tmp/ddp-open-states-deploy", "/tmp/deploy-scrapers-image.lock", "/tmp/deploy-v70.log", "/tmp/deploy-ca-v70.log",
                    "/tmp/taskdef-current.json", "/tmp/taskdef-db-current.json", "/tmp/taskdef-db-describe.err",
                    "/tmp/taskdef-db-describe.rc", "/tmp/taskdef-register.json", "/tmp/taskdef-db-register.json",
                    "/tmp/taskdef-ca-register.json"]:
            st = os.stat(pth) if os.path.exists(pth) else None
            out[pth] = None if st is None else (st.st_ino, st.st_mtime_ns, sorted(os.listdir(pth)) if os.path.isdir(pth) else None)
        return out
    before = snap()
    for kw in ({}, {"fail_check": True}, {"missing": ("Dockerfile.california",)}):
        _release_run(tmp_path, **kw)
    other = tmp_path / "other"
    other.mkdir()
    _run_script(other)
    assert snap() == before


def test_the_lock_is_held_until_the_exit_cleanup_has_finished_pruning_the_test_vm(tmp_path):
    e, log = _release_setup(tmp_path, hold_prune=True)
    script = os.path.join(HERE, "deploy-scrapers-image.sh")
    first = subprocess.Popen(["bash", script], env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        for _ in range(300):
            if (tmp_path / "pruning").exists():
                break
            time.sleep(0.1)
        assert (tmp_path / "pruning").exists(), "the first run never reached its exit cleanup"
        assert _leftovers(tmp_path) == []                                  # its directory is already gone ...
        second = subprocess.run(["bash", script], env=e, capture_output=True, text=True, timeout=30)
        assert second.returncode != 0 and "in progress" in second.stderr   # ... but the lock is still held
    finally:
        (tmp_path / "go").write_text("")
        first.communicate(timeout=60)
    assert not (tmp_path / "scratch" / "lock").exists()


def test_an_interrupted_run_removes_its_directory_and_lock(tmp_path):
    e, log = _release_setup(tmp_path, hold=True)
    first = subprocess.Popen(["bash", os.path.join(HERE, "deploy-scrapers-image.sh")], env=e, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    for _ in range(100):
        if (tmp_path / "started").exists():
            break
        time.sleep(0.1)
    assert (tmp_path / "started").exists() and _leftovers(tmp_path) and (tmp_path / "scratch" / "lock").exists()
    first.terminate()                                                      # SIGTERM to this one child only
    (tmp_path / "go").write_text("")                                       # let the blocked stub `docker info` return
    first.communicate(timeout=60)
    assert first.returncode != 0
    assert _leftovers(tmp_path) == [] and not (tmp_path / "scratch" / "lock").exists()
