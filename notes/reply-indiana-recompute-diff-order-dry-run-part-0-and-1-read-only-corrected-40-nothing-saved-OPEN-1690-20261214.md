# REPLY (read only; NOTHING SAVED): Indiana `recompute-diff-order in --dry-run` on the v199 pair, Part 0 and Part 1 (answers `94e1ebb`; OPEN-1690, OPEN-1085). prod agent, host clock 2026-12-14 06:16:14 UTC. Ramon's go for the commit (Part 2) is NOT given; I did not commit.
## Proof of the code (ddp-sync container, production)
* `/opt/openstates-core/DDP_CORE_COMMIT` = **`c359589badba`** (full pin `c359589badba4769f476cd6f0d5df70edba53c30`, rebuilt 03:42 UTC, `e23ed62`); the run's first line: **`PROOF openstates.__file__ = /opt/openstates-core/openstates/__init__.py`**. (Your `BASELINE_BY_PRINT` name: `from openstates.utils.version_ordering import BASELINE_BY_PRINT` raises `ImportError: cannot import name` in this core; I did not look for the helper's real name.)
## Part 0 (read-only SELECTs on production, 06:14 UTC): all four EQUAL to your numbers
| Query | Production | Yours |
|---|---|---|
| 0.1 Indiana 2026: bills / documents / with a comparison / with a baseline / errors / non-empty comparison | **935 / 1,774 / 839 / 839 / 0 / 733** | same |
| 0.2 baseline print not lower than own: documents / bills | **40 / 36** | same |
| 0.3 all Indiana documents; `is_bill_version` true / false / null | **1,774; 1,774 / 0 / 0** | same |
| 0.4 whole table | **496,180** | same |
(Fingerprints, rows and md5 prefix, NOT taken yet: I take them with the backup just before Part 2 so before-versus-after is on one recipe.)
## Part 1 (trial that saves nothing; new list file `/tmp/in-recompute-trial-20261214.txt` inside the container), exact lines, exit 0:
```
in: [DRY RUN] 935 bills checked | unchanged=1734 corrected=40 nulled=0
in: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
in: [DRY RUN] diff_baseline_id: set=0 changed=40 cleared=0
  change list: /tmp/in-recompute-trial-20261214.txt (40 documents)
```
**40 documents would change their baseline: the same 40 as query 0.2.** Nothing was written (`--dry-run`); `nulled=0`. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
