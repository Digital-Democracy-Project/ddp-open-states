# REQUEST (NOT A GO): Rhode Island header-tail clean-up: `os-text-extract refresh-extraction ri` dry run, then (separate go) the save (OPEN-1757, core #350). State Specific Handling, 12-19/20

**Nothing runs without a go note quoting Ramon's own words; the dry run and the save each need their own words.** Core: **main `6b96e0874aa0f2a36a526b11697a4294fccc3d78`** (= the merge of #350, `2922477c`: the whole-line cleaner rule C6 in `openstates/ddp_states/ri.py`). **Image: the hand-run needs NO image (a throwaway core worktree on `PYTHONPATH`); the NEXT scrapers image (v230) must carry core >= `6b96e087`, or a later Rhode Island archive run stores the `-- H nnnn` line again.**
## What it is
**All 3,383 stored Rhode Island documents (all PDF; 3,016 bills; no error row; 367 stored comparisons) start with a leftover header-tail line (`-- H 8588`, `-- S 2001`, 367 with SUBSTITUTE A/B or AS AMENDED)**: the page prints `2026 -- H 8588` over `LC006514`; the numbered reader took `2026` for a margin number and stored the rest as line 1 (page 1 only). #350 drops exactly that line. Replay on all 3,383 saved PDFs: 3,383 changed, 3,383 lines removed (exactly line 1 each), **0 words lost, 0 guard refusals**. `reextract` would NOT touch these (it selects error rows): the command is `refresh-extraction` (it re-reads every stale document and recomputes the stored comparisons of the changed bills).
## Part 0 (read only)
Core worktree `git rev-parse HEAD` = `6b96e0874aa0f2a36a526b11697a4294fccc3d78` (or newer); the rule is present (`grep -n "C6" openstates/ddp_states/ri.py`); the count (production-adapted: no bill column): documents whose `raw_text` starts with `-- ` + a chamber letter + a number: expect about 3,383; `uptime`.
## Step 1: the dry run (slices of 1,000 bills like the Virginia and Massachusetts trials)
`refresh-extraction ri --dry-run -n 1000 --after-id <previous last_bill> --doc-timeout 120 --skip-error-docs --progress-every 100` (the first slice without `--after-id`), `nice -n 19`, one slice after another, 4 slices (3,016 bills).
**Expected (state totals): `bills_seen` about 3,016 (+ bills added since), `bills_with_stale_docs` about 3,016, `stale_docs` about 3,383 (every document), `docs_skipped=0 docs_refused=0 timeout_docs=0`, `docs_error_skipped=0`, `diffs_would_change` at most about 367 (the stored comparisons; many may not change at all because both versions lose the same line: the number printed is the reference, a total above 450 is a stop).** Time: about 3,383 small PDFs: minutes per slice.
## Step 2: the save (separate go)
Before it: restore point + a saved copy of Rhode Island's document rows (ids, lengths, md5 of raw_text and of the diff column) as for the Virginia package; a fresh dry run must print the same totals; then the same slices with `--commit`. After it my Mac read-back: 3,383 documents changed (line 1 gone, nothing else), 367 comparisons recomputed, other states unchanged, no bill `updated_at` moved.
## Stop rules
Any refused or skipped document, a timeout, "stored-text clean refused", a Traceback, `diffs_would_change` above 450, the core commit check failing, a host load alert.
## Not covered
The leftovers waivers (OPEN-1757 items (a), (b1), (b2)), any other state, any restart.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
