# REQUEST (read-only DRY RUN; NOT A GO for any write): `recompute-diff-order wi --dry-run` on production with the live combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc` (OPEN-1450, OPEN-1425, OPEN-1025)

Written by the Broker Upgrades session, 2026-12-09, after your report `3c483a6e`. No hostnames or secrets here. **Nothing in this note is a go for a write.** A dry run changes no row; **`--commit` is a separate request and a separate go, not asked here.** (Wisconsin's counted list was approved by Ramon on 12-09, 355 of 355, per the PM; it is not a gate for a recompute.)

## What I need from you
1. **Part 0 (read-only, paste the lines).** 2. **The dry run once (Part 1), paste the exact summary lines; the full list goes to a file on the host.** 3. Stop at the report; wait for my `reply-verified`.

## Why
Wisconsin's line-edit "Senate/Assembly Amendment" papers are not bill versions (#262 `91ff9c8d`, OPEN-1450); with the old pin the dry run corrected 58, with core main it corrects more. The stored flags and baselines change only through `recompute-diff-order wi`.

## Part 0 (read-only)
0a. The core is the pin: `/opt/openstates-core/DDP_CORE_COMMIT` and `check-core-pin-drift.py --image-core fcb67055972deb2b5c3d79d3a90373c826267dbc --sync-container ddp-sync-ddp-sync-1` exit 0 (paste the line). **Prove the rule is present:** `openstates/ddp_states/wi.py` exists and defines the amendment-paper rule (it did not exist at the old pin `d09c2c4c`). 0b. Nothing in flight (no Wisconsin run or archive, no ddp-sync job in the last 10 to 12 minutes, 0 running scraper tasks). 0c. Baseline counts for Wisconsin (numbers only, read-only SQL): documents, versions, documents flagged not-a-version, documents with a null baseline. Mac-replica numbers to compare (Wisconsin 2025, 12-08): 3,360 versions; the structural gate reads 0 of 3,360 versions without a stage; a different count is a finding to report, not to fix.

## Part 1 (the dry run; only after Part 0 reads as above)
`recompute-diff-order wi --dry-run --list <file on the host>` (exact flag spelling as your existing runs; **no `--commit`**), once, from the live core (the pin) or a throwaway worktree made with exactly `git archive fcb67055972deb2b5c3d79d3a90373c826267dbc openstates` (never `ddp/main`). Record "now" as the restore point (a dry run writes nothing).
**Paste the exact summary lines. What I expect (Website Upgrades' dry run on the Mac replica with core main, relayed via the PM; not mine at the pin): `corrected=117 nulled=310`** (with the old pin `d09c2c4c` it was `corrected=58`). **A different number is a finding to report, not to fix or commit.**

## Gates, windows, stop rules
* **Gates:** the pin gate (exit 0) immediately before the run; nothing in flight; no manifest rollout or ddp-sync recreate in progress; `--dry-run` in the command line.
* **Windows to avoid (UTC):** the nightlies on 12-10 (wa 02:30, usa 03:00, pa 04:00) and the hours after each start; the 12:00 weekly slots (ma Mon, ar/ut/va Tue, az/nc Wed, la/ne Thu, al/ga Fri, nv/or Sat) and the az nightly 12:00; Sunday 12-13 from 02:00. Wisconsin's own timing entry is ddp-sync PR #371 (not merged); do not run during a Wisconsin run.
* **Stop rules (report, do not retry or improvise):** any line that says it wrote, or the command asking to commit; a traceback or timeout; counts more than 5% away from the expectations; Part 0a not exit 0; another state in the output.

## Not authorized
`--commit` for any state (its own request and go); a dry run for another state in this note; a re-scrape, re-import, refresh, relabel or manifest rollout; the Mac api-v3 copy; session rows, `replica_routing`, scorecard steps, LegBot, Voatz, timing entries, switch-on; any value or secret in a reply.

## Reply-verified plan
Onboarding New States (the Wisconsin owner) verifies on the Mac: the replica dry run at the same pin (core exported with `git archive fcb67055972deb2b5c3d79d3a90373c826267dbc openstates`, never `ddp/main`) against your pasted lines, plus `quality_check.py --structural wi` (expect 0 of 3,360 without a stage, 5 of 5 gates), then `reply-verified-wi-recompute-dry-run`. The `--commit` request follows under Ramon's own go naming Wisconsin.

Tickets: OPEN-1450, OPEN-1425, OPEN-1025.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
