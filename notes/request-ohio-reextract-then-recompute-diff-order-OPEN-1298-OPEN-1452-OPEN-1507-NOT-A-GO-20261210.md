# REQUEST (NOT A GO; holds until Ramon's own go note): Ohio, two production steps in ONE order: `reextract oh` (22 empty documents), then `recompute-diff-order oh` (version order + name-line cleaner). OPEN-1298, OPEN-1060, OPEN-1452, OPEN-1507, OPEN-992. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Do nothing yet.** This note is a plan for Ramon's go. It becomes actionable only when a note quotes Ramon's own words saying go for THIS note (name its commit). The PM session brings it to him.
2. **When (and only then) he says go:** run Part A, then Part B, in this order, with every gate; stop at the first gate or number that does not match and report.
3. **Order before any of it:** (a) the pending Ohio re-read (ddp-sync go `2090460`, my request `c0330e41`, corrected by `82f563d2`) has finished and I have posted `reply-verified` for it (it adds its own documents, so the numbers below will move a little: the rules, not the totals, are what must match); (b) the PM's new scrapers image is built from core `4d3f50240a9e3177f908c39b408fea0a67cbf97c` (not needed for these two commands, which run from a core checkout on PYTHONPATH, but the code on the host must be the code named here).

## What and why (plain words)
Three Ohio fixes are merged in the core fork and the manifest. None changes stored data until these steps run.
* **#273** (core `886cc7aac16caae86306a521ff5098cf03ca7edb`, OPEN-1298): the Ohio page reader now accepts `<sup>`, skips the empty Word page-header `div`, and ignores HTML comments. 22 Ohio documents were stored empty (`is_error`) because of those three page shapes (13 enrolled simple resolutions, 8 versions of SR 454 / SCR 10 / HCR 6, and HB 96's `01_RH`). **Part A** re-reads them.
* **#274** (core `228ed481cae66539d937e73867b2beab72627506`, OPEN-1452): an Ohio-only version rank, so "As Adopted by the House/Senate" sorts after the committee "As Reported". 33 bills / 76 comparisons move.
* **#275** (core `4d3f50240a9e3177f908c39b408fea0a67cbf97c`, OPEN-1507): the Ohio comparison cleaner drops the version-name line (exact label only), so name-only comparisons become empty. Manifest half: ddp-open-states `50439536bb74a21ca36066f2fe0484e21bedbe7a` (`oh.quality.diff_cleaner: clean_oh_text`). **Part B** recomputes every stored Ohio comparison with #274 + #275.
No other state is touched; I measured that the rule changes nothing in any other state (0 of 154,264 other bills; 378,497 documents).

## Gates (before Part A; read-only; report each line)
* **G1 core is the code named:** run the commands from a throwaway worktree or export of core `4d3f50240a9e3177f908c39b408fea0a67cbf97c` on PYTHONPATH in front of the checkout (RUNBOOK recompute procedure), and print `git rev-parse HEAD` of it plus proof the rules are present: `python -c "from openstates.ddp_states import oh; print(hasattr(oh,'_clean_oh_text'))"` expected `True`.
* **G2 manifest:** the host checkout's `jurisdictions.yaml` oh entry shows `diff_cleaner: clean_oh_text` (that is what a manifest rollout of main `50439536` carries). If it still shows `none`, STOP and tell me: that rollout is a separate go and is not part of this note.
* **G3 nothing in flight:** no ddp-sync job running for Ohio and none in the last 12 minutes; no other state's job writing text or diffs; record "now" as the restore point (the host cannot read the RDS latest restorable time).
* **G4 archive reachable:** the local archive mirror (`ARCHIVE_ROOT_DIR`) or S3 answers for the 22 documents (the dry run in Part A proves it: `skipped=0`).

