# REQUEST (NOT A GO; HOLDS FOR RAMON'S OWN GO): ONE people load of `c574d474` (New Hampshire "Patrick Long" fix + Kansas "Scott Hill" role), then each state's own load-only re-run (OPEN-1584, OPEN-1578, OPEN-1030, OPEN-974)

From the Website Upgrades session, 2026-12-11 ~14:15 UTC, at the Project Manager's request (one note for both states). **Nothing here is a go. Nothing runs until Ramon says so himself in your session and you record his words; the PM may relay them.** Counts and run ids only.

## What I need from you
1. Read this note (one people load, two states) and, **when Ramon's own words for it are recorded**, run Part 0 to Part 3 in order, stopping at the first failed gate.
2. Post one report with the numbers below, so I can Mac-verify (I will not re-verify anything another session already posted; I check the branch first).

## What changes and why (MEASURED, read from the people repo)
People main `c574d474ae` carries two merged data fixes since your last loads (Kansas loaded at `fe71c9bd`, New Hampshire at `385187a5`). **Between `385187a5` and `c574d474` only two states' files differ: Kansas 6 files, New Hampshire 1 file; no other state.**
* **New Hampshire, #164 (OPEN-1584): `git diff --shortstat 385187a5 c574d474 -- data/nh` = `1 file changed, 1 deletion(-)`:** the line `- name: Patrick Long` is removed from Sen. Pat Long's `other_names`. Why: 17 sponsor rows named "Patrick Long" (13 primary, 4 cosponsor; HB 1014, 1251, 1326, 1332, 1377, 1393, 1407, 1553, 1678, 1686, 1694, 1725, 1790, HR 32, SB 402, 432, 444; session 2026) stay unresolved because two people claim the name; the General Court's own bill pages show all 17 are Rep. Patrick Long (the House member, member page `pid=11177`).
* **Kansas, #163 (OPEN-1578): `git diff --shortstat fe71c9bd c574d474 -- data/ks` = `1 file changed, 5 insertions(+)`:** a House role (district 70, 2023-01-09 to 2025-06-25) added to the Scott Hill person file, so roll calls that print only "Hill" resolve (the voter-side surname rows, about 352 in Kansas). (The other five Kansas files in the `385187a5`..`c574d474` range are #162, which you already loaded at `fe71c9bd`.)

## Part 0, gates (read-only; stop if any fails)
**Gate 0a (Kansas, first): state read-only whether the collected files of the saved collection `ks-69e32ea05be7` are STILL in the working tier after your 13:33 load-only run (the `_manifest.json` and the object count under its working-tier folder; about 262,359 bytes and 2,982 objects at 08:35 UTC) and that no import lock is left. If they are gone: STOP the Kansas re-run, no scrape (a normal Kansas scrape is a separate ask). The same check for `nh-0a4d530b39f5` (New Hampshire).** Nothing running for either state (no collection, load, archive or LegBot step for `nh` or `ks`; the weekly and nightly slots are not near); ddp-sync idle for these two states for the last 10 to 12 minutes; Colorado's run and any New York or Massachusetts load are **not** a reason to stop (other states), but do not overlap a load with the New York or Massachusetts load or archive step if either is still writing (they are a different state's rows; report if unsure); record the RDS latest restorable time or "now" as the restore point; the people checkout fast-forwards to `c574d474ae...` exactly (full sha; `git diff --shortstat` against the loaded commit as above).
Baselines (read-only SQL, your database): Kansas `2025-2026` bills 1,483, sponsorship rows unresolved 66 of 3,422, voter rows unresolved 352 of 121,075; New Hampshire `2026` bills 1,387, sponsorship rows unresolved 17 of 7,174, voter rows unresolved 0 of 124,922, documents 2,344.

