"""
Tests for probe-on-fargate (OPEN-460): which states are launched, what each task is told to run, how waves and
retries behave, and how the results are read back. No AWS is called: every ECS client here is a fake.
"""

import importlib.machinery
import importlib.util
import json
import os
import sys
from unittest.mock import patch

_HERE = os.path.dirname(os.path.abspath(__file__))
_LOADER = importlib.machinery.SourceFileLoader("probe_on_fargate", os.path.join(_HERE, "probe-on-fargate"))
_SPEC = importlib.util.spec_from_loader("probe_on_fargate", _LOADER)
pof = importlib.util.module_from_spec(_SPEC)
sys.modules["probe_on_fargate"] = pof
_LOADER.exec_module(pof)


class _FakeEcs:
    def __init__(self, fail_first=(), fail_always=(), raise_for=()):
        self.calls = []
        self.fail_first = set(fail_first)
        self.fail_always = set(fail_always)
        self.raise_for = set(raise_for)
        self.described = []

    def run_task(self, **kw):
        state = kw["overrides"]["containerOverrides"][0]["command"][0]
        self.calls.append(kw)
        if state in self.raise_for:
            raise RuntimeError("ThrottlingException")
        if state in self.fail_always or (state in self.fail_first and sum(
                1 for c in self.calls if c["overrides"]["containerOverrides"][0]["command"][0] == state) == 1):
            return {"tasks": [], "failures": [{"reason": "RESOURCE:CPU"}]}
        return {"tasks": [{"taskArn": f"arn:aws:ecs:us-east-1:000000000000:task/ddp-scrapers/id-{state}",
                           "taskDefinitionArn": "arn:aws:ecs:us-east-1:000000000000:task-definition/ddp-scrapers:42"}], "failures": []}

    def describe_tasks(self, cluster, tasks):
        self.described.append(list(tasks))
        return {"tasks": [
            {"taskArn": f"arn:x:task/ddp-scrapers/{t}", "lastStatus": "STOPPED" if t != "id-ga" else "RUNNING",
             "stoppedReason": "Essential container in task exited",
             "containers": [{"exitCode": {"id-co": 0, "id-in": 2, "id-wy": 2, "id-oh": 4}.get(t, 0)}]}
            for t in tasks
        ], "failures": []}


def _called_states(ecs):
    return [c["overrides"]["containerOverrides"][0]["command"][0] for c in ecs.calls]


# ── which states ─────────────────────────────────────────────────────────────


def test_probeable_states_takes_every_bills_scraper_maps_usa_and_skips_michigan(tmp_path):
    for name, has in {"ak": "file", "usa": "file", "mi": "file", "xx": "dir", "utils": None, "ya": "nothing"}.items():
        d = tmp_path / name
        d.mkdir()
        if has == "file":
            (d / "bills.py").write_text("")
        elif has == "dir":
            (d / "bills").mkdir()
        elif has == "nothing":
            (d / "people.py").write_text("")
    (tmp_path / "stray.txt").write_text("")
    assert pof.probeable_states(str(tmp_path), {"mi"}) == ["ak", "us", "xx"]


def test_refusal_covers_michigan_nothing_to_launch_and_a_prod_prefix():
    assert "mi" in pof.refusal(["co", "mi"], "dev-probe-all-x", {"mi"})
    assert "no states" in pof.refusal([], "dev-probe-all-x", {"mi"})
    for prefix in ("prod", "PROD", "/prod/", "prod/probe"):
        assert "'prod'" in pof.refusal(["co"], prefix, {"mi"})
    assert pof.refusal(["co", "ga"], "dev-probe-all-20261030", {"mi"}) is None


def test_refusal_does_not_refuse_florida_despite_sharing_the_cookie_provider_profile():
    """AC: the probe's refusal and the manifest agree for every state -- fl shares waf.profile:
    cookie_provider with mi but is not in the manifest's refused set."""
    assert pof.refusal(["fl"], "dev-probe-all-x", {"mi"}) is None


def test_refused_states_reads_waf_fargate_safe_not_a_hard_coded_set():
    manifest = {
        "mi": {"waf": {"fargate_safe": False}},
        "fl": {"waf": {"fargate_safe": True}},
        "xx": {"waf": {"fargate_safe": False}},
    }
    assert pof.refused_states(manifest) == {"mi", "xx"}


def test_refused_states_agrees_with_the_real_manifest():
    from validate_jurisdictions import load_and_validate

    manifest, problems = load_and_validate(pof.HERE + "/jurisdictions.yaml")
    assert not problems, problems
    assert pof.refused_states(manifest) == {"mi"}  # OPEN-1681: in is fargate_safe true again (the probe stops refusing it)


# ── what each task is told to run ────────────────────────────────────────────


def test_each_task_runs_the_probe_with_its_own_run_id_prefix_and_limits():
    ecs = _FakeEcs()
    task_id, error, revision = pof.launch_one(ecs, "co", "probe-co-20261030", "dev-probe-all-20261030", 10, 200)
    assert (task_id, error, revision) == ("id-co", None, "42")
    call = ecs.calls[0]
    assert call["cluster"] == "ddp-scrapers" and call["taskDefinition"] == "ddp-scrapers" and call["launchType"] == "FARGATE"
    assert call["networkConfiguration"]["awsvpcConfiguration"]["assignPublicIp"] == "ENABLED"
    override = call["overrides"]["containerOverrides"][0]
    assert override["name"] == "scraper"
    assert override["command"] == ["co", "--fargate", "--sample-bills", "10", "--max-objects", "200"]
    env = {e["name"]: e["value"] for e in override["environment"]}
    assert env == {"RUNNER_SCRIPT": "verify-jurisdiction", "RUN_ID": "probe-co-20261030", "MEMORY_PREFIX": "dev-probe-all-20261030"}