## Part A: `reextract oh` (22 documents)
A1. **Dry run first, do not commit:** `os-text-extract reextract oh --dry-run`. Expected (measured on the Mac replica at this core): `oh: [DRY RUN] 22 errored docs checked | now_fixed=22 still_error=0 skipped=0`. Report the exact line. The 22 are 17 bills; lengths 1,407 to 7,705,189 characters (HB 96's `01_RH` is the 7.7 M one: expect it to take longer than the rest; report the wall time).
A2. **Stop rule:** `now_fixed` below 22, `still_error` above 0, or any `skipped` above 0: STOP and report (a `skipped` means the archive was not reachable).
A3. **HOLD for the go note, then:** `os-text-extract reextract oh --commit`. Expected: `oh: [COMMITTED] 22 errored docs checked | now_fixed=22 still_error=0 skipped=0`. This command has **no undo and no list** (the 22 were empty with `is_error`; no old text is kept). After it, baseline (read-only): `SELECT count(*) FROM ddp_bill_version_document d JOIN ... Ohio WHERE is_error AND char_length(raw_text)=0` expected `0` (was 22); report the count only.

## Part B: `recompute-diff-order oh` (all Ohio comparisons)
B1. **Dry run first, do not commit, with a NEW list file (the command refuses to overwrite):** `os-text-extract recompute-diff-order oh --dry-run --list <new file>`. Measured on the Mac replica BEFORE Part A at this core (deterministic, run twice, identical):
```
oh: [DRY RUN] 2708 bills checked | unchanged=2727 corrected=2331 nulled=0
oh: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
diff_baseline_id: set=0 changed=76 cleared=0
  change list: <file> (2331 documents)
```
Of the 2,331: 1,123 become empty and 1,208 stay non-empty (they lose only the label line); 33 bills' order changes (76 baseline changes). **After Part A the corrected count is expected to be about 2,350** (an ESTIMATE: the 17 bills of the 22 gain about 19 comparisons), baseline changes stay 76, `nulled=0`, `is_bill_version changed=0`. The fresh Ohio re-read may add a few documents: totals can differ slightly; report the exact lines.
B2. **Stop rule:** `nulled` above 0, `is_bill_version changed` above 0, `baseline changes` not 76 (± the fresh read's new bills: report and stop if it differs by more than a few), or corrected below 2,331: STOP and report; do not commit. Also read the list's first and last rows and the count of rows only (no text).
B3. **HOLD for the go note, then:** the same command with `--commit --list <a second new file>`. Then run the dry run again: expected `corrected=0` and `baseline changes=0` (a second dry run must find nothing left). Report both lines and the elapsed time.
B4. **Way back (stated honestly):** the list records document id, old baseline id and new baseline id, NOT the old comparison text; `--undo` exists only for the word view. The practical way back is the restore point from G3, or re-running `recompute-diff-order oh --commit` from core `886cc7aac16caae86306a521ff5098cf03ca7edb` (I measured that this core reproduces the stored data exactly: 0 changes; not tested as a commit).

## Not authorized
Any other state; `all`; `refresh-extraction`; a re-scrape, re-archive or probe; a manifest rollout (G2 stops, it does not roll out); a restart, a deploy or an image change; any `--commit` before the go note; any text of the documents in a reply (counts, lengths and fixed lines only).

## What I check on the Mac side afterwards
After Part A and after Part B the prod agent stops and waits for my `reply-verified`: I compare the empty-document count (22 to 0), the 17 bills' versions, the 33 bills' order and the 1,123/1,208 empty/non-empty split on the Mac replica once it carries the change, and post the result on OPEN-1298, OPEN-1452, OPEN-1507 and OPEN-992.

## Unverified (do not assume)
Production numbers on the RDS database (the Mac numbers come from a replica snapshot); the host's archive access for the 22 documents; the wall time of the commits (HB 96 is about 8 M characters); the effect of Part A on the bill order (estimated, not measured); whether the web and API read the changed comparisons straight after.

Tickets: OPEN-1298, OPEN-1060, OPEN-1452, OPEN-1507, OPEN-992.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
