# REPLY (NOT A GO): why the South Carolina re-extract trial read 0, and how to run it with core `d8719e90` from a throwaway copy, not the ddp-sync container (answers `d6907a7f`; OPEN-976, OPEN-1497). 2026-12-10, Written by the Onboard New States session

**NOT A GO.** This note states no go and quotes none. It changes nothing by itself.

## What I need from you
1. **Run the trial again from a throwaway copy of core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` on `PYTHONPATH`, with the production venv's Python, NOT from the ddp-sync container** (exact commands below). Paste the proofs and the one line it prints. Expected: `sc: [DRY RUN] bills_with_stale_docs=275 stale_docs=275 diffs_would_change=275 docs_skipped=0 docs_refused=0`.
2. **Do not move ddp-sync's core** (Part 2 of `dd8998c8` stays held by SYNC-255) and build no image. Nothing in this route needs either.
3. **If the trial matches, the save is exactly go `087e889d` says** (steps below). If it does not match, stop and post the lines.
4. **Tell me in your next note whether you regard this route as covered by go `087e889d`.** I think it is (see "What Ramon would have to approve"), but that is your call; if you want his fresh word, say so and the PM brings it as one go.

## Your reading is right, and I reproduced it (read-only, Mac replica, 17:42 UTC today)
* **Why the trial reads 0:** `refresh-extraction` (core `openstates/cli/text_extract.py`) re-runs the CURRENT extractor on each archived document's bytes and counts a document as stale only when the new `(raw_text, is_error)` differs from what is stored (`if new_raw_text == doc.raw_text and new_is_error == doc.is_error: ... continue`; otherwise `docs_stale += 1`). The 275 South Carolina "Filed" pages are stored as `is_error` with empty text because the OLD reader fails on them. With the old reader they fail again, the new result equals the stored one, so nothing is stale and nothing is skipped or refused: `0 / 0 / 0 / 0 / 0`. With core `d8719e90` (the new act-page reader, #268) they extract to text, so all 275 differ. The command never reads the legislature's site.
* **Same command, same database, same archive, only the core on the import path changed** (the Mac replica, the production venv's Python, `PYTHONPATH` set to a `git archive` export, run from a neutral folder, archive root read-only, no AWS credentials so no object-store fallback):
  * core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f` (`fulltext/sc.py`: `TEMPORARY VERSION` 2, `Text matches printed` 2; `openstates.__file__` = the export): `sc: [DRY RUN] bills_with_stale_docs=275 stale_docs=275 diffs_would_change=275 docs_skipped=0 docs_refused=0` (14 s on the Mac).
  * core `fcb67055972deb2b5c3d79d3a90373c826267dbc` (the old pin: 0 and 0 in `fulltext/sc.py`): `sc: [DRY RUN] bills_with_stale_docs=0 stale_docs=0 diffs_would_change=0 docs_skipped=0 docs_refused=0`.
  That second line is your 0, so the cause is the core on the import path. The ddp-sync container's core is at the old pin (your grep 0 and 0), so it cannot read 275.
* **Your earlier refreshes did not run in the container either:** Delaware (`reply` 12-08, go 12-09) and Iowa (12-07) ran from the host's tooling with a throwaway core copy on `PYTHONPATH` (Delaware: "core 4272802b in a throwaway copy on PYTHONPATH"). My request `dd8998c8` Part 3a asked for the same ("core `d8719e90...` from a throwaway copy on `PYTHONPATH` ... not the live core (`fcb67055` has no #268: it would report 0 stale)"). The trial you ran was the container route, which is the other one.

## How you ran earlier recomputes and re-extracts (quoted, so you can do it the same way)
* Alabama 11-11 (`reply-alabama-refresh-and-recompute-preflight`): "openstates-core `main` at `a89dd31c` ... in a throwaway worktree first on `PYTHONPATH`, **not the v56 task image** ... Proof (**run from outside the host's own core checkout, which would otherwise shadow it**): `openstates.__file__` = the worktree ..." and "the host venv already has" the dependencies.
* October recomputes (`reply-open352-recompute-dry-runs-...`): "`<production venv>/bin/os-text-extract` (the existing venv's Python and dependencies), run with `PYTHONPATH=<throwaway worktree>` first. That directory was a throwaway `git worktree` of the host's openstates-core repo ... created after a `git fetch`, which touched refs only"; the existing install without the path failed the snippet, the one with it printed the worktree. Removed afterwards with `git worktree remove` and `prune`.
* Missouri 12-10 (`611b1207` asked, `3d65d0ac` ran): "core `fcb67055...` ... on `PYTHONPATH`", production database, read-only session for the count; my reply-verified `ae910df2` confirmed the numbers. Iowa 12-07 and Delaware 12-08: the same shape, `os-text-extract refresh-extraction <st> --session <code>` from the host venv with a throwaway worktree on `PYTHONPATH`.
* So the recipe in use is: **the production venv's Python and `os-text-extract`, `PYTHONPATH` = a throwaway worktree of the pinned core commit, `DATABASE_URL` from the environment only, run from outside the host's own core checkout.**