def test_a_launch_failure_or_exception_is_reported_not_raised():
    ecs = _FakeEcs(fail_always={"ga"}, raise_for={"oh"})
    assert pof.launch_one(ecs, "ga", "r", "p", 1, 1) == (None, "RESOURCE:CPU", None)
    task_id, error, _revision = pof.launch_one(ecs, "oh", "r", "p", 1, 1)
    assert task_id is None and "ThrottlingException" in error


# ── waves and retry ──────────────────────────────────────────────────────────


def test_launch_all_launches_in_waves_with_a_pause_between_them():
    ecs, pauses = _FakeEcs(), []
    entries = pof.launch_all(ecs, ["a", "b", "c", "d", "e"], "20261030", "dev-probe-all-20261030", 10, 200, 2, 30, sleep=pauses.append)
    assert _called_states(ecs) == ["a", "b", "c", "d", "e"]
    assert pauses == [30, 30]  # three waves of 2, 2 and 1
    assert all(e["task_id"] and e["error"] is None for e in entries.values())
    assert entries["a"]["run_id"] == "probe-a-20261030"


def test_a_state_that_could_not_be_placed_is_retried_once_after_the_last_wave():
    ecs, pauses = _FakeEcs(fail_first={"b"}), []
    entries = pof.launch_all(ecs, ["a", "b", "c"], "20261030", "p", 1, 1, 2, 30, sleep=pauses.append)
    assert _called_states(ecs) == ["a", "b", "c", "b"]
    assert entries["b"]["task_id"] == "id-b" and entries["b"]["error"] is None


def test_a_state_that_fails_twice_stays_not_launched_with_its_reason():
    ecs = _FakeEcs(fail_always={"b"})
    entries = pof.launch_all(ecs, ["a", "b"], "20261030", "p", 1, 1, 5, 0, sleep=lambda s: None)
    assert _called_states(ecs).count("b") == 2
    assert entries["b"]["task_id"] is None and entries["b"]["error"] == "RESOURCE:CPU"
    assert entries["a"]["task_id"] == "id-a"


# ── reading the results back ─────────────────────────────────────────────────


def test_status_names_what_each_exit_code_means_and_counts_the_outcomes():
    entries = {
        "co": {"run_id": "r", "task_id": "id-co", "error": None},
        "ga": {"run_id": "r", "task_id": "id-ga", "error": None},
        "in": {"run_id": "r", "task_id": "id-in", "error": None},
        "oh": {"run_id": "r", "task_id": "id-oh", "error": None},
        "tx": {"run_id": "r", "task_id": None, "error": "RESOURCE:CPU"},
    }
    ecs = _FakeEcs()
    status = pof.read_status(ecs, entries)
    assert ecs.described == [["id-co", "id-ga", "id-in", "id-oh"]]  # the unlaunched state is not asked about
    text = pof.format_status(entries, status)
    assert "finished, uploaded" in text and "image does not know an option" in text and "upload failed" in text
    assert "NOT LAUNCHED" in text and "RESOURCE:CPU" in text
    assert "5 state(s): 1 finished and uploaded, 2 stopped otherwise, 1 still running, 1 not launched" in text


# ── main ─────────────────────────────────────────────────────────────────────


def test_dry_run_prints_the_plan_and_calls_nothing(tmp_path, capsys):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("a dry run must not reach AWS")):
        assert pof.main(["co", "ga", "--dry-run", "--date", "20261030", "--out", str(tmp_path / "o")]) == 0
    out = capsys.readouterr().out
    assert "2 state(s)" in out and "dev-probe-all-20261030" in out and not (tmp_path / "o").exists()


def test_main_refuses_michigan_and_a_prod_prefix_before_calling_aws(tmp_path):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not reach AWS")):
        assert pof.main(["mi", "--out", str(tmp_path)]) == 3
        assert pof.main(["co", "--prefix", "prod", "--out", str(tmp_path)]) == 3
        assert pof.main(["--out", str(tmp_path)]) == 3  # nothing to launch


def test_main_does_not_refuse_florida_before_calling_aws(tmp_path):
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs):
        assert pof.main(["fl", "--out", str(tmp_path)]) == 0
    assert _called_states(ecs) == ["fl"]


def test_main_fails_closed_when_the_manifest_cannot_be_read(tmp_path):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not reach AWS")):
        code = pof.main(["co", "--out", str(tmp_path), "--manifest", str(tmp_path / "does-not-exist.yaml")])
    assert code == 3


def test_main_fails_closed_when_the_manifest_does_not_validate(tmp_path):
    import yaml

    from test_validate_jurisdictions import _valid_entry

    bad = _valid_entry()
    del bad["waf"]["fargate_safe"]
    manifest_path = tmp_path / "jurisdictions.yaml"
    manifest_path.write_text(yaml.safe_dump({"co": bad}))
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not reach AWS")):
        code = pof.main(["co", "--out", str(tmp_path), "--manifest", str(manifest_path)])
    assert code == 3


