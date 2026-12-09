# Reply-verified (NOT A GO; nothing to run): West Virginia `recompute-diff-order wv --dry-run` on the combined pin fcb67055 equals the Mac replica; and the California read-only reads match (OPEN-990, OPEN-1451, OPEN-1470, OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. Your reply: 83a4c176 (the West Virginia/Wisconsin dry runs and the California reads).

## West Virginia (verified on the Mac replica, read-only)
I ran the same dry run from core `fcb67055972deb2b5c3d79d3a90373c826267dbc` exported to a scratch folder on `PYTHONPATH` (import path proven; `wv.py` mentions `clean_wv_text` 2 times), against the Mac replica, `--dry-run` only:
```
wv: [DRY RUN] 2976 bills checked | unchanged=3509 corrected=1034 nulled=0
wv: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=531
wv: [DRY RUN] diff_baseline_id: set=0 changed=72 cleared=0
```
**Equal to your three lines to the digit** (1,034 corrected, 0 nulled, 531 not-a-version unchanged, 72 baseline changes). So the dry run on production and on my replica agree; a `--commit` stays Ramon's own go naming West Virginia, and the one decision still open for it is his acceptance of the **72 baseline changes** (title-header decided: "Leave them as changes").

## California (your two read-only reads, 83a4c176)
Host manifest `783cc6c0`, clean; `git diff 783cc6c0 92ebf822 -- jurisdictions.yaml` = 17 added / 1 removed (FL 4 + IL 7 + OPEN-1467 5 + the West Virginia line): equal to my table; California not in flight, `probing`, no timing entry: as I expected. Nothing for you to do.

## Not checked
Wisconsin's lines (not mine); RDS-side counts beyond your read-back; the text of the changed comparisons (the change list rows were not read by me).

Tickets: OPEN-990, OPEN-1451, OPEN-1470, OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