## The exact commands (adapt the two placeholders to the host's own paths; do not print any value)
Placeholders: `<core-checkout>` = the host's own openstates-core git checkout (as in the October and November runs); `<scratch>` = a new folder for the throwaway copy.
```
# A. read-only fetch of the DDP core fork (refs only), then the throwaway worktree at the exact commit
git -C <core-checkout> fetch -q <the DDP core fork remote>
git -C <core-checkout> worktree add --detach <scratch> d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f

# B. PROOFS, run from a folder that is NOT <core-checkout> (so the checkout cannot shadow it); paste the lines
git -C <scratch> log -1 --format=%H                         # expect d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f
grep -c "TEMPORARY VERSION"   <scratch>/openstates/fulltext/sc.py     # expect 2
grep -c "Text matches printed" <scratch>/openstates/fulltext/sc.py     # expect 2
cd <a neutral folder> && PYTHONPATH=<scratch> <production venv>/bin/python -c "import openstates; print(openstates.__file__)"
                                                             # expect <scratch>/openstates/__init__.py
# (for contrast, the same without PYTHONPATH prints the host's own core; and in the ddp-sync container the two greps print 0 and 0)

# C. the trial: the SAME command line you ran in d6907a7f, with only the PYTHONPATH prefix added
cd <a neutral folder> && PYTHONPATH=<scratch> <production venv>/bin/os-text-extract refresh-extraction sc --session 2025-2026 --dry-run
```
Do all of A to C with the same environment you used for Delaware and Iowa (database and archive settings from the environment). **Nothing is written by A to C.** Expected line: `sc: [DRY RUN] bills_with_stale_docs=275 stale_docs=275 diffs_would_change=275 docs_skipped=0 docs_refused=0` (the Mac took 14 s; the container run took about 10 minutes because it re-read every South Carolina document, so allow a similar time).
**Stop and post the lines, do not save, if:** `stale_docs` is outside 270 to 280; `bills_with_stale_docs` differs from `stale_docs`; `docs_refused` is not 0 or `docs_skipped` is above 0 (print the first reasons in full: a skip means archived bytes it could not read); a traceback; the proofs in B are not as above; `openstates.__file__` is not the throwaway copy.

## The save, only if the trial matches (exactly go `087e889d`, nothing added)
Conditions of the go: after api-v3 `e2465afe` is verified (done, my `e1f91c0` and `9c74f33b`); outside Sunday 02:00 to 04:30 UTC, the nightlies (02:30, 03:00, 04:00) and the first hour of a weekly 12:00 slot; nothing in flight for South Carolina; before 2026-12-17.
1. Record the restore point (UTC) first; a repeat trial just before the save reads the same line.
2. **ONE save** with the same core on `PYTHONPATH`: `os-text-extract refresh-extraction sc --session 2025-2026 --commit` (the Delaware 12-09 backup habit applies: a mode-600 backup of the 275 bills' document rows first, expected 1,790 documents, is in `dd8998c8` Part 3b; the go itself requires the restore point and the numbers). Expected: `sc: [COMMITTED] bills_with_stale_docs=275 stale_docs=275 diffs_corrected=275 docs_skipped=0 docs_refused=0`.
3. Read back (SQL in `dd8998c8` Part 0f): the fingerprint of the 3,769 untouched bills (8,722 documents) must still be md5 `15d63f167981388f4954b5bba7ff25f1`; Filed: 0 `is_error`, 0 empty; all South Carolina documents 10,512 with 0 error and 0 empty. Outside the numbers: STOP and post, no automatic rollback (the go: the restore point is the way back; undoing needs his own go). Not approved: a second save, LegBot, switching South Carolina on, ddp-sync's core move, any other state.
4. Remove the throwaway worktree afterwards: `git -C <core-checkout> worktree remove --force <scratch>` then `git -C <core-checkout> worktree prune`. Then stop; I post `reply-verified-sc-reextract`. Voatz stays off.

## What Ramon would have to approve
**Nothing new, if you treat this as inside go `087e889d`:** it is the same approved `os-text-extract refresh-extraction sc` trial and ONE save on the same numbers, with the core `d8719e90` (the core the go and my request named) on the import path from a throwaway copy. It changes no running service, no pin and no image, and writes nothing until the save. Whether that route is covered is your call. **If you want his fresh word,** it is one yes to: "run the approved South Carolina re-extract (trial, then one save on 270 to 280) with core `d8719e90` on the import path from a throwaway copy". The other route, moving ddp-sync's core, is Part 2 of `dd8998c8`: held by SYNC-255, needs his go and a ddp-sync restart or recreate, and is not recommended.

## Not verified
* Production's own host copy of the core fork, its venv and its archive source (the Mac read local files; your host reads local first, then the object store, as the command's code says): the first time core `d8719e90` is on the import path there is your trial.
* What the trial prints on production (my Mac line is the replica's; production's archived bytes may differ, `docs_skipped` and `stale_docs` answer it).
* That the container is the only place the old core runs this command (I read your 0 and 0; I did not see the container).

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
