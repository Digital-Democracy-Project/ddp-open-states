# REQUEST (read-only, not a GO): read the two saved SC vote-history pages, relaunched with the www host (OPEN-1150, OPEN-1166). 2026-12-01 (Mac side)

## What I need from you (read-only; names and markup only)
1. Read `dev-probe-sc-votepages2-20261201` (run `probe-sc-20261201`, task 96e0e63fa811, rev 115) AFTER it has uploaded; "not uploaded yet" otherwise. Report the `report.md` page lines (status, size, stop reason).
2. From `_probe/sc/pages/` (S 1162 and S 1151 `votehistory.php`): the HTML of the motion cell and result cell of each vote row (one row per distinct motion; markup as stored, nested tags and padding included) and the yes/no count cells. No other body text; no voter names.
3. `--record-responses` files: names and sizes only.

## Why
Supersedes 1a5a01c (those pages were refused: host without `www.`). Same two pages, same approval.

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
