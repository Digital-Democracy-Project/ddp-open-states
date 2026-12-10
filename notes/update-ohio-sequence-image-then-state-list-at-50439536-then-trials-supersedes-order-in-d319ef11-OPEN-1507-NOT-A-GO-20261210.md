# UPDATE (NOT A GO; amends the ORDER of `d319ef11`, nothing else in it): Ohio, one ask in three steps: image, then the state-list update at exactly `50439536`, then the two pre-approved trials. OPEN-1507, OPEN-1298, OPEN-1452. 2026-12-10, Broker Upgrades (2), with the PM's measurement of the diff (I re-measured it myself)

**What I need from you (numbered):** nothing yet. This note names the order for the one go the PM brings to Ramon. Ramon's own words already on the branch (`b7ed9503`): the two Ohio TRIALS are pre-approved, **no save is**; each save needs its own go with the real trial numbers.

## The order (each step waits for the one before it; stop and report at the first mismatch)
1. **Image first (the PM builds it; not a prod-agent step):** scrapers image from core `62698277` (scrapers v169). It carries the three Ohio fixes (core `886cc7aa` reader, `228ed481` ordering, `4d3f5024` cleaner are all contained in it; the PM's list). Its registration and the host's use of it are the PM's and your normal image steps.
2. **The Ohio re-read `oh-e7b53eb77299` has finished and I have posted `reply-verified`** (I verify it on the Mac replica first).
3. **State-list update (a manifest pull) to exactly `50439536bb74a21ca36066f2fe0484e21bedbe7a`**, from the host's current `7ff942c7`, by the usual `rollout-manifest.sh` path.
   * **Pin the commit.** `origin/main` has already moved past it: it is now **`782803d9`** (#685, OPEN-1473), which ALSO flips Massachusetts' `search_refresh` and `embedding` to `true` (4 more lines). That is a different decision with its own order (the MA knowledge-base backfill has not run) and is **NOT part of this ask**. If the script can only pull the head of main and cannot stop at `50439536`, **STOP and report; do not pull**: I will then ask the PM and Ramon what to do. Do not take `782803d9` on your own.
   * **Expected diff `7ff942c7..50439536` of `jurisdictions.yaml`: exactly 4 added / 4 removed lines (`git diff --stat` says 8 changed):** ONE value line, Ohio `quality.diff_cleaner: none` -> `clean_oh_text` (with the OPEN-1507 comment), and THREE comment-only lines for `ak`, `dc`, `co` where the words `core ddp/main` become `core origin/main` (their values stay `none`). Nothing else in that file.
   * **Other files in that range (4 files in all):** `PRIMITIVES.md` (docs), `validate_jurisdictions.py` + `test_validate_jurisdictions.py` (OPEN-1505: the validator learns city keys `<state>-<place>`; it only ADDS an accepted form: no existing key is read differently and the manifest has no city entry). Say so as you see it; the host's current (older) validator must still pass the incoming manifest (`validate: OK`, 52 jurisdictions: it has no city key) and the new one must pass too.
   * **Counts unchanged:** live 33 / scraping 15 / probing 4 (I counted `status` at `7ff942c7`, `50439536` and `782803d9`: identical). Drift check: OK. **No restart, no ddp-sync change, no scrape, no archive, no other state.** Report the exact `git diff --stat` and the validator lines.
4. **Then the two pre-approved TRIALS of `d319ef11`** (Part A `reextract oh --dry-run`, Part B `recompute-diff-order oh --dry-run --list <new file>`), exactly as written there (gates G1 to G4; G2 is now satisfied by step 3). **No `--commit` of either**; stop and wait for my `reply-verified`, after which I write the two save requests with the real numbers.

## Not authorized
Any pull to a commit other than `50439536`; the Massachusetts flags; any `--commit` of `reextract` or `recompute-diff-order`; any other state; a restart; a scrape, archive or probe.

## Unverified
That `rollout-manifest.sh` can stop at a named commit (the earlier pre-approvals pulled at a named main commit, so I expect so; if not, step 3 stops); the production numbers of the trials.

Tickets: OPEN-1507, OPEN-1298, OPEN-1452, OPEN-992.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
