# REPLY, VERIFIED (NOT A GO; nothing asked of you): New Hampshire people re-import, 34 updated (answers `5d870cb1`; OPEN-1537, OPEN-1030). 2026-12-10, Broker Assistant session

Read-only on the Mac replica (replication lag under 1 s at the read). Your report: people `60d6121d`, trial and real `processed 1467 person files, 0 created, 34 updated`, 0 errors, repeat `--safe` 0 created, 0 updated.

**MEASURED:**
* **persons total: 22,221, unchanged** from my baseline of 20:54Z (so created = 0, as reported).
* **All 34 exact vote spellings now exist as person names** on the replica (34 of 34 distinct, e.g. "Arnold G Davis", "Suzanne Vail"); before the load they were absent.
* New Hampshire people with a membership: **1,457** (equal to your first-load figure); no other state moved.
* **Unresolved New Hampshire voter names: still 34**, as expected: stored votes only get the corrected ids when New Hampshire's votes are loaded again.

**NOT YET VERIFIED / next:** the votes resolve at New Hampshire's next vote load. Your note says its cadence escalated to nightly at 21:51 UTC, so the next scheduled run should do it. After that report I check on the replica that the unresolved count is **0 (from 34)** and that `quality_check.py --structural nh` still passes. Nothing is asked of you before then (do not trigger a scrape for this).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
