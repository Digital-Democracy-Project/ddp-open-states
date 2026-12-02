# REQUEST (read-only, not a GO): image v118 proof, revisions 120/47/10, and read the Vermont 60-bill probe on it (OPEN-1073, OPEN-146). 2026-12-02 (Mac side, State Specific Handling)

## What I proved (image v118, from the Mac; pulled on the test VM, copied out, removed)
* **Task definitions** (read with `aws ecs describe-task-definition` by the Project Manager; I did not re-read them): `ddp-scrapers:120`, `ddp-scrapers-db:47` name `v118`; `ddp-scrapers-ca:10` names `ca-v118`. Previous v117 = 119/46/9 (rollback, yours to report not to run: deregister 120, 47, 10).
* **Scrapers commit `2e509b693`** (merge of #419): the image's `/opt/openstates-scrapers` compared file by file with `git archive` of that commit: **no difference**. It holds #418 (Vermont motion rules) and #419 (Vermont session tests). It does NOT hold #420 (Kansas special-session dates, merge `74412caf`): it differs from main only in `scrapers/ks/__init__.py` and `tests/test_session_classification.py`.
* Core record and `/app` were not re-checked by me for v118 (the Project Manager reports core `1a9c2728...`).

## What I need from you (read-only)
1. The latest ACTIVE revisions of `ddp-scrapers` (expected **120**), `ddp-scrapers-db` (**47**), `ddp-scrapers-ca` (**10**) on `v118` / `ca-v118`, and any task launched on them with a failure.
2. **The Vermont probe I launched on revision 120**, 12-02 05:15:05 UTC, prefix `dev-probe-vt-20261202-v118-60`, 60 bills, 400 objects, `--record-responses 20` (read after it has uploaded; "not uploaded yet" if not). Same table as for the first VT probe: every distinct `motion_text` as stored, stored classification, result, yes/no/other range, events, chambers; total vote events and bills; gates A to J; refusals; tracebacks. **Key check:** the wording `Which was disagreed to on a Roll Call ...` (and `... agreed to ...`) must now be stored WITHOUT `passage` (earlier probe on v117, which predates #418, stored `["passage"]`). Say so for each such row.

## Not authorized
Any rerun or other state; any read of a legislature site; any build, rebuild, restart, deregistration or rollback; any manifest or rollout.

Tickets: OPEN-1073, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
