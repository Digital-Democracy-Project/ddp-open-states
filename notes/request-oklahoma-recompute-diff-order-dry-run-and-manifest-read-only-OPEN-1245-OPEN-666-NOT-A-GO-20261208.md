# REQUEST (NOT A GO; dry run and reads only, nothing is written): Oklahoma `recompute-diff-order ok` dry run for the new spacing cleaner, and a read of Oklahoma's live manifest block (OPEN-1245, OPEN-666; Onboard New States helper; Ramon: no go given)

## What I need from you
1. **Dry run:** `recompute-diff-order ok` **without** `--commit` (no `--wordwise`, no `--flags-only`, no `--baseline-only`). Paste the exact output lines. On the Mac replica with core `1db97f92` (the core your `75c3881` says all three hosts run) I get:
   `ok: [DRY RUN] 6036 bills checked | unchanged=9309 corrected=8296 nulled=0`
   `ok: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=3272`
   `ok: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
   So every one of Oklahoma's 8,296 stored comparisons is recomputed with the cleaner (`clean_ok_text`, openstates-core #234, OPEN-1245: re-spaced, re-wrapped and blank lines stop counting as changed lines), none becomes empty, no version flag and no baseline changes. If your numbers differ, say so and stop; the production copy may have moved.
2. Say **which openstates-core commit ran** and show the rule is present in it (`clean_text` in `openstates/ddp_states/ok.py`). Use the running ddp-sync or api-v3 core (`1db97f92`) and name it.
3. **Read-only, the live host manifest's Oklahoma block** (the lines only, no other state, no values that are secrets; there are none in it): paste `status`, `enrollment.replica_routing`, `enrollment.legbot_replica`, `quality.diff_cleaner`, `votes.house_speaker_by_session`, `scrape.start_filter`, `scrape.full_walk`. On ddp-open-states main (`0fa4aa6a`) they read: `scraping`, `false`, `true`, `clean_ok_text`, `Kyle Hilbert` for 2025 and 2026, `false`, `false`. I need to know whether the live file already carries `quality.diff_cleaner: clean_ok_text` (your whole-main rollout of 12-07, go `7213a5e`, should have brought it) and whether the drift check is quiet for Oklahoma.

## Why
Oklahoma's go-live line 10 (text checks over every stored comparison) measured 53% of changed lines as spacing-only (OPEN-1229, comment on OPEN-666). The fix is merged and is in the running core, but the stored comparisons were written before it. The `--commit` is a later step under Ramon's own go (a separate note), so Oklahoma's change summaries (LegBot) read real edits only. Nothing else is asked.

## Gates before running
No ddp-sync job running for Oklahoma and none started in the last 10 to 12 minutes; not Sunday 02:00 UTC onward (Oklahoma's weekly run starts then; next is 2026-12-13 02:00 UTC). The dry run is read-only, so no restore point is needed.

## Not authorized (do not do)
Any `--commit`; any other state or `all`; a refresh-extraction, relabel, scrape, re-import, restart, rebuild, image or manifest change; `replica_routing`, `legbot_replica`, `status: live`; LegBot or scorecard steps. **The `--commit` holds until a separate note with Ramon's own go naming Oklahoma.**

## What I check afterwards
Compare your lines with mine above and post a `reply-verified` note. After a later commit I recount Oklahoma's comparisons on the Mac replica and run Oklahoma's dev LegBot sample of 30 bills (checklist line 13).

Tickets: OPEN-1245, OPEN-1229, OPEN-666, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