def test_all_reads_the_scrapers_directory(tmp_path, capsys):
    for name in ("ak", "mi", "usa"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "bills.py").write_text("")
    assert pof.main(["--all", "--dry-run", "--scrapers-dir", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "2 state(s)" in out and out.rstrip().endswith("ak us")  # Michigan is left out, usa becomes us


def test_a_launch_is_recorded_and_status_reads_it_back(tmp_path, capsys):
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs), patch.object(pof.time, "sleep", lambda s: None):
        assert pof.main(["co", "wy", "--date", "20261030", "--out", str(tmp_path)]) == 0
        record = json.loads((tmp_path / "launched.json").read_text())
        assert record["prefix"] == "dev-probe-all-20261030" and set(record["entries"]) == {"co", "wy"}
        assert pof.main(["--status", "--out", str(tmp_path)]) == 0
    assert "image does not know an option" in capsys.readouterr().out


def test_a_launch_with_a_state_that_never_started_exits_nonzero(tmp_path):
    with patch.object(pof, "_ecs_client", return_value=_FakeEcs(fail_always={"ga"})), patch.object(pof.time, "sleep", lambda s: None):
        assert pof.main(["co", "ga", "--out", str(tmp_path), "--wave-pause", "0"]) == 1
    assert json.loads((tmp_path / "launched.json").read_text())["entries"]["ga"]["task_id"] is None


def test_status_without_a_launch_record_says_so(tmp_path):
    assert pof.main(["--status", "--out", str(tmp_path)]) == 3


# ── review fixes: duplicates, idempotent retries, checkpoints, reruns, revisions ──


def test_states_are_normalised_and_deduplicated_before_anything_is_launched():
    assert pof.normalize_states(["CO", "usa", "us", "co", "ga"]) == ["co", "us", "ga"]


def test_main_launches_one_task_per_state_however_it_is_spelled(tmp_path):
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs), patch.object(pof.time, "sleep", lambda s: None):
        assert pof.main(["co", "CO", "usa", "us", "--out", str(tmp_path)]) == 0
    assert _called_states(ecs) == ["co", "us"]
    assert set(json.loads((tmp_path / "launched.json").read_text())["entries"]) == {"co", "us"}


def test_the_idempotency_token_is_stable_per_state_and_differs_between_states_and_prefixes():
    a = pof.client_token("dev-probe-all-20261030", "probe-co-20261030")
    assert a == pof.client_token("dev-probe-all-20261030", "probe-co-20261030")
    assert a != pof.client_token("dev-probe-all-20261030", "probe-ga-20261030")
    assert a != pof.client_token("dev-probe-all-20261101", "probe-co-20261030")
    assert len(a) <= 64 and a.isalnum()


class _AcceptsThenTimesOut:
    """ECS accepted the first request but the answer never arrived; a repeat with the same token returns the same task."""

    def __init__(self):
        self.started = {}
        self.timed_out = False

    def run_task(self, **kw):
        token = kw["clientToken"]
        if token not in self.started:
            self.started[token] = f"arn:x:task/ddp-scrapers/t{len(self.started)}"
            if not self.timed_out:
                self.timed_out = True
                raise TimeoutError("read timeout")
        return {"tasks": [{"taskArn": self.started[token], "taskDefinitionArn": "arn:x:task-definition/ddp-scrapers:42"}], "failures": []}


def test_a_retry_after_a_timeout_that_hid_a_success_does_not_start_a_second_task():
    ecs = _AcceptsThenTimesOut()
    entries = pof.launch_all(ecs, ["co"], "20261030", "p", 1, 1, 5, 0, sleep=lambda s: None)
    assert len(ecs.started) == 1 and entries["co"]["task_id"] == "t0"


def test_every_launch_is_checkpointed_so_an_interruption_leaves_the_task_ids(tmp_path):
    class Interrupted(_FakeEcs):
        def run_task(self, **kw):
            if len(self.calls) == 2:
                raise KeyboardInterrupt
            return super().run_task(**kw)

    import pytest

    with patch.object(pof, "_ecs_client", return_value=Interrupted()), patch.object(pof.time, "sleep", lambda s: None):
        with pytest.raises(KeyboardInterrupt):
            pof.main(["a", "b", "c", "d", "--out", str(tmp_path)])
    entries = json.loads((tmp_path / "launched.json").read_text())["entries"]
    assert [s for s, e in entries.items() if e["task_id"]] == ["a", "b"]


def test_the_checkpoint_is_written_before_the_first_launch_and_after_each(tmp_path):
    seen = []
    pof.launch_all(_FakeEcs(), ["a", "b"], "20261030", "p", 1, 1, 5, 0, sleep=lambda s: None,
                   checkpoint=lambda e: seen.append(sum(1 for v in e.values() if v["task_id"])))
    assert seen == [0, 1, 2]


def test_a_rerun_into_an_existing_record_is_refused_before_aws_and_leaves_it_alone(tmp_path):
    (tmp_path / "launched.json").write_text('{"entries": {"co": {"task_id": "keep-me"}}}')
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not reach AWS")):
        assert pof.main(["co", "--out", str(tmp_path)]) == 3
    assert "keep-me" in (tmp_path / "launched.json").read_text()


def test_the_task_definition_revision_is_recorded_and_a_mixed_batch_is_flagged():
    ecs = _FakeEcs()
    entries = pof.launch_all(ecs, ["co", "ga"], "20261030", "p", 1, 1, 5, 0, sleep=lambda s: None)
    assert entries["co"]["revision"] == "42"
    status = {"co": ("STOPPED", 0, None), "ga": ("STOPPED", 0, None)}
    assert "revision(s) used: 42" in pof.format_status(entries, status) and "MIXED" not in pof.format_status(entries, status)
    entries["ga"]["revision"] = "43"
    assert "MIXED" in pof.format_status(entries, status)


def test_the_record_is_claimed_before_any_aws_call(tmp_path):
    seen = []

    class Watching(_FakeEcs):
        def run_task(self, **kw):
            seen.append((tmp_path / "launched.json").exists())
            return super().run_task(**kw)

    with patch.object(pof, "_ecs_client", return_value=Watching()), patch.object(pof.time, "sleep", lambda s: None):
        assert pof.main(["co", "--out", str(tmp_path)]) == 0
    assert seen == [True]


