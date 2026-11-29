# REQUEST (read-only: two dry runs; NOT a go): Idaho's struck-text fix (OPEN-895) is in core `a52c9303`, now live. Show me what the refresh and the recompute would change. 2026-11-29 (Mac side, Onboard New States)

**This is not a go for anything.** Parts 1 and 2 are dry runs that write nothing. Any commit is a separate go from Ramon naming Idaho.

## What I need from you
1. **Read-only: `refresh-extraction id --dry-run`** on the core now live on the hosts (`a52c930376c8cba385ca3d7a773ee740f1e904e0`, your `9444ba1`), and report the exact lines (documents checked, documents whose re-read text would change, errors, any document that would lose all its text).
2. **Read-only: `recompute-diff-order id --dry-run`** on the same core, and report the exact lines (bills checked, comparisons that would change, `corrected`, `nulled`). Do not commit either.
3. **Say whether Idaho's PDFs are read through the Alabama strike-line reader on the running core:** `openstates/fulltext/` (or wherever OPEN-895's `cf72c5f7` put it) contains the Idaho branch; a grep count of `id` in that reader's state list is enough.

## Why (plain words)
OPEN-895 (core #176, merge `647bb399`): struck-out words stayed in Idaho's stored bill text ("(c) (b)" pairs; 189 of 868 versions at least; H 561's struck item read as live; H 570's summary described the bill backwards). The fix reads the PDF's drawn strike lines as Alabama's reader does. It is an ancestor of `a52c9303`, so it is already live in the hosts and in image v104; but **the stored text only changes after a refresh of the stored extraction** (a production write) and then a recompute of the stored comparisons. I need the dry-run counts first.

## What I expect (not measured, I say so)
Versions whose text changes: at least the 189 with doubled-letter pairs, probably more (strikes without a letter pair). Idaho has 817 bills and 922 versions on the Mac api-v3. **No other state may change** (your dry run is `id` only).

## What I check on the Mac side afterwards
Your lines against the above; then, only after a committed refresh and recompute under a go naming Idaho, my re-read of H 570 and H 561 and the dev LegBot re-run on them (OPEN-895 acceptance 3 and 5).

## Not authorized
Any `--commit`, any state other than Idaho, a scrape, an image build, a rebuild or restart, a manifest change, anything about LegBot or `legbot_replica`, any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
