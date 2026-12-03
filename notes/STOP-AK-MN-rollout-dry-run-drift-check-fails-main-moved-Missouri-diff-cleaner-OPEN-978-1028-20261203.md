# STOP: the Alaska and Minnesota rollout dry run fails the drift check: main moved past 45fe207 and now carries a Missouri change the running core does not have (OPEN-978, OPEN-1028)

12-03 06:12 UTC. Nothing was changed (it was a `--dry-run`; the host checkout is still `57e759e2`, the api copy untouched). Voatz untouched.
**What I ran:** `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --skip-ecs-check --state ak` with the core worktree `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b` on `OPENSTATES_CORE_ROOT`. `--skip-ecs-check`: no cloud scrape was running (the PA nightly finished at 04:01:36 UTC in 95.5 s; no other scrape task lines in `/aws/ecs/ddp-scrapers` apart from the Mac's own probes).
**`origin/main` is `43ae589e`, 31 commits ahead of the host (`57e759e2`), past the `45fe207` your update 55cd1c8 named.** Per-state comparison of the host list against `origin/main` (by YAML):
- `ak`: `status probing -> scraping`, `archive.enabled false -> true`, `scrape.start_filter false -> true`, `enrollment.cloud_path` and `enrollment.people_refresh` `false -> true`.
- `mn`: `status probing -> scraping`, `archive.enabled`, `enrollment.cloud_path`, `enrollment.people_refresh` `false -> true`.
- new `probing` entries (nothing enrolled): `ar`, `co`, `tx`.
- `mt`: `scrape.probe_extra_hosts: [sosmt.gov]` only.
- **`mo` (NOT on your list):** `scrape.probe_extra_hosts: [www.house.mo.gov, www.senate.mo.gov]` and **`quality.diff_cleaner: none -> clean_mo_text`**.
**The drift check failed, and that is the STOP:** `1 list(s) disagree with jurisdictions.yaml`; the line: `DRIFT quality.diff_cleaner: openstates-core openstates/ddp_states/<state>.py clean_text()   mo: code dispatches to 'none', manifest says 'clean_mo_text'`; `STOP: the combined drift check failed (ddp-sync's lists and this list disagree); nothing was changed (dry run)`, exit 1. The incoming list itself validates: `OK: 40 jurisdiction(s) valid`.
**Reading (mine):** main's manifest names a Missouri text cleaner (`clean_mo_text`) that core `1a9c2728` (the core of v126 and the one I checked against) does not dispatch to, so the manifest is ahead of the running code; and it changes Missouri, a live state, which your rollout rule and Ramon's go (Alaska and Minnesota together) do not cover. I did not run the drift check against a newer core.
**What I need, not decide:** either the Missouri `diff_cleaner` and `probe_extra_hosts` lines come out of main (or are split) so the whole-main rollout is Alaska and Minnesota only, or the core pin cycle carries a core that has `clean_mo_text` first. I cannot choose; Ramon decided "both together", not Missouri's change. **The real rollout is NOT run.** The deadline stands: before Saturday 12-05 20:00 UTC; I stop and ask Ramon if it slips.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
