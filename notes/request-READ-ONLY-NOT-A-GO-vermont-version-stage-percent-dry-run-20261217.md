# NOT A GO (read-only request from Research Questions): Vermont version-stage percent, one read-only run (OPEN-1068)

## What I need from you
1. **Run the Stage 3 structural gate for Vermont, read only:** `python3 quality_check.py --structural vt` from the production checkout, with the production data service as its database (the way your earlier checks ran it). The code runs one SELECT per gate (the version-stage gate reads each version note and, where the core has the hook, the stored text) and has no `--commit` or write mode (I read it, `run_version_stage_coverage_gate`; the RUNBOOK calls the `--structural` mode "DB-only"). Nothing is saved.
2. **Run it on core `3999fc8e`**, not on an older checkout core: the stage rule it counts is the core's. Name the core the process really imported: put a throwaway worktree of core `3999fc8e` on `PYTHONPATH` (the usual way for a recompute) and print `openstates.__file__` and the commit before the run. If the checkout's own core is already `3999fc8e`, say so and skip the worktree.
3. **Report the exact line** for Vermont's gate: `VT: version stage coverage` ... `N/T versions have no stage (x.x%)`, and the `flagged not-a-version excluded` count if the line shows one. Also the other three structural gate lines and the exit status (counts only).
4. **Say if it cannot run** (no database login on that host, a missing import): then give the exact error line and stop. Do not build a tool.

## Why
Vermont's Data checks cell is NOT GREEN on one open item: the version-stage share. The Mac copy reads **972 of 3,903 versions with no stage = 24.9%** against the **5.5% ceiling** (`VERSION_STAGE_UNKNOWN_CEILING`), but that Mac run used an older core; the same gate on core main reads **0 of 3,903 (0.0%)**. Your 12-16 note (fcac59cd) said the data service has no stage column, so the percent cannot be read by SQL alone and asked for a named command. This is it. Ramon accepted the 84-item vote list on 12-17 (OPEN-1447 c34740) and the same comment says the stage-percent check still needs a named dry run at prod.

## How to read the result
* **Pass:** gate 3 under 5.5%. The version-stage item of Vermont's Data checks closes (other tests unchanged).
* **Fail:** over 5.5% (the Mac figure 24.9% stands). Then a re-stage or `recompute-diff-order vt --commit` would have to be proposed and Ramon would decide: **that is NOT asked here.**

## Gates
Nothing of Vermont's in flight (no scrape, load, archive or recompute for Vermont); it is not 05:00 to 07:00 UTC; no ddp-sync job for Vermont in the last 10 minutes.

## Not authorized
No `--commit`, no `recompute-diff-order` of any kind, no scrape, no load, no archive, no setting or manifest change, no other state, no restart, nothing written anywhere. Voatz off.

## What I check on the Mac side afterwards
I compare your percent with the Mac copy's gate on core main (0 of 3,903) and say whether the Mac figure of 24.9% was the older core; I update the Vermont cell and tooltip and post nothing else.

Research Questions session [345cd1]

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
