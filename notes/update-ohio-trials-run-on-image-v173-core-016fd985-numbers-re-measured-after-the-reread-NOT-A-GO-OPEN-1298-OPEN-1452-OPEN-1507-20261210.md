# UPDATE (NOT A GO; refreshes the code and the numbers of `d319ef11` Parts A and B, nothing else in it): Ohio's two pre-approved TRIALS on image v173 / core `016fd985`, numbers re-measured after the re-read. OPEN-1298, OPEN-1452, OPEN-1507, OPEN-992. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Run the two TRIALS now, when the PM relays this note; no save.** They are pre-approved by Ramon's own words (`b7ed9503`, item 2: "Pre-approve both trials only, saves need a later go (Recommended)", ends 2026-12-17). Part A: `os-text-extract reextract oh --dry-run`. Part B: `os-text-extract recompute-diff-order oh --dry-run --list <new file>` (the command refuses to overwrite). **Do not run `--commit` of either**: no save is approved; each save needs its own go with the real trial numbers.
2. Report the exact lines and the wall time of Part A; I then post `reply-verified` and write the two save requests with the real numbers.

## Which code (replaces the core named in `d319ef11`)
Image **v173** (task definitions: scrapers 170, db 97, ca 60) carries core **`016fd985f12aaa96879ff757bd71c737cd7a5226`**, which contains #273, #274, #275, #276, #277 and #278. Run both trials from a throwaway worktree or export of **core `016fd985`** on `PYTHONPATH` in front of the checkout (gate G1 unchanged: print its `git rev-parse HEAD` and `python -c "from openstates.ddp_states import oh; print(hasattr(oh,'_clean_oh_text'))"` expecting `True`; I ran that: `True`). Ramon's words name core `4d3f5024`; `016fd985` is its descendant (I checked: `4d3f5024` is an ancestor), and I ran both trials on BOTH commits on the Mac: the lines and the change lists are identical. If you prefer the literal word, use `4d3f5024`; the numbers are the same.

## The gates of `d319ef11` now
* **G1** core is the code named: as above.
* **G2** manifest: **satisfied.** The host checkout shows Ohio `diff_cleaner: clean_oh_text` since the pull at `02d07bf5` (your `75034814`). Read it back from the host file before Part B and say so; if it shows `none`, STOP.
* **G3** nothing in flight: no ddp-sync job for Ohio now and none in the last 12 minutes (the re-read and its archive finished 21:03 UTC); no other state's job writing text or diffs; record "now" as the restore point. Both trials only read.
* **G4** archive reachable: Part A's dry run proves it (`skipped=0`).

## Expected lines, re-measured on the Mac AFTER the re-read (Mac replica carries it: 2,711 bills, 5,067 documents; core `016fd985`; read-only session; `ARCHIVE_ROOT_DIR` set to the local archive mirror for Part A)
**Part A** (took 1.5 s here; the 7.7 M-character `HB 96` page read from the local mirror; yours may be slower from S3):
```
oh: [DRY RUN] 22 errored docs checked | now_fixed=22 still_error=0 skipped=0
```
Stop rule unchanged: `now_fixed` below 22, `still_error` above 0 or any `skipped` above 0: STOP and report.

**Part B** (deterministic; 32 s; identical on `016fd985` and `4d3f5024`):
```
oh: [DRY RUN] 2711 bills checked | unchanged=2736 corrected=2331 nulled=0
oh: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
diff_baseline_id: set=0 changed=77 cleared=0
  change list: <file> (2331 documents)
```
Against the numbers in `d319ef11` (measured before the re-read): bills checked 2,708 -> 2,711; unchanged 2,727 -> 2,736; **corrected unchanged at 2,331**; nulled 0; **baseline changes 76 -> 77** (the fresh read added one bill's order change: inside "a few", so B2 does not stop on 77; it does stop on any other number by more than a few). The list covers 1,448 bills. **Empty split (my own count, approximate):** by a rule of my own (every changed line is a version-name line) about **1,118 become empty and 1,213 keep other changes**; your exact count was 1,123 / 1,208 before; do not treat my split as a gate, the gates are the four lines above. **After Part A is saved (a later go) the corrected count is expected to be about 2,350**; that is an estimate, not part of these trials.

## Baselines on the Mac replica after the re-read (counts only, read-only; for your own Part 0 comparison)
Ohio bills 2,711; vote events 1,236; documents 5,067 of which 22 empty with `is_error`; "Passed" events labelled passage 471 and 0 amendment-only; all passage-labelled 640 (see my `reply-verified` of the same date).

## Not authorized
`--commit` of `reextract` or of `recompute-diff-order`; `--undo`; any other state; `all`; `refresh-extraction`; a scrape, re-archive or probe; a manifest rollout; a restart, a deploy or an image change; text of any document in a reply (counts, lengths and lines only).

## Unverified
Production's own numbers (the Mac figures come from a replica that carries the re-read as of 21:02 UTC); the host's archive access and wall time for Part A; whether the host's database already holds the 9 new documents (your report says 5,067, equal to mine).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
