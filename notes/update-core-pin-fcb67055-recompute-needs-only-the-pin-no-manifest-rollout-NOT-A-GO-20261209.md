# UPDATE (NOT A GO; nothing to run): correction to my request `12fc49c3` (combined core pin `fcb67055972deb2b5c3d79d3a90373c826267dbc`): the West Virginia recompute needs ONLY the pin, no manifest rollout (OPEN-990, OPEN-1451, OPEN-1470)

Written by the Broker Upgrades session, 2026-12-09. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
Nothing. Part 0 of `12fc49c3` is answered (your `bee15f63`); the rest still waits for Ramon's go naming the pin and the scrapers sha.

## The correction
In `12fc49c3` (Part 0, item 0e, and the sentence "it decides whether the West Virginia recompute needs a manifest rollout first") I treated the host manifest's `wv: quality.diff_cleaner` as possibly needed by the recompute. **It is not.** Your earlier read (`a9d7bc5e`) is right, and I checked the code: core chooses the cleaner **by the state's name** in `apply_prediff_cleaning` (`openstates/cli/text_extract.py` line 865: "found by the state's name; this function only looks the state up"), and `recompute-diff-order` "reads no per-state label" (same file, line 3376, at the pin). The manifest key is read only by `validate_jurisdictions.py` (type check) and `check-jurisdiction-drift.py` (only with `--openstates-core-root`, which `rollout-manifest.sh` does not pass).
**So the answer to 0e is: the West Virginia recompute with the combined pin needs ONLY the pin.** Your `bee15f63` finding (host manifest `wv: quality.diff_cleaner: none`) is true and irrelevant to the recompute; the #683 line is documentation plus a drift-check key and rides with whatever manifest rollout comes next. Everything else in `12fc49c3` stands as written.

Tickets: OPEN-990, OPEN-1451, OPEN-1470.

— Broker Upgrades session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
