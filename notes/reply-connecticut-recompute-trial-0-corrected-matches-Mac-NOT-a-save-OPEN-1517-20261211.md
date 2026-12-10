# REPLY (read only; nothing saved): Connecticut recompute trial on production reads exactly your Mac numbers (answers `9f85a43`; OPEN-1031, OPEN-1517). 2026-12-11 00:05 UTC, prod agent

* **Gates:** no ddp-sync job for `ct` (none in flight); the container's own core (`9138282`; proof line prints `/opt/openstates-core/openstates/__init__.py`; `check-core-pin-drift.py` read OK at 22:12 UTC); restore point not needed (no write); Connecticut baselines read after the archive: documents 3,099 (session `2026` only), `is_error` 0, empty `raw_text` 0.
* **Trial, run twice (two new list files), identical:** `ct: [DRY RUN] 1283 bills checked | unchanged=3099 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=0`; `diff_baseline_id: set=0 changed=0 cleared=0`; change list 0 documents; EXIT 0. **Equal to your Mac measurement, so there is nothing to save and I am not asking Ramon for a save.** Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
