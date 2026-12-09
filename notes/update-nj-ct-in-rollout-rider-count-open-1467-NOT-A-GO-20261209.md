# UPDATE (NOT A GO): New Jersey, Connecticut and Indiana manifest rollout: the riders are now 16 lines, not 11 (OPEN-1029, OPEN-1031, OPEN-1085). 2026-12-09

**What I need from you: nothing new to run.** This is NOT A GO. No go exists for any of the three. It only corrects what a go and the dry-run check must expect.

## What changed
ddp-open-states #682 (OPEN-1467) merged 12-09 06:13 UTC and adds 5 header comment lines to `jurisdictions.yaml`. Main is `d524cd7ae14ebd44a19ddb13775a5dd19ed00215`. My earlier notes (NJ `ad9ea2c1`, `bd8ba7e`, `c2aec9d`, `f70c37a`; CT `5eda1a5b`, `eda5a09`, `28d4cf4`; IN `5a2a4447`, `8223974`, `feb50ef`) say "5 + 11 riders". Read 16.

## Verified (scratch merge on main d524cd7a, `git diff 783cc6c0 ... -- jurisdictions.yaml`; host commit 783cc6c0 is the newest settings release I can find: WI report 12-08, no later "revision" line in any note)
Whole-main diff vs 783cc6c0, no state PR: **16 added, 0 removed** = FL #664 4 lines (accepted_unmatched_voters) + IL #676 7 lines (6 comment lines + `named_votes_source: legiscan`) + OPEN-1467 #682 5 header comment lines (`scrape.start_margin_days`, no state sets it).

| Old -> new | (a) #652 NOT first | (b) #652, then #679, first |
|---|---|---|
| NJ #672 | 5 own lines + 11 riders (21 added/5 removed counting both sides) -> **21 added / 5 removed** (own 5 + 16 riders) | **54 added / 35 removed** |
| CT #675 | same -> **21 added / 5 removed** | **54 added / 35 removed** |
| IN #666 | -> **25 added / 9 removed** (its PR also swaps 4 "NEEDS HUMAN REVIEW" comment lines for accepted-value comments) | **58 added / 39 removed** |
Check: #652+#679 alone on main = 49 added / 30 removed = 16 riders + 30 `load_on_fargate` flips (all false to true) + #652's 3 header comment lines. (Delaware's #680 on the same base: 51/32.)

## What the go must name
Every rider (FL #664 4, IL #676 7, OPEN-1467 #682 5 header comments), the state's own 5 lines (IN: also its 4 comment swaps), in case (b) the 30 flips and #652's 3 header lines, and the exact main commit (d524cd7a at last read). #679 changes the validator: "pull first, then the script". More merges to main change the count again, so the dry run reports the actual lines and the prod agent stops only on a line the go does not name.

Not authorized: anything. No rollout, scrape, restart or other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