def test_the_final_state_list_is_deduplicated_for_all_as_well(tmp_path, capsys):
    for name in ("us", "usa", "ak"):  # a hypothetical tree with both spellings of one jurisdiction
        (tmp_path / name).mkdir()
        (tmp_path / name / "bills.py").write_text("")
    assert pof.main(["--all", "--dry-run", "--scrapers-dir", str(tmp_path)]) == 0
    assert capsys.readouterr().out.rstrip().endswith("ak us")


class _IdempotentEcs:
    """ECS as far as launching goes: one task per idempotency token; can be interrupted right after accepting a request."""

    def __init__(self, interrupt_after_accepting=None):
        self.tasks = {}
        self.interrupt_after_accepting = interrupt_after_accepting

    def run_task(self, **kw):
        token = kw["clientToken"]
        state = kw["overrides"]["containerOverrides"][0]["command"][0]
        fresh = token not in self.tasks
        self.tasks.setdefault(token, f"t-{state}")
        if fresh and state == self.interrupt_after_accepting:
            self.interrupt_after_accepting = None
            raise KeyboardInterrupt  # ECS has the task, the launcher never saw the answer
        return {"tasks": [{"taskArn": f"arn:x:task/ddp-scrapers/{self.tasks[token]}",
                           "taskDefinitionArn": "arn:x:task-definition/ddp-scrapers:42"}], "failures": []}


def test_an_interrupted_launch_is_recovered_by_rerunning_with_the_same_date_and_a_new_folder(tmp_path):
    import pytest

    ecs = _IdempotentEcs(interrupt_after_accepting="c")
    with patch.object(pof, "_ecs_client", return_value=ecs), patch.object(pof.time, "sleep", lambda s: None):
        with pytest.raises(KeyboardInterrupt):
            pof.main(["a", "b", "c", "d", "--date", "20261030", "--out", str(tmp_path / "first")])
        first = json.loads((tmp_path / "first" / "launched.json").read_text())["entries"]
        assert [s for s, e in first.items() if e["task_id"]] == ["a", "b"]  # c was accepted but its id was lost
        assert pof.main(["a", "b", "c", "d", "--date", "20261030", "--out", str(tmp_path / "second")]) == 0
    second = json.loads((tmp_path / "second" / "launched.json").read_text())["entries"]
    assert {s: e["task_id"] for s, e in second.items()} == {"a": "t-a", "b": "t-b", "c": "t-c", "d": "t-d"}
    assert len(ecs.tasks) == 4  # four tasks in all: nothing was started twice


# ── OPEN-1011: --save-documents is passed through into the task command ──────


def test_task_command_is_unchanged_by_default_and_carries_save_documents_when_asked():
    base = ["wv", "--fargate", "--sample-bills", "10", "--max-objects", "200"]
    assert pof.task_command("wv", 10, 200) == base
    assert pof.task_command("wv", 10, 200, 0) == base
    assert pof.task_command("wv", 10, 200, 3) == base + ["--save-documents", "3"]
    assert pof.task_overrides("wv", "r", "p", 10, 200)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_save_documents_to_every_task_and_the_default_does_not(tmp_path):
    for n, tail in ((0, []), (3, ["--save-documents", "3"])):
        ecs = _FakeEcs()
        pof.launch_all(ecs, ["wv", "ks"], "20261129", "dev-probe-x", 10, 200, 20, 0, sleep=lambda s: None, save_documents=n)
        assert [c["overrides"]["containerOverrides"][0]["command"][1:] for c in ecs.calls] == [
            ["--fargate", "--sample-bills", "10", "--max-objects", "200"] + tail] * 2


def test_dry_run_shows_the_flag_in_the_task_command_and_the_default_output_is_unchanged(tmp_path, capsys):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["wv", "--dry-run", "--date", "20261129", "--out", str(tmp_path / "o")]) == 0
        default = capsys.readouterr().out
        assert pof.main(["wv", "--dry-run", "--save-documents", "3", "--date", "20261129", "--out", str(tmp_path / "o")]) == 0
        used = capsys.readouterr().out
    assert "save-documents" not in default and default.count("\n") == 1
    assert used.startswith(default) and "--save-documents 3" in used.splitlines()[-1]


def test_main_rejects_a_negative_save_documents():
    import pytest

    with pytest.raises(SystemExit):
        pof.main(["wv", "--dry-run", "--save-documents", "-1"])


# ── OPEN-1021: --save-pages is passed through into the task command ──────────

_PAGE_URLS = ["https://leg.colorado.gov/bills/HB26-1033", "https://leg.colorado.gov/bills/SB26-080?a=1&b=2 x"]


def test_task_command_carries_save_pages_only_when_asked_for_and_each_url_is_one_argument():
    base = ["co", "--fargate", "--sample-bills", "10", "--max-objects", "400"]
    assert pof.task_command("co", 10, 400) == base
    assert pof.task_command("co", 10, 400, 0, None) == base and pof.task_command("co", 10, 400, 0, []) == base
    assert pof.task_command("co", 10, 400, 0, _PAGE_URLS) == base + ["--save-pages", *_PAGE_URLS]
    assert pof.task_command("co", 10, 400, 3, _PAGE_URLS) == base + ["--save-documents", "3", "--save-pages", *_PAGE_URLS]
    assert pof.task_overrides("co", "r", "p", 10, 400)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_save_pages_to_the_task():
    ecs = _FakeEcs()
    pof.launch_all(ecs, ["co"], "20261129", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, save_pages=_PAGE_URLS)
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-3:] == ["--save-pages", *_PAGE_URLS]


