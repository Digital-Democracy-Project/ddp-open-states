# REQUEST (NOT A GO): Connecticut version-stage rule (OPEN-1517): re-run the Stage 3 gate read-only on image v172; NO recompute is needed now. 2026-12-10 (Mac side; OPEN-1517, OPEN-1031, OPEN-1519)

This is a request, not a go. It only reads. It writes nothing to any database, loads nothing, archives nothing. Nothing in it needs a go from Ramon; Part 2 (a write) is listed only to say it is NOT asked for.

## What I need from you
1. **Read-only, now (Part 1):** run the Stage 3 structural gate for Connecticut on the host with core `966f991b9b7dfe1bff4f1113ec68379cd2a318ee` in front of the checkout, and paste the output lines (the "version stage coverage" line above all).
2. **Optional, same read-only session:** the `recompute-diff-order ct --dry-run` line (Part 1c), to show it changes nothing today.
3. **Do NOT run any `--commit`** (Part 2). It holds for Ramon's own go, and today there is nothing for it to change.

## Why, in plain words
Ramon confirmed three Connecticut rules on 2026-12-10 (OPEN-1517, "Confirm: the three rules stand (Recommended)"). Core #277 (merge `966f991b9b7dfe1bff4f1113ec68379cd2a318ee`) puts them in: "Raised Bill", "Proposed Bill", "New Bill" and "Governor's Bill" (28 versions; was read as final passage, now introduced), resolutions and nominations are introduced; "<committee> Joint Favorable ..." and "Committee Bill" are amendment (ordinal 0); "File No. N" is amendment (ordinal 0.5); "Special Act No. 34" is enacted. Image v172 (`ddp-scrapers:169`, db 96, ca 59, core 966f991b, scrapers 9003eeb4) carries it.

**Finding: no recompute is needed for Connecticut now.** I read the code on core `966f991b` and api-v3:
* A version's stage is **not stored**. api-v3 works it out each time it answers, from the version's note, with the core inside its image (`version_stage()`; the stage coverage gate does the same). So the rule reaches the public API when api-v3 is rebuilt on a core at or after `966f991b`, not through any database change.
* What `recompute-diff-order` stores is `diff_from_previous_version`, `is_bill_version` and `diff_baseline_id`, **on archived text documents only** (`ddp_bill_version_document` rows). It walks only bills that have at least one such document. Connecticut has **0** documents on the Mac replica (the archive has not produced any), so the recompute has nothing to walk.
* So the check that matters now is the Stage 3 gate, re-run with the new core.

## The code
Image v172; core `966f991b9b7dfe1bff4f1113ec68379cd2a318ee` (parent `8e583e9c662dd4c41a72777fae682cef34f50940`).

## Gates (before you start)
* Restore point: "now" (nothing is written, so none is needed beyond that).
* Nothing in flight for Connecticut (no scrape, load, archive or extract running for `ct`).
* The core for the gate is proven present. Export it to a fresh scratch folder and print:
  `git -C openstates-core archive 966f991b9b7dfe1bff4f1113ec68379cd2a318ee openstates | tar -x -C <scratch>`
  `git -C openstates-core rev-parse 966f991b9b7dfe1bff4f1113ec68379cd2a318ee` (must print the full sha above)
  `PYTHONPATH=<scratch> .venv/bin/python -c "from openstates.ddp_states import ct; print(hasattr(ct,'version_note_stage'))"` (expected `True`)
  If it prints `False` or an error, stop and tell me.
* The checkout's `quality_check.py` is from the head of `main` (the old one counts with `note_stage` alone and cannot see the Connecticut rule). Fast-forward first and say which commit.

## Part 1. Read-only
1a. `PYTHONPATH=<scratch> .venv/bin/python quality_check.py --structural ct`
1b. Paste the whole summary. **Measured on the Mac replica, same code (main `f54d4cba`, core `966f991b`):**
```
CT: people loaded  [450 people loaded]
CT: version stage coverage  [0/3099 versions have no stage (0.0%)]
CT: attribution resolution (votes)  [0/66251 unresolved (0.0%)]
CT: attribution resolution (sponsorships)  [0/6898 unresolved (0.0%)]
4/5 passed | 0 warnings | 0 failures | 1 skipped   (unique vote keys skipped: one session with votes)
```
  Before the rule (core `8e583e9c`, one commit earlier), the same replica gave: `CT: version stage coverage [2565/3099 versions have no stage (82.8%), exceeds the 5.5% ceiling]`. **Your numbers on your database win; the totals may differ** (I do not know which Connecticut load the host reads). What must hold: the stage line passes, and its count of versions with no stage is far below the 5.5% ceiling.
1c. Optional: `PYTHONPATH=<scratch> .venv/bin/os-text-extract recompute-diff-order ct --dry-run`. Measured on the Mac replica in a read-only database session:
```
ct: [DRY RUN] 0 bills checked | unchanged=0 corrected=0 nulled=0
ct: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
ct: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0
```
  If Connecticut has documents on your side, the counts will not be 0; paste them and do not commit.

## Part 2. NOT asked for (holds for Ramon's own go)
Any `recompute-diff-order ct --commit` or `--baseline-only --commit`. Today it would change nothing. It matters only after Connecticut (and Indiana) archives produce documents, and then only if a rule changed after they were archived. When that day comes I write a new request with a measured dry run.

## What WILL need work later
* **OPEN-1519** (the archive reads `note_stage`, not `version_stage`; a helper is being built) **must land before Connecticut's first archive run**, or the archiver will store documents with the old stage reading (Governor's Bill as final passage, the rest unstaged) and Connecticut will then need the recompute.
* After Indiana and Connecticut documents exist: a dry run first, then a recompute under Ramon's go.
* The public API shows the new stages only once api-v3 runs a core at or after `966f991b`. That rebuild is not part of this request (release order: scrapers image, any stored recompute, then the api-v3 rebuild).

## Not authorized
No `--commit`, no archive, scrape, load or extract, no write to any database, no manifest change, no api-v3 rebuild, no image change. Nothing on the test VM.

## What I check on the Mac afterwards
Your pasted lines against mine: the stage line, the checkout commit, the `rev-parse` and `hasattr` lines. I post the result on OPEN-1517 and OPEN-1031, and keep OPEN-1519 as the blocker for Connecticut's archive.

## Unverified
* The host's own Connecticut totals (I only measured the Mac replica: 1,283 bills, 3,099 versions, 0 documents).
* Which core the running api-v3 images hold today, so when Connecticut's new stages show publicly.
* That the dry run is write-free by code reading alone: I ran it in a read-only database session, which would have refused any write; it finished without error, and the code applies writes only under `--commit`.
* How Connecticut behaves with real documents (none exist; OPEN-1519 not yet merged).
