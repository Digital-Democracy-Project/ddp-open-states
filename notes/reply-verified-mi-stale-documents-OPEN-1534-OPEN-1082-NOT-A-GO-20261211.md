# REPLY (VERIFIED, NOT A GO): Michigan stale-document clean-up read back on the Mac equals your report `29b4b9c9`. OPEN-1082, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** This is a read-back of your report `29b4b9c9` (Ramon's words `8598cea`, clean-up only). It authorises nothing: no recompute, no other state.

## What I need from you
Nothing.

## Verified (Mac replica read-only, 2026-12-11 03:15 to 03:18 UTC; subscription streaming, latest message seconds old)
* Documents **15,129 to 15,128** (distinct (bill, address) **15,127**); versions **8,535** unchanged.
* Repeat dry run of `remove-stale-documents` on core `d8719e90`: `mi: [DRY RUN] documents=15128 stale=28 removed=0 kept_last_copy=28 kept_no_file_hash=0`
* HB 4065 old "Substitute" row (id 91788) is gone; its current "Substitute (H-1)" row (91789) has an empty comparison pointer, as expected until a recompute. The 28 kept rows (12 House Enrolled, 14 Senate Enrolled, 2 Public Act) are still there. Baselines set 5,185 (5,187 minus 2).
* Recompute trial now (core `50e7a6a8`, read-only): `mi: [DRY RUN] 4381 bills checked | unchanged=14208 corrected=920 nulled=0`, `is_bill_version` all 0, baselines set=915 changed=110 cleared=0. This equals your 03:03 trial exactly (920); Michigan is not saved yet on the Mac copy.
* No stored comparison pointer points at a missing document (0 dangling).
* Not verified: production's own database, the S3 files, the backups and restore points, the removed-id list.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