def test_dry_run_shows_save_pages_shell_quoted_and_the_default_output_is_unchanged(tmp_path, capsys):
    import shlex

    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["co", "--dry-run", "--date", "20261129", "--out", str(tmp_path / "o")]) == 0
        default = capsys.readouterr().out
        assert pof.main(["co", "--dry-run", "--date", "20261129", "--out", str(tmp_path / "o"), "--save-pages", *_PAGE_URLS]) == 0
        used = capsys.readouterr().out
    assert "save-pages" not in default and default.count("\n") == 1
    last = used.splitlines()[-1]
    assert used.startswith(default) and "--save-pages https://leg.colorado.gov/bills/HB26-1033 " in last
    assert shlex.split(last)[-1] == _PAGE_URLS[1]  # the URL with a space and an & survives a shell round trip


def test_save_pages_needs_one_state_and_at_most_eight_urls():
    import pytest

    nine = [f"https://leg.colorado.gov/bills/HB26-{n}" for n in range(1000, 1009)]
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        for argv in (["co", "--dry-run", "--save-pages", *nine], ["--all", "--dry-run", "--save-pages", nine[0]],
                     ["co", "ga", "--dry-run", "--save-pages", nine[0]], ["--dry-run", "--save-pages", nine[0]]):
            with pytest.raises(SystemExit):
                pof.main(argv)
    assert pof.main(["co", "--dry-run", "--save-pages", *nine[:8]]) == 0


# ── OPEN-1096: --save-bill-pages FILE is passed to the task as its text, with a size check ──

_LIST_TEXT = "# co 2026 run 1\n" + "\n".join(f"https://leg.colorado.gov/bills/HB26-{n}" for n in range(1000, 1004)) + "\n"


def _list_file(tmp_path, text=_LIST_TEXT):
    path = tmp_path / f"list-{len(list(tmp_path.glob('list-*.txt')))}.txt"  # a new file each call
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_task_command_carries_the_bill_pages_text_as_one_argument_only_when_asked_for():
    base = ["co", "--fargate", "--sample-bills", "10", "--max-objects", "400"]
    assert pof.task_command("co", 10, 400, 0, None, None) == base == pof.task_command("co", 10, 400, 0, None, "")
    assert pof.task_command("co", 10, 400, 0, None, _LIST_TEXT) == base + ["--save-bill-pages-text", _LIST_TEXT]
    assert pof.task_overrides("co", "r", "p", 10, 400)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_the_bill_pages_text_to_the_task():
    ecs = _FakeEcs()
    pof.launch_all(ecs, ["co"], "20261130", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, bill_pages=_LIST_TEXT)
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-2:] == ["--save-bill-pages-text", _LIST_TEXT]


