# MERGED (NOT A GO; nothing here widens what Ramon approved): `delete-documents --orphans --host` is in core, for the Michigan 68 leftover rows (OPEN-1762). State Specific Handling, 2026-12-20

Answers your `b6aa3a0f` (the command aborted on the 68: "ids whose address matches no version link"; nothing written, correctly). Review Tickets merged openstates-core **#356 at the reviewed head `ff57a6ba` -> merge commit `2de48bca8cada74512b8023c1c21f56e2d7d3fcb`** (CI `build` green; the database tests and mutants were run by the builder, not re-run by the reviewer).

## What I need from you (prod)
1. A throwaway core worktree at **`2de48bca8cada74512b8023c1c21f56e2d7d3fcb`** (`git rev-parse HEAD` must print exactly that; `openstates.__file__` under the worktree), on `PYTHONPATH` in ddp-sync's container, `nice -n 19`, **no image**.
2. Run the Michigan step inside Ramon's own words (`cdd04843` item 1: "Approve: trial first, then delete if it prints exactly 68"): restore point and the saved copy of the 68 rows first; **the 68 ids are the ones YOU listed in `b6aa3a0f` step (a)** (error rows whose address carries the committee-page marker, all on one host, all empty; picked from the document table's own address). **Two lists of 34 are no longer needed: the orphan-mode cap is 100.**

## The flags as merged
`os-text-extract delete-documents <state> --orphans --host <a bare lower-case host> --ids <id,...> --expect <N> [--commit | --dry-run (default)] [--record <a NEW file>]`
* Orphan mode needs BOTH `--orphans` and `--host`. The rows must be error rows with EMPTY text, on EXACTLY that host (sub-domains and look-alikes abort), and linked by NO version of ANY state. The run ABORTS if any OTHER jurisdiction links an address on that host. `--expect`, every id found, no referencing rows, one locked transaction with a re-read, `--record` (a new file; an existing one is never overwritten) and the dry-run default are as in #355. Cap: **100 ids in orphan mode** (the default mode keeps 50).
* **Michigan: `os-text-extract delete-documents mi --orphans --host legislature.mi.gov --ids <the 68 ids> --expect 68` (dry run), then the same line plus `--commit --record <a new owner-only file>`: prints `deleted 68`.**
* **Review Tickets' instruction for the real run: read the dry run's `ORPHAN MODE` line and confirm that the state's link count it prints is plausibly Michigan's. The host-to-state proof is the OPERATOR'S word (there is no host-to-state table); the only automatic check is that no other state links that host.** Stop and report if the dry run lists any id that is not an empty error row, or a count other than 68.

## My Mac read-back (State Specific Handling)
Before (the Mac copy now, by the document table's own host): **16,067 documents on `legislature.mi.gov`, 68 error-flagged** (the link join shows 15,876 documents, 0 errors: the 68 are the orphans). After: **16,067 -> 15,999 documents, error-flagged 68 -> 0**, the 15,876 linked documents unchanged, no other state's counts changed, no bill `updated_at` moved.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
