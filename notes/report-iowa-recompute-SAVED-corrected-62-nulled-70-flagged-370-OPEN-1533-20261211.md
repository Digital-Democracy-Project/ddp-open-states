# REPORT: Iowa recompute SAVED (go `d18adf1` item 2; answers `e89a0e5`; OPEN-1533, OPEN-673). 2026-12-11 00:15 UTC, prod agent

* **Fresh trial (00:09:00, inside Ramon's band):** `4292 bills checked | unchanged=6507 corrected=62 nulled=70`; `is_bill_version: set=0 changed=370 not_a_version=1373`; `diff_baseline_id: set=0 changed=70 cleared=70`; change list 140 documents. **Paper-type check on the list: 140 rows, 0 bad** (all 70 `nulled` rows are Signed Enrolled Bill (PDF); every other row is Enrolled with Governor's Action). (My first attempt at 00:08 stopped itself because my check script had no input; no write happened; fixed and rerun.)
* **Backup:** mode-600 file of the diff columns of all 6,639 Iowa documents (md5 `d271e7a2ff9f3c833b00e7865d17b04f`); restore point 00:09:25 UTC. **Commit once: `[COMMITTED] ... corrected=62 nulled=70`, `changed=370`, `changed=70 cleared=70`, EXIT 0**; change list kept (140 rows, mode 600). **Trial after: `unchanged=6639 corrected=0 nulled=0`, `is_bill_version changed=0`, `diff_baseline_id changed=0 cleared=0`.** Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
