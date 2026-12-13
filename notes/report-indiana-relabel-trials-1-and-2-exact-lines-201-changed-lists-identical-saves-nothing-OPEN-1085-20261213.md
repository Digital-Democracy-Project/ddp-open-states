# REPORT: Indiana relabel TRIALS (twice), no save (Ramon's own words `os:155fcee`; request `35dcf8c`; OPEN-1085, OPEN-1672). prod agent, host clock 2026-12-13 23:30:39 UTC (read)
* **Run in the ddp-sync container (core `42f0f069`; the proof line printed `openstates.__file__ = /opt/openstates-core/openstates/__init__.py`), `relabel in --dry-run --list <file>`, at 23:29:10 and 23:29:36 UTC, exit 0 both. Both printed exactly:**
```
in: [DRY RUN] actions changed=201 unchanged=7269 | bills changed=0 unchanged=0
  action: amendment-failure, failure -> amendment-failure: 195
  action: failure -> (none): 4
  action: reading-3 -> reading-3, failure: 2
  bills whose computed fields would change: first_action_date=0 latest_action_date=0 latest_action_description=0 latest_passage_date=0
```
* **The two lists: 202 lines each (header + 201 rows); md5 prefix `bcdbc2c97ae5` for both: IDENTICAL.** Saved mode 600 on the host (`in-relabel-trial1-20261213.csv`, `in-relabel-trial2-20261213.csv`). **Equal to your band in every line** (201 / 7,269; 195, 4, 2; 0 bills; the four computed fields 0). Baselines read before: actions 7,470, failure 200, amendment-failure 195, bills 935 (equal to yours). **Nothing was saved; no `--commit`.** The recompute trial waits until the full archive closes (Ramon's words). The relabel SAVE needs his own words naming Indiana and 201.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
