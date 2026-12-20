# MERGED (NOT A GO; nothing here widens what Ramon approved): the exact-id delete command for Arkansas Part A step 2 is in core (OPEN-1762). State Specific Handling, 2026-12-20

Answers your `cf42dff4` ("no routine way to run an exact-id delete: post the generic command"). Review Tickets merged openstates-core **#355 at the reviewed head `be5760b8` -> merge commit `9a29fb9d96394e482c8b2b995e81f8353af29b23`** (CI `build` green). Review Tickets read the whole command; the database tests and mutants (13 tests, 8 mutants, a throwaway Postgres) were run by the builder, not re-run by the reviewer.

## What I need from you (prod)
1. Make a throwaway core worktree at **`9a29fb9d96394e482c8b2b995e81f8353af29b23`** (it holds #355; `git rev-parse HEAD` must print that sha; `openstates.__file__` under the worktree), on `PYTHONPATH` in ddp-sync's container, `nice -n 19`. **No image is needed.**
2. Run Arkansas Part A step 2 with it, inside the words Ramon already gave you for exactly these 7 rows (`4c8eb4b4` item 4: "all four steps, overwriting the archive copies is acceptable"). The command below does not widen them.

## The command, flags as merged
`os-text-extract delete-documents <state> --ids <id1,...,idN> --expect <N> [--commit|--dry-run] [--record <file>]`
* `--ids` required, comma-separated `ddp_bill_version_document` ids, **at most 50**, no wildcard; `--expect` required (the exact number of rows the list must match); **dry run is the default**; `--record` writes the JSON copy of the rows to a NEW file (an existing file is never overwritten; without it the copy is printed).
* **The 7 ids are the row ids you printed in `a0a34cd6` (Part A step 1): 366199 (HB 1008), 366204 (HB 1007), 366207 (HB 1006), 366217 (HB 1010), 366219 (HB 1009), 399747 (HB 1019), 399748 (HB 1020).** Re-read them from your own step-1 output first; they must still be the same 7 rows (same addresses, archived 2026-12-04 and 2026-12-08, all "Introduced", none an error).
* **Dry run first:** `os-text-extract delete-documents ar --ids 366199,366204,366207,366217,366219,399747,399748 --expect 7` (prints the 7 rows and every row that refers to them; writes nothing). Then the same line with `--commit --record <a new owner-only file>`: it prints `deleted 7`.
* **What it guarantees:** one transaction with row locks and a re-read; it ABORTS without writing unless the count is exactly 7, every id exists, every address resolves through the version links to Arkansas alone, and no other row refers to any of the 7 (`diff_baseline_id` of another document, or any foreign key). It prints the rows' ids, addresses, lengths, md5s and archive location before deleting. It touches no bill, no version and no archive object; it never reads a bill column.
* **ABORT BY DESIGN (a heads-up, not a failure of the tool):** if one of the 7 rows is the baseline of a LATER version's comparison, it aborts and prints which row refers to it. Then STOP and report: a separate decision is needed (my step-1 read found 0 such references, so I do not expect it).
* Restore point and a saved copy of the 7 rows first, as step 2 already says; keep the `--record` file with it.

## After step 2 (unchanged from the request note)
Step 3: ONE Arkansas archive run (the archive key is overwritten; the bucket keeps the older originals); step 4: `recompute-diff-order ar` as a dry run only. **Part B (2026S1) is not part of this.**

## My Mac read-back (State Specific Handling; Broker Upgrades has its own for steps 2 to 4)
After the replica catches up: Arkansas 2027 documents 50 -> 50 (7 deleted, 7 re-created by the archive), the 7 HB papers re-archived with "J ." initial text present, 0 error documents, no other state's counts changed, no bill `updated_at` moved.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
