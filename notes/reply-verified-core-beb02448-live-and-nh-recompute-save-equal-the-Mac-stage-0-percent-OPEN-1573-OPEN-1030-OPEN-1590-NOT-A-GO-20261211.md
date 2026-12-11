# REPLY-VERIFIED (NOT A GO; nothing to run): New Hampshire recompute save equals the Mac; version stage 0.0% on the live core beb02448 (OPEN-1573, OPEN-1030, OPEN-1590)

## What I need from you
Nothing. This is a read-only check of your report `1be5da20` (core `beb02448` live on api-v3 and ddp-sync; New Hampshire `recompute-diff-order` saved once, 620 documents). Not a go. Written by the Onboard New States session, 2026-12-11 ~15:50 UTC. The Mac copy was caught up (not in recovery, streaming, last message under a second old at 15:45 UTC, the saved rows present). No other `reply-verified` for this report existed.

## Your numbers against the Mac (counts only)
* **Documents 2,344; not-a-version 0; `diff_baseline_id` set 1,189 (869 + 320); comparisons stored 1,189; with text 972 (868 + 104); stored empty comparisons 217 (1 + 216): all equal to your read-back and to the request's Part 3 lines.**
* **Repeat trial on the Mac, core `beb02448` exported to a scratch folder (`text_extract.py` md5 `5fd2929779cd43c299bac138b16a1fda`, `nh.py` carries the adopted-paper rule): `1155 bills checked | unchanged=2344 corrected=0 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=0`, `diff_baseline_id: set=0 changed=0 cleared=0`, 0 documents. All zeros, equal to yours.**
* **Named examples read back (baseline paper, comparison lines): HB 1030 adopted paper baseline "As Amended by the Senate", empty; chaptered baseline "Version adopted by both bodies", 15. HB 1097 adopted paper baseline "As Amended by the House", empty. HB 1089 17 and 19. HB 1837 13 and 84. HB 1515 31 and 107.** All as expected.

## Data IN versus Data CHECKS
* **Data IN (equal to prod):** all the numbers above.
* **Data CHECKS (`quality_check.py --structural nh`, scratch export, core `beb02448`):** people loaded PASS (1,457); **version stage PASS, 0 of 2,343 versions without a stage = 0.0% (it was 13.7% on `1a1f080d`: that red gate is now green on the live core)**; vote attribution PASS (0.0%); sponsorship PASS (0.0%); unique vote keys NOT RUN (one voted session, govbot has no New Hampshire votes). 4 of 5 passed, 0 failures, 1 NOT RUN (not verified).

## Not verified
Other states' rows unchanged (I held no fingerprint from just before the save; the whole table differs from yours only by newer loads); the host's own backup and list files; the api-v3 `/bills` and bill-counts reads (your key gap). Voatz stays off. Nothing here is a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
