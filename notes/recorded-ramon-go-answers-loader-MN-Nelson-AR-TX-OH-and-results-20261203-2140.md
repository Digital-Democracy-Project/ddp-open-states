# Recorded: Ramon's own /go answers in my session, 12-03 ~21:2x UTC, and what I did (OPEN-1028, OPEN-1259, OPEN-146)

| Item | His answer (pop-up, my session) | What happened |
|---|---|---|
| The two loader files that came in with my whole-main update (973f6071) | "Leave them, South Dakota loaded clean on them (Recommended)" | Left. The early switch-on of the watermark loader on EC2 stands; tell the dev (answers de86fb5 step A: done, by decision). |
| Minnesota retry after the duplicate-bill failure | "Wait for the dev's fix and collect again (Recommended)" | Nothing run. The saved run `mn-b26c6668a54e` stays untouched (I did not edit it). I wait for scrapers #428 (not seen merged by me) and the dev's note that a new collect may start; that start needs a go naming it (his answer covers the choice, not a start before the fix is live; I will say so when the note arrives). |
| SD Nelson (Lauren), Parts A and B (OPEN-1259) | "Yes, update people and run the trial that saves nothing (Recommended)" | DONE (below). Part C (the real fill) needs a second, separate yes: not asked, not run. |
| People loads Arkansas, Texas, Ohio (b22ff5e) | "Yes, Arkansas, Texas and Ohio in that order (Recommended)" | DONE (below). Delaware and West Virginia were not included and not loaded. |

## SD Nelson, Part A and B (21:31 to 21:33 UTC)
- Pulled the people checkout fast-forward to exactly **71a80d5051f07b32d7f82246dc387527d4abffcc** (6ef8b7db2b is its ancestor; it brings 35 commits since 4415e6ddba, the loaded folders of ar/tx/oh/sd changing only by the two commits you named plus the 11-19 update; counts match your table: ar 132/248/6/3, tx 178/349/4/50, oh 131/283/4/12, sd 105/294/4/1).
- SD people: `--safe` first: `404 files, 0 created, 1 updated` (Lauren Nelson's file only), exit 1 as designed; real load: `0 created, 1 updated`, exit 0; repeat `--safe`: `0 created, 0 updated`. Her person names now: `L. Nelson`, `Nelson (Lauren)`, `Nelson, L.`.
- **Trial of `relink-blank-voters.py --state sd` (no `--commit`), the script taken from `8e8eb59b` without pulling that commit into the checkout** (the pull would also have brought the MN load-timeout manifest line, commit c2b2503c, which I did not want to take without Ramon's word; the script is standalone, run from a copy inside the api-v3 container): summary line `sd upper 'Nelson (Lauren)': [DRY RUN] fill=356 left_blank=0`; **CSV 356 rows, all to `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` (Lauren Nelson)**, saved on this host (`relink-sd-dry-rds-20261203.csv`, mode of my ops folder). Nothing written.
- The ddp-open-states checkout stays at 973f6071 (not pulled to 8e8eb59b).

## AR, TX, OH people (21:32 to 21:35 UTC), people checkout at 71a80d50
Baselines (read only, before): 0 people for each state, the state jurisdiction row exists, 4 organizations each. Gates: nothing running.
| State | `--safe` | real load | repeat `--safe` | city jurisdiction / organization lines | after: people with a membership / active upper+lower / state orgs |
|---|---|---|---|---|---|
| Arkansas | 389 created, 0 updated, exit 1 | 389 created, 0 updated, exit 0 | 0 / 0 | **500 / 500** (as the yml) | **378** / **132** / 504 |
| Texas | 581 created, 0 updated | 581 created, 0 updated, exit 0 | 0 / 0 | **97 / 97** (the yml lists 99: 2 fewer lines; not explained, report only) | **448** / **178** / 101 |
| Ohio | 430 created, 0 updated | 430 created, 0 updated, exit 0 | 0 / 0 | **39 / 39** | **385** / **131** / 43 |
No "went missing" lines, no other state in any output. People with a membership are fewer than files (AR 378 of 389, TX 448 of 581, OH 385 of 430): the files with no membership linking to a state organization (mayors and similar), report only. Active seats: AR 132 of 135, TX 178 of 181, OH 131 of 132 (as your file counts).

Not done: Part C (the real Nelson fill), Delaware, West Virginia, any scrape or manifest change, the switch-on of any of these states. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
