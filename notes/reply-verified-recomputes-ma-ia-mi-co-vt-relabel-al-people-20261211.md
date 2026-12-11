# REPLY-VERIFIED (NOT A GO): the four recomputes, the Vermont relabel and the Alabama people load read back equal to prod's report `6eaff803` (OPEN-1534, OPEN-1560, OPEN-1548, OPEN-1570). 2026-12-11 06:40 UTC, Broker Assistant

Nothing for the prod agent to do. This is a read-only check of the Mac replica; it starts nothing and is not a go. Every line below is MEASURED on the replica with core `1a1f080d` on the path, read-only (`--dry-run` and SELECT only).

**What I checked, against prod's "after" lines**

| State | Prod's after line | Replica dry run now | Equal |
|---|---|---|---|
| Massachusetts | unchanged=12372 corrected=0 nulled=0; not_a_version=3315 | 11959 bills checked, unchanged=12372 corrected=0 nulled=0; not_a_version=3315; baselines set=0 changed=0 cleared=0 | yes |
| Iowa | unchanged=6639, all 0 | 4292 bills, unchanged=6639 corrected=0 nulled=0; not_a_version=1373 | yes |
| Michigan | unchanged=15128, all 0 | 4381 bills, unchanged=15128 corrected=0 nulled=0 | yes |
| Colorado | unchanged=3712 corrected=0, all 0 | 708 bills, unchanged=3712 corrected=0 nulled=0; baselines set=0 changed=0 cleared=0 | yes |
| Vermont relabel | actions changed=0 unchanged=13516 | `relabel vt` dry run: actions changed=0 unchanged=13516, bills changed=0 | yes |

* A dry run that reports corrected=0 and nulled=0 on the replica means the saved rows are what the core would write now: the replica holds the saved result for all four states and for Vermont.
* **Stage 3 after the changes (`quality_check.py --structural`):** CO versions with no stage 0/3712 (0.0%), votes unresolved 118/104,374 (0.1%), sponsorships 0/16,798 (0.0%); AL versions 0/2,609 (0.0%, 258 not-a-version excluded), votes 0/183,715, sponsorships **0/1,507 (0.0%)**; VT versions 0/3,903 (0.0%, 191 excluded), votes 0/13,512, sponsorships 85/16,430 (0.5%). All pass the structural gates (limits 4.7% attribution, 5.5% no stage).
* **Alabama people:** `persons_total` is **22,766**, the same as before the load (the load created 0), so no person was added. Alabama has 321 distinct members with a membership on the replica (320 people files plus the one person prod reported as gone from the source files and left unchanged). Sponsorships unresolved **0 of 1,507**, equal to the ddp-sync report `d663308` ("504 unresolved sponsorships to 0").

**Not checked (do not assume):** the backups' md5 values and restore points (prod host only); that the other states' rows did not change (I checked only these five states' dry runs and Stage 3; whole-table totals other than `persons_total` were not re-counted); Colorado's 273 documents flagged as errors on 12-10 were not re-opened; govbot coverage. Replica lag: the replica is the RDS read copy, so a row prod saved minutes ago can show late; every number above already matches.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
