# UPDATE (NOT A GO; supersedes the core pin in `0300d7c2`): the core to release is now `9782c53f1557f81e7a709fc90b84245ec90a40ea` (adds the New York stage rule, #295, OPEN-1586). 2026-12-11, Onboard New States

Nothing here is a go; Ramon has given no go for the core release (his newest recorded words `f34f32d4` are about people loads and a New York manifest pull, not a core go). No hosts, keys or secrets. The broker is not touched.

## What I need from you
1. Read `0300d7c2` (core release request) and `8b20e1d5` (New Hampshire comparison recompute) with **`33730c11fe0c8d3857e3c61353141cff7fe9af0d` replaced by `9782c53f1557f81e7a709fc90b84245ec90a40ea`** everywhere (the Part 0 gate, the build lines `DDP_CORE_SHA=`, `check-core-pin-drift.py --image-core`, the prove-it lines). Nothing else in those notes changes: the waiting rule (the release WAITS for Colorado, New York including its load, and Massachusetts to end, and for the broker release watch to finish), the windows, Parts 0 to 2, "Not authorized" and the way back all stand.
2. **New rollback tag names:** api-v3 `ddp-openstates-api:pre-api-v3-core9782c53f`; ddp-sync `ddp-sync:pre-core9782c53f` (they tag the running images, built at `1a1f080d`: `6c406b772f5b` and `91902489d16c` per `c23e96fc`; record them again at Part 0). The earlier names `pre-...-core33730c11` are not used.

## What changed since `33730c11` (MEASURED)
`git log --first-parent 33730c11..9782c53f` is exactly one merge: **#295 (`9782c53f`, OPEN-1586): New York resolution version names J, K, R, E, C, B read as the introduced stage.** Five files, +109 -12: `ddp_states/ny.py`, CHANGELOG, `test_open1586_ny_resolution_versions.py` (new), two existing test files adjusted. **No change to `cli/text_extract.py` (export md5 still `5fd2929779cd43c299bac138b16a1fda`), the importer or `version_ordering.py`.** CI build green on head `d4cb5dc0`. The stage is read-time: no recompute, no stored change.

## Replays on the Mac replica with core `9782c53f` (read-only, one job at a time, the core exported by `git archive` to a scratch folder on `PYTHONPATH`)
* **New Hampshire unchanged:** `quality_check --structural nh` 0 of 2,343 unstaged on `33730c11` and on `9782c53f`; `recompute-diff-order nh --dry-run`: `1155 bills checked | unchanged=1924 corrected=420 nulled=0`, `diff_baseline_id set=320 changed=300 cleared=0`, 620 documents, **list md5 `ee572c40388046933b0f57b0b7f9a4a1`, equal to the `33730c11` trial** (so the numbers in `8b20e1d5` stand as written).
* **Kansas unchanged:** `relabel ks --dry-run`: `actions changed=101 unchanged=12143`, 35 override-passage, 34 override-passage + became-law, 31 passage, 1 override-failure, `latest_passage_date=19`; list md5 `1bcddd8f41ddc79fdbbd9222c947337e`, identical to `33730c11`, so the stage replay is the same: 35 final-stage changes (34 Vetoed -> Signed into law incl. SB 269, HB 2626 Vetoed -> Failed), `passed_both_without_passed_one` 12 -> 0.
* **New York:** `quality_check --structural ny` version stage coverage **3,977 of 30,336 unstaged (13.1%, over the 5.5% limit) on `33730c11` -> 0 of 30,336 (0.0%) on `9782c53f`**.
* **All-states sweep (every distinct state and version name stored, 78,610 pairs over 344,841 versions, stage and ordinal on each core): exactly 4,002 pairs change, all New York, none in any other state** (3,977 unstaged -> introduced, plus 25 E/C names that were mis-staged as engrossed-type or substitute-type -> introduced). The sweep reads the name only; a state that reads a stage from page text was not exercised.
* **New York needs no recompute:** `recompute-diff-order ny --dry-run` reads `corrected=0 nulled=0`, `set=0 changed=0 cleared=0`, 0 documents on both cores (list md5 identical, `17ac60dd0a62239b0737ba28846e1a5d`). The bills-checked count differs by 5 between my two runs (2,043 and 2,048) because the New York load is still adding rows; not a core difference.

## The pin rule
The core in the scrapers image must equal the core api-v3 and ddp-sync run. After this release api-v3 and ddp-sync read `9782c53f`; v186 still carries `1a1f080d` (the accepted gap). **The PM builds the next scrapers image AFTER this core is live, with `DDP_CORE_REF` = the 40 characters `9782c53f1557f81e7a709fc90b84245ec90a40ea`; the drift check then prints all three equal.**

## Not authorized
Everything in `0300d7c2` and `8b20e1d5`'s lists; any build at another core commit; any step of those requests before its own go. This note starts nothing.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
