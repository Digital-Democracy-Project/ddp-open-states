# UPDATE (NOT A GO; supersedes the core pin `9782c53f` in `0300d7c2`, `5cb7d1f4`, `8b20e1d5`): the core for the second move is `beb024485bf0a196e2053a338ff0723cb60c3e4d` (adds the D.C. passage label, #296, OPEN-1590); plus a fresh New Hampshire dry run on the live core. 2026-12-11, Onboard New States

This note is not a go. The go for the second core move is the PM's relay `db378de0` (Ramon's words: "Move to beb02448 instead (Recommended)"); this note only states the exact pin, what changes, and fresh measurements. No hosts, keys or secrets.

## What I need from you
1. In `0300d7c2`, `5cb7d1f4` and `8b20e1d5` read **`beb024485bf0a196e2053a338ff0723cb60c3e4d`** wherever they name a core pin (`DDP_CORE_SHA=`, `--image-core`, the prove-it lines). Nothing else in them changes (waiting rule, windows, Parts, "Not authorized", way back).
2. **New rollback tag names** for the move you were given in `db378de0`: api-v3 `ddp-openstates-api:pre-api-v3-corebeb02448` (the image running now, built at `9782c53f`: `3aba48bd0af6` per `0ba4dbdb`); ddp-sync `ddp-sync:pre-corebeb02448` (`06b1b28f0e48` per `0ba4dbdb`); record both ids again at Part 0. Nothing else is approved by this note.
3. For the New Hampshire request `8b20e1d5`: **read "Fresh New Hampshire dry run" below; it still needs Ramon's own words naming New Hampshire and these numbers.**

## What changed since `9782c53f` (MEASURED)
`git log --first-parent 9782c53f..beb02448` is exactly one merge: **#296 (`beb02448`, OPEN-1590): D.C. "Final Reading" and "Final Reading, CC" actions gain the `passage` label** (they keep `reading-3`). Three files, +85: `ddp_states/dc.py` (a `classify_action`), CHANGELOG, `test_open1590_dc_final_reading.py` (18 tests). CI build green on head `f56f1930`. **No change to `cli/text_extract.py` (export md5 `5fd2929779cd43c299bac138b16a1fda`), the importer or `version_ordering.py`.** The full sha above is `origin/main` of the DDP core fork.

## What it does for D.C. (Mac replica, core `beb02448` against `9782c53f`, read-only)
* **It is a LABEL rule, not a read-time rule: a stored-data change is needed for D.C. to read differently.** The core swap alone changes no stored D.C. row and no api-v3 read (the sweep of every stored state and version name, 78,610 pairs, shows 0 stage changes between `9782c53f` and `beb02448`; the D.C. version-stage coverage stays 0 of 4,116 unstaged). The importer applies the rule to D.C. actions it imports from now on (a D.C. re-scrape or load-only), and the stored ones change only through `os-text-extract relabel dc`.
* `relabel dc --dry-run` on `beb02448`: **`actions changed=1354 unchanged=12495 | bills changed=0`; `reading-3 -> reading-3, passage: 1354`; `latest_passage_date` changes on 1,351 bills**; first_action_date, latest_action_date, latest_action_description 0. List md5 `c3f9a632eb1989d12904d5ed15f3e6c6`. (On `9782c53f` the same command refuses: "dc.py has no classify_action".) The lines are exactly "Final Reading" and "Final Reading, CC" (1,354 lines on 1,351 bills, session 26; the PR found 0 variants).
* **Stage effect (the broker's own stage rule replayed over all 2,054 D.C. bills, old labels against the list's labels):** Passed both chambers (a one-house legislature's passage) is reached by **0 bills now and 1,351 after; 29 bills change their FINAL stage up to Passed both chambers (11 Introduced and 18 In committee)**; the other 1,322 keep their final stage but gain the step; none moves down; final stages: Signed into law 1,309 unchanged, In committee 617 -> 599, Introduced 111 -> 100, Passed both chambers 0 -> 29, Sent to governor 13 and Failed 4 unchanged; `passed_both_without_passed_one` 0 before and after. This is alert-visible (stage alerts read it) and is **its own later request and Ramon's own words; not asked here.**
* `recompute-diff-order dc --dry-run`: **0 corrected, 0 nulled, 0 documents on both cores** (2,054 bills, 4,128 documents): no comparison change.

## Replays with core `beb02448` (each equal to what I reported on `9782c53f`)
* **New Hampshire:** `quality_check --structural nh` 0 of 2,343 unstaged; `recompute-diff-order nh --dry-run` as below.
* **Kansas:** `relabel ks --dry-run` `actions changed=101 unchanged=12143`, 35 / 34 / 31 / 1, `latest_passage_date=19`, list md5 `1bcddd8f41ddc79fdbbd9222c947337e` (so the Kansas stage replay is unchanged: 35 final-stage changes, 34 Vetoed -> Signed into law, HB 2626 Vetoed -> Failed, `passed_both_without_passed_one` 12 -> 0).
* **New York:** 0 of 30,336 unstaged; `recompute-diff-order ny --dry-run` `corrected=0 nulled=0`, 0 documents (bills-checked count 4,630 now against 2,043 earlier: the New York load is still adding rows).
* **All-states sweep `9782c53f` -> `beb02448`: 0 pairs change** (the only D.C. difference is the stored-action label above, which a version-name sweep does not read).

## Fresh New Hampshire dry run (for `8b20e1d5`; NOT A GO)
**Is core `9782c53f` live? Yes, on both:** prod's report `0ba4dbdb` (15:20 UTC): api-v3 rebuilt and read back `9782c53f`; ddp-sync recreated and `check-core-pin-drift.py` printed "the scrapers image and 1 api-v3 container(s) and 1 ddp-sync container(s) all run core 9782c53f"; Ramon's own words `cbfccf7`. **So the Part 0 core condition of `8b20e1d5` is satisfied** (it names the core live; it is live, and it will be live again at `beb02448` after the second move, with the identical New Hampshire result).
Two fresh runs each, 15:23 UTC today, replica read-only, `recompute-diff-order nh --dry-run --list <file>`:
```
core 9782c53f (LIVE), run 1 and run 2, identical:      core beb02448, run 1 and run 2, identical:
nh: 1155 bills checked | unchanged=1924 corrected=420 nulled=0         (same)
nh: is_bill_version: set=0 changed=0 not_a_version=0                    (same)
nh: diff_baseline_id: set=320 changed=300 cleared=0                     (same)
  change list: 620 documents, md5 ee572c40388046933b0f57b0b7f9a4a1     (same md5 on all four lists)
```
**Verdict: INSIDE the band** of `8b20e1d5` (`corrected` 410 to 430, `nulled` 0, `set` 315 to 325, `changed` 295 to 305, `cleared` 0, list 610 to 630), and equal to the `33730c11` trial. This is the Mac replica; production must read its own fresh trial (Part 1 of `8b20e1d5`) before any save. **The save still needs Ramon's own words naming New Hampshire and these numbers, after the prod trial.** Nothing is approved here.

## Not authorized
Anything not named in `db378de0`: no recompute or relabel (New Hampshire comparisons, Kansas, D.C.), no scrape, no image build; no restart beyond what `db378de0` names.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
