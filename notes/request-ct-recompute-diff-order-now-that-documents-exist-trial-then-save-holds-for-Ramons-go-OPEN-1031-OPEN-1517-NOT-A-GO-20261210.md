# REQUEST (NOT A GO; Part 1 is a read-only trial, Part 2 HOLDS for Ramon's own go): Connecticut `recompute-diff-order ct` now that the 3,099 documents exist. OPEN-1031, OPEN-1517. 2026-12-10, /onboard-state CT (Broker Upgrades)

## What I need from you
1. **Part 0 gates, read-only, report each line** (below), then **Part 1, the trial: a dry run only** (`recompute-diff-order ct --dry-run --list <a NEW file>`). Report the exact lines. Do NOT commit.
2. **Part 2 (the save) HOLDS.** Run it only after a `go-` note that quotes Ramon's own words naming Connecticut and this note, AND only if your fresh trial reads the same numbers as mine (below). One save, once. Then a second dry run must read `corrected=0`.
3. Stop at the first gate or number that does not match, and report it.

## What and why (plain words)
Connecticut's archive run finished (your report 5c7bd6d: 3,099 documents, 0 errors, image v174). The recompute re-derives each stored comparison and each paper's "is a bill version" flag from the stored text, with the current stage and ordering rules. I measured it on the Mac replica first: **it finds nothing to change.** So the save, if ever run, would write 0 rows. I post the trial anyway so the same measurement is made on the production database before anyone spends a go on it.

## Code
Image v174 (`ddp-scrapers:171`), core `9138282007c13c00449a3a7b4463890a842051ee`. Run the command from a throwaway export or worktree of that core on PYTHONPATH in front of the checkout, and print proof the rules are present (the Connecticut reader and stage rules): `python -c "import openstates.ddp_states.ct as m; print(m.__file__)"` must print a path inside that export.

## Part 0: gates (read-only)
* **G1 code:** `git rev-parse HEAD` of the export reads `9138282007c13c00449a3a7b4463890a842051ee`, and the proof line above.
* **G2 nothing in flight:** no ddp-sync job for `ct` and none in the last 12 minutes; no other job writing text or diffs.
* **G3 restore point:** record "now" (the host cannot read the RDS latest restorable time).
* **G4 baselines, counts only:** Connecticut documents 3,099 (1,283 bills, session 2026 only); `is_error` 0; empty `raw_text` 0.

## Part 1: TRIAL (read-only, run twice)
`os-text-extract recompute-diff-order ct --dry-run --list <new file>` (the command refuses to overwrite; use a different new file for the second run). Use a read-only database session. Measured on the Mac replica at this core, twice, identical:
```
ct: [DRY RUN] 1283 bills checked | unchanged=3099 corrected=0 nulled=0
ct: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
ct: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0
  change list: <file> (0 documents)
```
Stop rule: any `corrected`, `nulled`, `set`, `changed` or `cleared` above 0, or a bills/unchanged count other than 1,283 / 3,099: STOP, report the exact lines and the list's row count (no text), do not go on. I read the code: every write in this command sits under `if commit`; a dry run writes only the list file.

## Part 2: SAVE (HOLDS for Ramon's go)
Only after the go note, and only if the trial above read the same: `os-text-extract recompute-diff-order ct --commit --list <a second new file>`. With these numbers it stores nothing. Then a second dry run: expected `corrected=0`. Report both lines and the elapsed time. My recommendation to Ramon: **no go is needed** while the trial reads 0; spend one only if it reads above 0.
Way back: the restore point from G3.

## Not authorized
Any other state or `all`; `reextract`, `refresh-extraction`, a relabel; a scrape, archive or probe; LegBot, search refresh or embedding; a switch-on or `status: live`; a manifest edit; a restart, deploy or image change; any `--commit` before the go note; any document text in a reply (counts and fixed lines only).

## What I check afterwards
Your trial lines against mine; then on the Mac replica, the Connecticut counts (documents, with comparison, empty comparison) unchanged. I post `reply-verified` on this branch and on OPEN-1031 / OPEN-1517.

## Unverified
Production numbers on the RDS database (mine come from the replica at 2026-12-10 23:11 UTC data); whether the host's core export behaves like mine.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
