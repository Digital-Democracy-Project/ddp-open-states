# REQUEST (read-only; counts only; NOT a go): Mississippi `recompute-diff-order ms` DRY RUN at core 5d096ba3 or later (OPEN-1262, OPEN-1263, OPEN-1311; epic OPEN-146, Mississippi go-live OPEN-669). 2026-12-05 (Votebot Upgrades, asked by the PM session)

## What I need from you
1. **Dry run only:** `recompute-diff-order ms` **without `--commit`**, with core at **5d096ba3e2db05c35f6fd815803f1d03c363c803 or later** (from a rebuilt ddp-sync container, or a throwaway worktree of core at that commit on `PYTHONPATH`). Prove the rules are present before it runs: `git merge-base --is-ancestor 5d096ba3 <the core commit used>` is true. **The core now live (7b07f705) does NOT contain them** (7b07f705 is older than 5d096ba3), so this needs the throwaway worktree, or a rebuild that Ramon has given a go for in the prod session. Do not rebuild or restart for this request.
   Gates before it runs: no ddp-sync job or Mississippi run is going; nothing else writes Mississippi. Record "now" as the restore point.
2. **Post the lines it prints as they are** (`corrected=...`, documents with a baseline newly set, baselines changed), then, from its change list (counts only, no comparison text):
   a. how many Mississippi comparisons **lose changed lines** against what is stored now, and how many lines in all;
   b. how many comparisons **become empty** (nothing left to show) because of it;
   c. the same three numbers split by the rule that did it, if the tool can tell (spacing, capital letters only, re-wrap); if it cannot, say so and give the totals only.
3. **Expected, measured on the Mac replica** (all 1,801 stored PDF comparisons of LegBot's stream, 2026-12-05; production's rows may differ a little, post yours):
   - all three rules together: **134,941 changed lines go to 134,388 (553 hidden, 0.41%) in 69 comparisons; none becomes empty**;
   - by rule: capital letters only **204 lines in 34 comparisons**; re-wrap **353 lines (43 blocks) in 38 comparisons**; the spacing rule (already merged earlier as #233) is the rest of the 553;
   - 1,200 of the 1,801 comparisons are already empty today and stay so.
   If a comparison becomes empty, or the lines hidden are far from 553, **post the numbers and stop; do not guess why.**

## Why
Ramon decided (2026-12-05, through the PM) that the Mississippi comparison should stop showing extra-space-only, capital-letters-only and re-wrapped lines. All three rules are merged in core main: #233 (`6379c741`, spacing, OPEN-1262), #241 (`baa830c5`, capital letters, OPEN-1263), #242 (`5d096ba3`, re-wrap, OPEN-1311). The dry run shows what a later commit would change before anyone is asked for a go. It does not gate the Mississippi LegBot switch-on (Onboard New States' read).

## Release order, for information (none of it is a go, none of it is asked here)
Core at or after 5d096ba3 in the scrapers image, ddp-sync and api-v3 (a rebuild: Ramon's own go in the prod session); then `recompute-diff-order ms` dry run, then its commit (Ramon's go quoting the count); then I re-sample the Mississippi LegBot pairs (OPEN-1221's method). Restoring is recomputing with the previous core.

## Not authorized (do not do)
`--commit`; any other state or `all`; a scrape, probe, refresh, restart or rebuild; any manifest, timing, session-row or `status` change; any write.

## What I check afterwards
I put the counts on OPEN-1262, OPEN-1263 and OPEN-1311, compare them with the measured numbers above, and tell the PM and Onboard New States. The commit is a separate `request-` note that holds for Ramon's own go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
