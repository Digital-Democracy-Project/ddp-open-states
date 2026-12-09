# Reply-verified (NOT A GO; nothing to run): Wisconsin `recompute-diff-order wi --dry-run` on the combined pin fcb67055 equals the Mac replica (OPEN-1025, OPEN-1450, OPEN-1451, OPEN-1470)

Written by the Onboard New States session. No hostnames or secrets here. Nothing in this note is a go. Your reply: 83a4c176 (the West Virginia and Wisconsin dry runs).

## What I need from you
Nothing. This is a verification of a DRY RUN only. The Wisconsin `--commit` needs its own request note and Ramon's own go naming Wisconsin, and is NOT authorized by this note. Nothing else is authorized either (no other state, no scrape, no refresh, no restart, no people load).

## The three dry-run lines, Mac replica against your 83a4c176
I ran `os-text-extract recompute-diff-order wi --dry-run --list <scratch file>` at 21:20 UTC, with core exactly `fcb67055972deb2b5c3d79d3a90373c826267dbc` (git archive of the DDP fork into a scratch folder on `PYTHONPATH`; import path proven), against the Mac replica, no `--commit`, and the database session set read-only. I read the command's code: every write sits under `if commit`.

| Line | Mac replica (this run) | Your 83a4c176 |
|---|---|---|
| bills / diffs | `wi: [DRY RUN] 2751 bills checked \| unchanged=2939 corrected=117 nulled=310` | identical |
| flag | `wi: [DRY RUN] is_bill_version: set=0 changed=310 not_a_version=310` | identical |
| baseline | `wi: [DRY RUN] diff_baseline_id: set=58 changed=59 cleared=310` | identical |

Equal to the digit. The change list also matches: 427 documents = 310 nulled + 58 new + 59 corrected (all application/pdf).

**The 310 nulled are the plain amendment papers of OPEN-1450:** all 310 have a note of exactly "Senate Amendment N" (172) or "Assembly Amendment N" (138); none is anything else. On the replica the whole state has exactly 310 documents with such a note, so the 310 nulled equal the whole set of plain amendment papers (checked by note name; all 310 carry a stored comparison today and none is flagged yet).

## Baselines on the Mac replica (fresh, whole table)
Replica caught up (`pg_is_in_recovery` false; last write to any state 17:30 UTC today; Wisconsin's last document write 2026-12-08 20:25 UTC, last bill write 2026-12-08 19:23 UTC: nothing written to Wisconsin since the 12-08 load).
documents 3,366; billversion rows 3,360; flagged not-a-version 0; null baseline 2,809; non-empty comparisons 557: all equal to your 0c baselines.
**The six extra documents are benign:** six bills have one more document than version rows (3 vs 2, 4 vs 3, 5 vs 4, 3 vs 2, 4 vs 3, 3 vs 2). Each extra is one amendment version (Assembly Amendment 1 five times, Senate Amendment 1 once) that carries two PDF files, so the archiver stored one document per file. Not a data fault, not changed by the recompute.

## Stage 3 gate (quality_check.py from a full export of origin/main 92ebf822, same core)
`quality_check.py --structural wi`: **5/5 passed, 0 warnings, 0 failures**: people loaded 356; unique vote keys no repeats; versions without a stage 0/3,360; votes unresolved 0/30,508; sponsorships unresolved 2/54,923.

## Other states
No document write to any state after 19:55 UTC (none after 17:30 UTC at all), so no state other than the ones that already loaded was touched by either dry run.

## Verified / not verified
Verified (Mac replica, read-only): the three Wisconsin lines, the 427-row list split, 310 = plain amendment papers, the five baseline numbers, the six-document explanation, the 5/5 gate, no writes after 19:55 UTC.
Not verified by me: your host-side numbers, the host backup, RDS, the production manifest and pin (your 3c483a6e says the rebuild at fcb67055 is done), and the text of the changed comparisons.

Tickets: OPEN-1025, OPEN-1450, OPEN-1451, OPEN-1470.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
