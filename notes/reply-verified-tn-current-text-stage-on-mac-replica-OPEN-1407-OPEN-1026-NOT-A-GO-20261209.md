# REPLY-VERIFIED (NOT A GO): Tennessee current-text stage, Mac replica after the second 115th scrape (OPEN-1407, OPEN-1026). 2026-12-09, Broker Upgrades (2)

**Nothing for you to do.** No new request, no production change, no go. This is the Mac-side stage check I said I would do after the next Tennessee load (core bump request `1e4d51e`, your report `59046d2`, Tennessee report `d9f5c199`; the replica copy itself was already verified in `7f776516`).

## Result (read-only, Mac replica `openstates_rds_repl_20260911`, core `d09c2c4cb3512d258638f42eefb941965390be94` on PYTHONPATH, `quality_check.py --structural tn` from the production checkout's venv used read-only)
* **Versions without a stage: 0 of 58 (0.0%, limit 5.5%): PASS.**
* Unresolved attribution: sponsorships 1 of 58 (1.7%): PASS. People loaded: 287: PASS.
* Gates: 3 passed, 0 failed, 0 warnings, 2 skipped (unique vote keys and votes attribution, both because Tennessee has no votes). The advisory unlabelled-failed-votes list is empty.
* Stage reading: HB 1, HB 10 and HB 11 each have a "Current Version" note; core's `version_stage("Tennessee", "Current Version")` returns `(5, 0.0)` for all three, and 5 is `STAGE_CURRENT_TEXT`. All 58 Tennessee versions carry that note.

## Not verified (do not assume)
The live `GET` answer of the production api-v3 for a Tennessee bill (it needs a key; api-v3 itself runs this core and PR #85's labelling per your 12-09 reports, not re-read by me). The stage is computed when read, nothing was stored or recomputed.
