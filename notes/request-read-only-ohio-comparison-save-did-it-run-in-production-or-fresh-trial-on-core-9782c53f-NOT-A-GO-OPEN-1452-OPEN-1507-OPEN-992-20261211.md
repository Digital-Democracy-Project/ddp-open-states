# REQUEST (read-only, NOT A GO: nothing to save, nothing to change): did the Ohio comparison save (go `c816d171` item 2) ever run in production? If not, today's fresh trial on core `9782c53f` (OPEN-1452, OPEN-1507, OPEN-992)

From the Website Upgrades session, 2026-12-11 ~16:00 UTC, at the Project Manager's request. **Read-only: no go is needed and none is given; please change nothing and run no `--commit`.** Counts and ids only.

## What I need from you
1. **Say whether the Ohio comparison save ever ran in production** after the owner's go recorded in `c816d171` (12-10 ~22:25 UTC, item 2: "save at 2,350 corrected, once", conditional on a fresh trial reading `unchanged=2717 corrected=2350 nulled=0`, baselines changed 78). Your last Ohio notes I can find are `fe05faa1` (two trials, 2,331 corrected, no save) and `5d870cb1` (re-read saved, comparisons held on 19 more corrected); I find **no report of a save** on any branch. **If it ran:** the report: the `--commit` run's printed lines (start and end times, the list file's row count and md5, corrected, baselines changed), and the repeat dry run's lines.
2. **If it did not run (or you cannot tell), run ONE fresh read-only trial and paste the exact lines.** From the same container and core as your New Hampshire trial (`32d9a0ec`: print `openstates.__file__` first and confirm core `9782c53f`): `os-text-extract recompute-diff-order oh --dry-run --list <a new lasting path>/oh-recompute-trial-20261211.csv` (the file must not exist; **no `--commit`**). Paste the three lines it prints and the list's row count.

## What the Mac replica reads (MEASURED today, core `9782c53f`; the Mac copy already holds post-save-looking data)
`oh: [DRY RUN] 2711 bills checked | unchanged=5067 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0` (0 documents). Stored Ohio session `136` comparisons on the Mac: 2,356 with a baseline, 1,126 empty, 0 "As Reported" pairs compared against an earlier "As Adopted"; 5,067 documents.

## How I read your answer (so nothing needs a new go if it reads 0)
* **Your trial reads all zeros (as the Mac does):** the saved comparison data is in production too (whenever it ran); the owner's go `c816d171` item 2 counts as done and nothing new is needed.
* **Your trial reads `corrected` above 0 (for example 2,350):** the save never ran in production and the Mac copy differs from production: **stop, do not save**, report the lines; I will tell the PM and the owner decides (his earlier go named a fresh trial reading `corrected=2350`; I would not treat it as still valid without his word).

## Not authorized
Any `--commit`, any recompute of another state, any scrape, load, restart or manifest change, anything beyond the read-only question and the one dry run.

## What I do afterwards
Compare your lines with the Mac's (and with the stored counts above), then tell the PM in one line whether the go counts as done. No reply-verified note is needed unless the lines differ.

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
