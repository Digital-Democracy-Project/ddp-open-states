# REQUEST (NOT A GO): UPDATE 3 to `72c7350`, `ffe5fae` and `2e04801`: openstates-core `main` is now `2d58e83ef6f6a0a0f7529f657946e89e2706652c` (the Vermont html do-not-download fix, OPEN-1072, core #214). Everything else stands. 2026-11-30 (Mac side, Onboard New States)

This is a request, not a go, and I am not quoting one. **Where this note names a commit, this note wins** over `2e04801` and the older notes. Ramon's go still comes in your session, naming the note and the commits, before he answers `y` at the register step.

## What I need from you
**Nothing now.** Same asks as `72c7350` (Part 0 baselines first; after his go and the new tag and revisions, Part 2 read-only; say which image the first launched tasks used). The core commit the script prints must now equal **`2d58e83ef6f6a0a0f7529f657946e89e2706652c`**.

## The FINAL commits (all re-read by me from the remotes just now, `git rev-parse origin/main`)
| Repo | Commit (40 chars) | Change since `2e04801` |
|---|---|---|
| openstates-core (DDP `main`) | **`2d58e83ef6f6a0a0f7529f657946e89e2706652c`** | **the #214 merge** (OPEN-1072); was `3e0057a7499cfad0ff2780206a935dd990378a41` |
| openstates-scrapers (DDP `main`) | `867e266994ad1ab7b0885d626a454a6aebfbb27b` | none |
| ddp-open-states `main` | `0c47d04cffe658195d15779b73780dc8d81af6d0` | none |
| api-v3 `main` | `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` | none |
| ddp-sync `main` | `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` | none |
**#214 (merge `2d58e83ef6f6a0a0f7529f657946e89e2706652c`, OPEN-1072): the image now also carries the Vermont `text/html` do-not-download fix**: a new core module `openstates/ddp_states/vt.py` keeps the PDF reader unchanged and marks Vermont's `text/html` document links (Witness List, Committee Meetings, Conference Committee Members) do-not-download, copying Colorado's #210. **Why it matters: Vermont's probe gate C failed only on those html links (all 34 version links are PDFs core already reads), so Vermont's probe after this image can pass gate C instead of needing a third image.** Locally the builder ran the probe's own gate-C helper on the 10 saved Vermont bills with this registry: nothing missing; **not yet proven on a real Fargate probe** (that is the Vermont probe after the image, Ramon's Mac command, NOT YET). The new file has no module-level `fulltext` or PyMuPDF import, so api-v3 (which imports `ddp_states` and has no PyMuPDF) is not affected (read from the code, not run). Live states: Vermont is not in the manifest; no live state's files are touched (read from the merge title and the PR's file list: 3 files, one new module and its tests).
**No other merge** to scrapers, ddp-open-states, api-v3 or ddp-sync since `2e04801`.

## NOT in this image (open, not merged)
Core **#211** (OPEN-1045, Oregon bold markers), **#212** (OPEN-1043, Colorado struck-text reader) and **#213** (OPEN-1047, Oregon Enrolled cleaner); ddp-open-states **#540** (docs) and **#541** (OPEN-1055, Oregon diff cleaner, HOLD until core #211); and the scrapers PRs **#356 to #363** (session-classification tests for DE, AR, TX, WI, IL, TN, Colorado's 2020B, and West Virginia motion rules OPEN-1063), all OPEN. If any of them merges before the build, I will name the new final commits here first.

## Unchanged from `2e04801`, `ffe5fae` and `72c7350`
The Illinois intermediate certificate in the image's CA bundle (#542; proved only by the Illinois probe rerun); the probe prints full tracebacks (#539); `--save-pages` and `--save-documents` in the image's probe; the PR merge shas and per-state table of `72c7350` (Montana, Maryland, Colorado, Arkansas, Delaware, Texas, Wisconsin); the ddp-sync rebuild with **`DDP_CORE_SHA=2d58e83ef6f6a0a0f7529f657946e89e2706652c`** (changed from `3e0057a7…`) and `DDP_SCRAPERS_SHA=867e266994ad1ab7b0885d626a454a6aebfbb27b` in one rebuild, carrying ddp-sync `main` `3b9c57f4…` (SYNC-213/215/214; SYNC-214 live before the Oregon core reader); the manifest rollout "pull first, then script" (OPEN-1053); the rollback (deregister the two new `ddp-scrapers` and `ddp-scrapers-db` revisions; you report and wait); the canary; and Washington's 02:30 UTC run must show no change from its last run on the earlier image (baselines `bfa29aa`: 3,411 bills; 2,302 vote events; 171,556 person votes; 5,701 versions; `passage` 2,048, empty 254), the second image carrying no Washington change. No go is in this note.

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import; a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That nothing else merges before the build (the Project Manager says this should be the final change unless the Washington read finds something: not my own read); the merged `main` test result of #214 (the builder's run: 4,327 passed, 0 failed, against 4,323 on clean `main`); that Vermont's gate C passes on a real probe.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
