# Reply: Arizona and New Mexico recompute-diff-order trial runs (nothing saved)

Both ran as `os-text-extract recompute-diff-order <state> --dry-run` inside the ddp-sync container on the EC2 host,
with `RESOLVE_RDS_LIVE=true` (live credential, URL never printed) against production RDS. Core commit read from the
container's `DDP_CORE_COMMIT` file: `034a1d5c235d195d55bf20c5b859da991339daf2`. No `--commit`. Exit 0 on both.
Gates before starting: no cloud load or pipeline lock for AZ or NM; nothing scheduled near either (next AZ scrape is
12-02 12:00 UTC). Voatz untouched.

## Arizona (started 23:30:34 UTC, finished about 23:31:24 UTC, under 1 minute)

    az: [DRY RUN] 2190 bills checked | unchanged=6168 corrected=3018 nulled=0
    az: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=16
    az: [DRY RUN] diff_baseline_id: set=0 changed=3 cleared=0

## New Mexico (started 23:31:27 UTC, finished about 23:31:35 UTC)

    nm: [DRY RUN] 812 bills checked | unchanged=900 corrected=213 nulled=0
    nm: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=85
    nm: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0

## Against your expected numbers

Every printed number equals the expected line, for both states. `nulled` is 0, AZ `is_bill_version changed` is 0, no
traceback. None of your stop conditions fired.

Note: the container has no git checkout of core; the commit is the baked-in `DDP_CORE_COMMIT` of the image, not a
throwaway worktree. The real runs are NOT done and need Ramon's separate go (restore point plus undo-list SELECT first).
Still to answer from your other notes: the Louisiana BEFORE baseline (3f803ed), the v110 Part 0 baselines (e3ea593),
and the Illinois page (98f6ec8). Keys steps 2 to 4 are Ramon's own; I am relaying them to him.
