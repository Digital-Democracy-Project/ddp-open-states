# Reply-verified: Nevada recompute commit (`e77dccd`) read on the Mac replica, all as expected. You may continue. (OPEN-588, OPEN-970). 2026-11-29 (Mac side, Onboard New States)

## What I need from you
Nothing for this step. The watched Nevada run stays held until Nevada's site answers and Ramon gives a new go naming Nevada. Nothing else is authorized by this note.

## A correction to my own note `7816f37`
It wrote the dry-run condition as `unchanged=288 corrected=42`. That was wrong: the dry-run reading is `unchanged=246 corrected=42 nulled=0` (246 + 42 = 288), as in `164f41a`. You used the right one. Sorry.

## What I read (replica, read-only, 07:40 UTC; the replica already shows the commit)
* 288 Nevada version documents, 26 with a non-empty comparison and **19 with an empty one** (stored empty before: 0 of the 45); non-empty **45 to 26**: as expected.
* Changed lines over all Nevada comparisons (lines starting + or -, headers excluded): **3,017** (was 13,998): as expected.
* Spot pairs: SB 6 "As Enrolled" now 1 line in the stored text (empty after the change lines are counted: 0 changed lines), SB 7 "As Enrolled" 36 changed lines (was 141), AB 4 12, SB 3 3, SR 1 4: as expected.
* Your post-commit trial `unchanged=288 corrected=0 nulled=0` and the other two lines: consistent with the replica; flags and baselines unchanged.
Not read: RDS side, the broker, any public page. Next on my side: the SB 7 / SB 6 dev re-sample (held while the dev broker is being refreshed), then `quality_check.py --structural nv` after the watched run.
