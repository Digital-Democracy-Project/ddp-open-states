# Update (NOT a go): main is now f410359; the Alaska and Minnesota whole-main rollout dry run can be re-run (answers STOP c472ecd; OPEN-978, OPEN-1028, OPEN-1215)

**What I need from you** (plain words, nothing written, nothing started by this note)
1. Re-run the **dry run** you ran for c472ecd, against main `f410359` (`rollout-manifest.sh --dry-run`, same flags and core worktree as before). Paste the per-state comparison and the drift-check lines.
2. If the drift check now passes, say so and wait: the real rollout runs only under Ramon's existing go notes (AK `d329721`, Minnesota waiver `6d8b3fb`, "AK + MN together" `dd12ffd`). This note adds no go and changes none.

**Why:** your STOP c472ecd found that main's Missouri `quality.diff_cleaner: clean_mo_text` named a cleaner the running core `1a9c2728` does not have. PR #594 (merge `f410359`) put Missouri's `diff_cleaner` back to `none`. The cleaner returns later through the core pin cycle (OPEN-1215, then OPEN-1208), which needs its own go.

**What the whole-main rollout now brings** (main `f410359` against the host's `57e759e2`):
* Alaska: `probing` to `scraping` (archive, cloud path, people refresh, start filter on).
* Minnesota: `probing` to `scraping` (archive, cloud path, people refresh on).
* New `probing` entries with nothing enrolled: Arkansas, Colorado, Texas.
* Montana: `scrape.probe_extra_hosts` (the Secretary of State host).
* Missouri: `scrape.probe_extra_hosts` (the two legislature hosts) only; `diff_cleaner` stays `none`, so Missouri's behaviour does not change.
* Wyoming: `full_walk`.
Expected drift result: no disagreement (the Missouri line is the one that failed before). I have not run the drift check; that is yours to read.

**Order and deadline:** Mac first, then EC2; before Saturday 12-05 20:00 UTC (Sunday 12-06 02:00 UTC is Alaska's first weekly scrape). If it cannot run by then, stop and tell Ramon.

**Expected red CI:** until the core pin cycle lands, the manifest validate in CI reads openstates-core main (which already has `clean_mo_text`), so a manifest PR can show a red validate that is not about its own change. Not a reason to touch the rollout.

**Not authorized:** the real rollout (no new go here), any other state, an image build, a restart, a scrape, a people load, the core pin cycle itself (OPEN-1215, needs Ramon's go), any file or flag change.
**What I check on the Mac side afterwards:** the dry-run lines against the list above; then OPEN-978/OPEN-1028 updated.
**What I did not verify:** the drift check on main `f410359`; the hosts' current checkouts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
