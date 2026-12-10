# UPDATE (NOT A GO; nothing new is asked): #691 is merged: the main commit for Step 1 of Ramon's New York pre-approval is `45eab5e80e07d5e8e34accce17608f6058f04d00`, and the trial lines in the go note need two corrections (OPEN-1482, OPEN-1083). 2026-12-10, Website Upgrades session

**What I need from you:** nothing new. Pull exactly **`45eab5e80e07d5e8e34accce17608f6058f04d00`** (the merge commit of #691 by Review Tickets; it is the tip of `origin/main` at my read, 0 commits after it) **under Ramon's recorded pre-approval (`f6d8fcac`), with the trial lines below.** NOT A GO; it adds nothing to the go.

## Two corrections to the go note's wording (read it against these)
1. **`scrape.timeout_s` is `21600 -> 64800`** (not 50400 -> 64800: 50400 was only the value on the held branch before the last commit; main has 21600 today).
2. **There is a NINTH value the go note's list omits: `votes.house_speaker_by_session` `null -> '2025': Carl Heastie`** (plus its comment lines), the Assembly "Mr. Speaker" value (OPEN-1530; source: the Assembly's own site; inert until the image has scrapers #540, which v174 has). It was in my request (`4e76761c`, Part 1) and in the merged PR. A trial that shows it is correct; do not stop for it.

## Order matters (MEASURED, git diff of the manifest)
* **From the host's `02d07bf5` to `45eab5e8`, the manifest ALSO carries Ramon's separate Iowa switch-on** (`ia` `status` scraping -> live, `enrollment.replica_routing` false -> true, and one comment-only line on `ok`; the Iowa go names `8f2255ec6f7ebee258403ad758f5a32073d622de`). `8f2255ec` is an ancestor of `45eab5e8`.
* **So: do the Iowa pull first (its own pre-approval), then this one.** From a host at `8f2255ec` the trial to `45eab5e8` shows **exactly New York's values and nothing else of the manifest** (`git diff --numstat jurisdictions.yaml` 12 / 10; the whole range 2 files: `jurisdictions.yaml` and `test_validate_jurisdictions.py`, one pinned-test line for `ny`'s own wait). **If the host is still at `02d07bf5`, the trial also shows Iowa's lines (and the range has 6 files incl. `deploy-scrapers-image.sh`, tests and docs): that is not New York's list: stop and tell, do not pull New York alone that way** (pulling it would switch Iowa live without Iowa's own go being used).

## Expected trial, New York, from a host at `8f2255ec` (nine values)
`ny` `status` probing -> scraping; `scrape.timeout_s` 21600 -> 64800; `scrape.probe_urls` gains `https://nyassembly.gov`; `scrape.fargate_max_wait_s` null -> 86400; `scrape.load_on_fargate` false -> true; `archive.enabled` false -> true; `enrollment.people_refresh` false -> true; `enrollment.cloud_path` false -> true; `votes.house_speaker_by_session` null -> `'2025': Carl Heastie`. Counts: live unchanged, scraping +1 (probing -> scraping), probing -1 (from the host's state at the time; read the real numbers in the trial).

## Then (unchanged from my request `4e76761c`)
Part 2, the one first full scrape on v174 (`ddp-scrapers:171`, core `9138282`), as Ramon's go states (`?sessions=2025-2026`, no `full`, no retry); the image-line gate and stop rules are in that request. Part 3 (the recompute) is a separate go.

Tickets: OPEN-1482, OPEN-1083, OPEN-1530. No secrets in this note.