def test_dry_run_shows_the_bill_pages_command_and_the_default_output_is_unchanged(tmp_path, capsys):
    import shlex

    path = _list_file(tmp_path)
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["co", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o")]) == 0
        default = capsys.readouterr().out
        assert pof.main(["co", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o"), "--save-bill-pages", path]) == 0
        used = capsys.readouterr().out
    assert "bill-pages" not in default and used.startswith(default)
    assert shlex.split(used.split("task command: ", 1)[1])[-1] == _LIST_TEXT


def test_bill_pages_need_one_state_one_list_at_most_sixty_urls_and_a_size_ecs_accepts(tmp_path):
    import pytest

    sixty_one = _list_file(tmp_path, "\n".join(f"https://a.test/{n}" for n in range(61)))
    empty = _list_file(tmp_path, "# header only\n")
    ok = _list_file(tmp_path)
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        for argv in (["co", "--dry-run", "--save-bill-pages", sixty_one], ["co", "--dry-run", "--save-bill-pages", empty],
                     ["--all", "--dry-run", "--save-bill-pages", ok], ["co", "ga", "--dry-run", "--save-bill-pages", ok],
                     ["co", "--dry-run", "--save-bill-pages", ok, "--save-pages", "https://a.test/x"],
                     ["co", "--dry-run", "--save-bill-pages", str(tmp_path / "nope.txt")]):
            with pytest.raises(SystemExit):
                pof.main(argv)
    sixty = _list_file(tmp_path, "# co 2026 run 1\n" + "\n".join(f"https://leg.colorado.gov/bill/{n:04d}?session=2026&x={'y' * 60}" for n in range(60)))
    assert pof.main(["co", "--dry-run", "--save-bill-pages", sixty]) == 0


def test_a_list_too_long_for_the_ecs_overrides_is_refused_before_launch_with_the_measured_limit(tmp_path, capsys):
    import pytest

    url = "https://leg.colorado.gov/" + "a" * 135  # 60 x 160 characters is over 8192 once JSON-encoded
    too_long = _list_file(tmp_path, "\n".join(f"{url}{n:02d}" for n in range(60)))
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        with pytest.raises(SystemExit):
            pof.main(["co", "--save-bill-pages", too_long, "--out", str(tmp_path / "o")])
    assert "ECS allows 8192" in capsys.readouterr().err
    # the guard measures the very structure ECS receives: a list just under the limit is accepted and fits
    fits = "\n".join(f"https://leg.colorado.gov/{'a' * 95}{n:02d}" for n in range(60))
    assert len(json.dumps(pof.task_overrides("co", "probe-co-20261130", "dev-probe-co-20261130", 10, 400, 0, None, fits))) < pof.MAX_OVERRIDES_CHARS
    assert pof.main(["co", "--dry-run", "--save-bill-pages", _list_file(tmp_path, fits)]) == 0


def test_a_key_url_in_the_list_is_refused_before_launch_and_never_printed(tmp_path, capsys):
    import pytest

    path = _list_file(tmp_path, "https://leg.colorado.gov/bills/1\nhttps://leg.colorado.gov/bills/2?apikey=SECRET999\n")
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        with pytest.raises(SystemExit):
            pof.main(["co", "--dry-run", "--save-bill-pages", path])
    err = capsys.readouterr()
    assert "'key='" in err.err and "SECRET999" not in err.err + err.out
    ok = _list_file(tmp_path, "https://leg.colorado.gov/bill/keyword\nhttps://leg.colorado.gov/bills/key=1\n")  # path only: fine
    assert pof.main(["co", "--dry-run", "--save-bill-pages", ok]) == 0


# ── OPEN-1122: --save-vote-pages is one flag in the task command, only with a bill-pages list, only for ms and nd ──


def test_task_command_carries_save_vote_pages_only_when_asked_for():
    base = ["ms", "--fargate", "--sample-bills", "10", "--max-objects", "400", "--save-bill-pages-text", _LIST_TEXT]
    assert pof.task_command("ms", 10, 400, 0, None, _LIST_TEXT) == base
    assert pof.task_command("ms", 10, 400, 0, None, _LIST_TEXT, vote_pages=True) == base + ["--save-vote-pages"]
    assert pof.task_overrides("ms", "r", "p", 10, 400, 0, None, _LIST_TEXT, vote_pages=True)["containerOverrides"][0]["command"][-1] == "--save-vote-pages"


def test_a_launch_passes_save_vote_pages_to_the_task():
    ecs = _FakeEcs()
    pof.launch_all(ecs, ["ms"], "20261130", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, bill_pages=_LIST_TEXT, vote_pages=True)
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-1] == "--save-vote-pages"


def test_save_vote_pages_needs_a_bill_pages_list_and_a_state_with_a_rule_and_shows_in_the_dry_run(tmp_path, capsys):
    import shlex

    import pytest

    ok = _list_file(tmp_path)
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        for argv in (["ms", "--dry-run", "--save-vote-pages"], ["co", "--dry-run", "--save-bill-pages", ok, "--save-vote-pages"]):
            with pytest.raises(SystemExit):
                pof.main(argv)
        assert pof.main(["ms", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o"), "--save-bill-pages", ok, "--save-vote-pages"]) == 0
    assert shlex.split(capsys.readouterr().out.split("task command: ", 1)[1])[-1] == "--save-vote-pages"
# ── OPEN-1107: --record-responses N is one small integer in the task command ──

def test_task_command_carries_record_responses_only_when_asked_for():
    base = ["co", "--fargate", "--sample-bills", "10", "--max-objects", "400"]
    assert pof.task_command("co", 10, 400) == base == pof.task_command("co", 10, 400, 0, None, None, 0)
    assert pof.task_command("co", 10, 400, 0, None, None, 40) == base + ["--record-responses", "40"]
    assert pof.task_command("co", 10, 400, 3, None, None, 5) == base + ["--save-documents", "3", "--record-responses", "5"]
    assert pof.task_overrides("co", "r", "p", 10, 400)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_record_responses_to_the_task_and_the_overrides_stay_small():
    import json

    ecs = _FakeEcs()
    pof.launch_all(ecs, ["co"], "20261130", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, record_responses=40)
    overrides = ecs.calls[0]["overrides"]
    assert overrides["containerOverrides"][0]["command"][-2:] == ["--record-responses", "40"]
    assert len(json.dumps(overrides)) < 500 < pof.MAX_OVERRIDES_CHARS  # the ECS limit is 8192 characters; this adds 22


def test_dry_run_shows_record_responses_and_the_default_output_is_unchanged(tmp_path, capsys):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["ri", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o")]) == 0
        default = capsys.readouterr().out
        assert pof.main(["ri", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o"), "--record-responses", "5"]) == 0
        used = capsys.readouterr().out
    assert "record-responses" not in default and default.count("\n") == 1
    assert used.startswith(default) and used.splitlines()[-1].endswith("--record-responses 5")


def test_record_responses_is_refused_over_forty_or_negative_before_any_launch(capsys):
    import pytest

    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must be refused before AWS")):
        for bad in ("41", "-1"):
            with pytest.raises(SystemExit):
                pof.main(["ri", "--dry-run", "--record-responses", bad])
        assert pof.main(["ri", "--dry-run", "--record-responses", "40"]) == 0
    assert "takes 0 to 40 (got 41)" in capsys.readouterr().err


# ── OPEN-1137: --also-host HOST is passed to the task, only with --save-pages and one state ──


def test_task_command_carries_also_host_only_when_asked_for():
    base = ["il", "--fargate", "--sample-bills", "10", "--max-objects", "400"]
    pages = ["https://ftp.ilga.gov/"]
    assert pof.task_command("il", 10, 400, 0, pages) == base + ["--save-pages", *pages]
    assert pof.task_command("il", 10, 400, 0, pages, None, 0, False, None) == base + ["--save-pages", *pages]
    assert pof.task_command("il", 10, 400, 0, pages, None, 0, False, "ftp.ilga.gov") == base + ["--save-pages", *pages, "--also-host", "ftp.ilga.gov"]
    assert pof.task_overrides("il", "r", "p", 10, 400)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_also_host_to_the_task():
    ecs = _FakeEcs()
    pof.launch_all(ecs, ["il"], "20261130", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, save_pages=["https://ftp.ilga.gov/"],
                   also_host="ftp.ilga.gov")
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-2:] == ["--also-host", "ftp.ilga.gov"]
    assert len(json.dumps(ecs.calls[0]["overrides"])) < 500  # far inside ECS's 8,192-character overrides limit


def test_also_host_is_refused_before_aws_without_save_pages_or_for_anything_but_a_host_name(tmp_path):
    import pytest

    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        for argv in (["il", "--dry-run", "--also-host", "ftp.ilga.gov"],
                     ["il", "--dry-run", "--save-pages", "https://ftp.ilga.gov/", "--also-host", "https://ftp.ilga.gov"],
                     ["il", "--dry-run", "--save-pages", "https://ftp.ilga.gov/", "--also-host", "10.0.0.1"],
                     ["il", "--dry-run", "--save-pages", "https://ftp.ilga.gov/", "--also-host", "ftp.ilga.gov/x"],
                     ["--all", "--dry-run", "--save-pages", "https://ftp.ilga.gov/", "--also-host", "ftp.ilga.gov"]):
            with pytest.raises(SystemExit):
                pof.main(argv)


def test_dry_run_shows_also_host_and_the_default_output_is_unchanged(tmp_path, capsys):
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["il", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o"), "--save-pages", "https://ftp.ilga.gov/"]) == 0
        before = capsys.readouterr().out
        assert pof.main(["il", "--dry-run", "--date", "20261130", "--out", str(tmp_path / "o"), "--save-pages", "https://ftp.ilga.gov/",
                         "--also-host", "ftp.ilga.gov"]) == 0
        after = capsys.readouterr().out
    assert "also-host" not in before and after.splitlines()[-1] == before.splitlines()[-1] + " --also-host ftp.ilga.gov"


# ── OPEN-1201: --max-page-mb MB is passed to the task, only with --save-pages (and 5 to 40) ──


def test_task_command_carries_max_page_mb_only_when_asked_for():
    base = ["oh", "--fargate", "--sample-bills", "10", "--max-objects", "400"]
    pages = ["https://www.legislature.ohio.gov/x"]
    assert pof.task_command("oh", 10, 400, 0, pages, None, 0, False, None, None) == base + ["--save-pages", *pages]
    assert pof.task_command("oh", 10, 400, 0, pages, None, 0, False, None, 32) == base + ["--save-pages", *pages, "--max-page-mb", "32"]
    assert pof.task_overrides("oh", "r", "p", 10, 400)["containerOverrides"][0]["command"] == base


def test_a_launch_passes_max_page_mb_to_the_task():
    ecs = _FakeEcs()
    pof.launch_all(ecs, ["oh"], "20261202", "dev-probe-x", 10, 400, 20, 0, sleep=lambda s: None, save_pages=["https://www.legislature.ohio.gov/x"],
                   max_page_mb=32)
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-2:] == ["--max-page-mb", "32"]


def test_max_page_mb_is_refused_before_aws_without_save_pages_or_outside_five_to_forty():
    import pytest

    url = "https://www.legislature.ohio.gov/x"
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("refused before AWS")):
        for argv in (["oh", "--dry-run", "--max-page-mb", "32"], ["oh", "--dry-run", "--save-pages", url, "--max-page-mb", "41"],
                     ["oh", "--dry-run", "--save-pages", url, "--max-page-mb", "4"]):
            with pytest.raises(SystemExit):
                pof.main(argv)


def test_dry_run_shows_max_page_mb_and_the_default_output_is_unchanged(tmp_path, capsys):
    url = "https://www.legislature.ohio.gov/x"
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("dry run must not call AWS")):
        assert pof.main(["oh", "--dry-run", "--date", "20261202", "--out", str(tmp_path / "o"), "--save-pages", url]) == 0
        before = capsys.readouterr().out
        assert pof.main(["oh", "--dry-run", "--date", "20261202", "--out", str(tmp_path / "o"), "--save-pages", url, "--max-page-mb", "40"]) == 0
        after = capsys.readouterr().out
    assert "max-page-mb" not in before and after.splitlines()[-1] == before.splitlines()[-1] + " --max-page-mb 40"


# ── OPEN-1415: --only-bills IDS is one comma list in the task command ──

def test_task_command_carries_only_bills_only_when_asked_for():
    base = ["nj", "--fargate", "--sample-bills", "100", "--max-objects", "400"]
    assert pof.task_command("nj", 100, 400) == base
    assert pof.task_command("nj", 100, 400, only_bills="A317,S12") == base + ["--only-bills", "A317,S12"]
    assert pof.task_command("nj", 100, 400, 0, None, None, 20, only_bills="A1") == base + ["--record-responses", "20", "--only-bills", "A1"]


def test_dry_run_shows_only_bills_and_refuses_bad_lists_before_any_launch(tmp_path, capsys):
    import pytest
    import shlex

    out = str(tmp_path / "o")
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not call AWS")):
        assert pof.main(["nj", "--dry-run", "--date", "20261208", "--out", out, "--sample-bills", "100", "--only-bills", "A317, S12"]) == 0
        assert shlex.split(capsys.readouterr().out.split("task command: ", 1)[1])[-2:] == ["--only-bills", "A317,S12"]
        for argv in (["nj", "--only-bills", "A1;x"], ["nj", "--only-bills", "A1,A1"], ["nj", "--only-bills", "A1,S2", "--sample-bills", "1"],
                     ["nj", "wv", "--only-bills", "A1"], ["--all", "--only-bills", "A1"],
                     ["nj", "--sample-bills", "300", "--only-bills", ",".join(f"A{i}" for i in range(201))]):
            with pytest.raises(SystemExit):
                pof.main(argv + ["--dry-run", "--out", out])


# ── OPEN-1686: --session SESSION is verify-jurisdiction's own --session, passed through ──

def test_task_command_without_session_is_byte_identical_to_before():
    base = ["tn", "--fargate", "--sample-bills", "10", "--max-objects", "200"]
    assert pof.task_command("tn", 10, 200) == base
    assert pof.task_command("tn", 10, 200, session=None) == base
    assert pof.task_command("tn", 10, 200, 0, None, None, 20, only_bills="A1") == base + ["--record-responses", "20", "--only-bills", "A1"]


def test_task_command_carries_session_as_one_argument_and_overrides_pass_it():
    base = ["tn", "--fargate", "--sample-bills", "5", "--max-objects", "200"]
    assert pof.task_command("tn", 5, 200, session="114") == base + ["--session", "114"]
    assert pof.task_command("tn", 5, 200, record_responses=20, session="2027-28") == base + ["--record-responses", "20", "--session", "2027-28"]
    cmd = pof.task_overrides("tn", "probe-tn-20261213", "dev-probe-tn-20261213", 5, 200, session="114")["containerOverrides"][0]["command"]
    assert cmd[-2:] == ["--session", "114"]
    assert "--session" not in pof.task_overrides("tn", "r", "dev-probe-x", 5, 200)["containerOverrides"][0]["command"]


def test_dry_run_shows_session_and_refuses_bad_values_before_any_launch(tmp_path, capsys):
    import pytest
    import shlex

    out = str(tmp_path / "o")
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not call AWS")):
        for value in ("114", "114S1", "2025", "20252026", "2027-28", "2025R"):
            assert pof.main(["tn", "--dry-run", "--date", "20261213", "--out", out, "--session", value]) == 0
            assert shlex.split(capsys.readouterr().out.split("task command: ", 1)[1])[-2:] == ["--session", value]
        for argv in (["tn", "--session", "114;ls"], ["tn", "--session", "--import"], ["tn", "--session", "-1"], ["tn", "--session", ""],
                     ["tn", "--session", "a/b"], ["tn", "--session", "114\n"], ["tn", "--session", " 114"], ["tn", "--session", "114 "], ["tn", "--session", "114."], ["tn", "--session", "$(x)"], ["tn", "--session", "1" * 41],
                     ["tn", "co", "--session", "114"], ["--all", "--session", "114"]):
            with pytest.raises(SystemExit):
                pof.main(argv + ["--dry-run", "--out", out])


def test_session_keeps_the_existing_guards(tmp_path, capsys):
    """--session changes nothing about the refusals: a prod prefix and a fargate_safe: false state are still refused."""
    out = str(tmp_path / "o")
    with patch.object(pof, "_ecs_client", side_effect=AssertionError("must not call AWS")):
        assert pof.main(["tn", "--session", "114", "--prefix", "prod/x", "--dry-run", "--out", out]) == 3
        assert "prod" in capsys.readouterr().err
        assert pof.main(["mi", "--session", "2025", "--dry-run", "--out", out]) == 3
        assert "not probed on Fargate" in capsys.readouterr().err


def test_launch_records_session_in_launched_json(tmp_path):
    out = str(tmp_path / "o")
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs):
        assert pof.main(["tn", "--session", "114", "--date", "20261213", "--prefix", "dev-probe-tn-20261213", "--out", out]) == 0
    assert json.load(open(os.path.join(out, "launched.json")))["session"] == "114"
    assert ecs.calls[0]["overrides"]["containerOverrides"][0]["command"][-2:] == ["--session", "114"]


# ── OPEN-1066: --task-family NAME picks the ECS task definition family (California: ddp-scrapers-ca) ──
def test_default_task_family_is_unchanged():
    ecs = _FakeEcs()
    pof.launch_one(ecs, "tn", "r", "dev-probe-x", 5, 200)
    assert ecs.calls[0]["taskDefinition"] == "ddp-scrapers"


def test_task_family_flag_reaches_the_run_task_call(tmp_path):
    out = str(tmp_path / "o")
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs):
        assert pof.main(["tn", "--task-family", "ddp-scrapers-ca", "--date", "20261217", "--prefix", "dev-probe-x", "--out", out]) == 0
    assert ecs.calls[0]["taskDefinition"] == "ddp-scrapers-ca"
    assert ecs.calls[0]["cluster"] == "ddp-scrapers"  # the cluster is not the family
    assert json.load(open(os.path.join(out, "launched.json")))["task_family"] == "ddp-scrapers-ca"


def test_without_the_flag_main_uses_the_default_family_and_records_nothing(tmp_path):
    out = str(tmp_path / "o")
    ecs = _FakeEcs()
    with patch.object(pof, "_ecs_client", return_value=ecs):
        assert pof.main(["tn", "--date", "20261217", "--prefix", "dev-probe-x", "--out", out]) == 0
    assert ecs.calls[0]["taskDefinition"] == "ddp-scrapers"
    assert "task_family" not in json.load(open(os.path.join(out, "launched.json")))


def test_a_bad_task_family_is_refused_before_any_launch(tmp_path):
    for bad in ("ddp scrapers", "a;b", "a/b", "$(x)", "", "ddp-scrapers\n", "x" * 256, "--import"):
        out = str(tmp_path / f"o{abs(hash(bad))}")
        ecs = _FakeEcs()
        with patch.object(pof, "_ecs_client", return_value=ecs):
            try:
                pof.main(["tn", "--task-family", bad, "--date", "20261217", "--out", out])
            except SystemExit as exc:
                assert exc.code == 2
            else:
                raise AssertionError(f"{bad!r} was accepted")
        assert ecs.calls == []
        assert not os.path.exists(out)


def test_dry_run_shows_the_task_family(tmp_path, capsys):
    out = str(tmp_path / "o")
    assert pof.main(["tn", "--task-family", "ddp-scrapers-ca", "--dry-run", "--out", out]) == 0
    assert "task family: ddp-scrapers-ca" in capsys.readouterr().out
    assert pof.main(["tn", "--dry-run", "--out", out]) == 0
    assert "task family" not in capsys.readouterr().out
