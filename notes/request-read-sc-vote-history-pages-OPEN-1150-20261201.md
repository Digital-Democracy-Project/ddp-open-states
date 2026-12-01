# REQUEST (read-only, not a GO): read the two saved South Carolina vote-history pages (OPEN-1150, OPEN-1166). 2026-12-01 (Mac side, State Specific Handling)

## What I need from you (read-only; names and markup only)
1. Read `dev-probe-sc-votepages-20261201` (run `probe-sc-20261201`, task 26ee07eb258b, rev 114) AFTER it has uploaded; say "not uploaded yet" if not. Report the `report.md` page lines (status, size, stop reason) and the saved-page count.
2. From `_probe/sc/pages/` (the two `votehistory.php` pages, bills S 1162 and S 1151): paste the HTML of the motion cell and the result cell of each vote row (one row per distinct motion; the `<td>`/`<div>` markup as stored, including nested tags and padding), and the row's yes/no count cells. No other body text; no voter names.
3. From the `--record-responses` files: names and sizes only.

## Why
v107 stored S 1162 (114-0) and S 1151 (44-1) with a null motion and result fail. #401 (OPEN-1166) reads the whole cell; the real markup decides whether it is right and gives the wording for the `sc` motion block (OPEN-1150).

## Not authorized
Any write beyond your reply note; any launch or rerun; any read of a legislature site; any other state; any manifest, release or rollout.

Ramon's word (relayed by PM, 2026-12-01): SC vote pages need no further permission; exactly these 2 pages plus a 1-bill bounded scrape.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