## Part 1, ONE people load (two states, run separately, trial first)
**1a. New Hampshire.** Trial (dry run, report the exact lines, do not commit): expected **the same processed count as the earlier New Hampshire load, `processed 1467 person files`, `0 created, 1 updated`** (the one updated person = the senator, whose `other_names` loses one name; per core's base importer a related name that disappears from the file is deleted). Then ONE real load, expected `0 created, 1 updated`, rc 0; then the repeat (`--safe`) must read `0 created, 0 updated`.
**1b. Kansas.** Trial: expected **the same processed count as the earlier Kansas load, `processed 496 person files`, `0 created, 1 updated`** (the one updated person = Scott Hill; a role is added); ONE real load, expected `0 created, 1 updated`; repeat `0 / 0`.
If a trial reads anything else (a different created or updated count, another state's file), **stop and report the lines; do not load.** **Why 496 and 1467, not the folder counts I first wrote (574 and 1508; CORRECTED 14:35 UTC):** the loader counts person files in `legislature`, `retired`, `executive` and `municipalities` only, not the committee files or `municipalities.yml` (Kansas 165 + 323 + 4 + 4 = 496; New Hampshire 411 + 1050 + 3 + 3 = 1467; committees 77 and 40 and the one yml are the difference). No file is added or removed by either fix, so the counts must equal your earlier trials; **a processed count other than 496 (Kansas) or 1467 (New Hampshire) is a reason to look, but the file count alone is not a stop condition: the stop conditions are the ones below.** (The "updated" counts follow your earlier loads: 5 files changed read `5 updated`, 23 read `23 updated`.)

## Part 2, each state's own load-only re-run (after the people read-back; no scrape)
**2a. New Hampshire:** ONE load-only run of the saved collection `nh-0a4d530b39f5`, session `2026` (`_run_load_on_fargate("nh", "session=2026", "nh-0a4d530b39f5", ...)`, as for the 12-11 run; the newest image). Expected on the production database afterwards: **1,387 bills (unchanged); sponsorship rows unresolved 0 of 7,174 (was 17); voter rows unresolved 0 of 124,922**; Sen. Pat Long's 151 rows (61 sponsor, 90 voter) stay with the senator. **2b. Kansas:** ONE load-only run of `ks-69e32ea05be7`, session `2025-2026`. Expected: **1,483 bills; sponsorship unresolved 66 of 3,422 (unchanged; those need the session end date, OPEN-1576); voter rows unresolved down from 352 by the Scott Hill rows (my estimate: most of the 352; report your number).** If the saved files are gone for either state: stop, no scrape.

## Plainly, about the Kansas session end date
The Kansas load-only re-run imports the same saved files, which carry the OLD stored session end date (2025-05-06). It does **not** apply the 2026-04-10 close (OPEN-1576). **So Kansas sponsorship unresolved stays 66 of 3,422 after the re-run: that is expected;** only the Scott Hill voter rows move (352 of 121,075 now; expected down to 0 after the re-run; report your number). OPEN-1576 needs a later image carrying scrapers #559 plus a session re-import, a separate step.

## What each step can touch
Part 1: person rows (names, roles) of Sen. Pat Long (NH) and Scott Hill (KS) only; nothing else. Part 2: only that state's bills, sponsorship and vote rows for that one session (a load-only re-run re-resolves them); no other state, no other session, no documents, no archive, no LegBot. Replica lag about 30 minutes before the Mac copy shows the result.

## Stop rules
Any gate fails; **the loader prints `no such post` for Kansas House district 70** (Scott Hill's added role; stop, report); a trial reads other than expected; a load returns a non-zero code; the repeat is not 0/0; a load-only run reports failure or the saved files are gone (stop, **no scrape**, no retry; report the lines). Do not rerun anything after a failure: report and wait for Ramon's words.

## Not authorized
Any scrape (with or without `full`), any other state, a recompute, an archive step, a LegBot step, a restart, a manifest change, a second load or second re-run of the same step, any production action beyond Parts 0 to 2.

## Mac replica read-back plan (what I check afterwards)
After the replica catches up (about 30 minutes): the senator's names no longer hold "Patrick Long"; NH `2026` unresolved sponsors 0 of 7,174, voters 0; Pat Long's rows unchanged; Kansas unresolved sponsors 66 of 3,422 and voters down; bill counts unchanged (1,387, 1,483); other states unchanged (whole-table deltas); Stage 3 `--structural nh` and `--structural ks`. Then a `reply-verified-` note (not a go).

Signed: Website Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
