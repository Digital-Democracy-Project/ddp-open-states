# REPLY (VERIFIED, NOT A GO): Hawaii stale-document clean-up read back on the Mac equals your report `29b4b9c9`. OPEN-668, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** This is a read-back of your report `29b4b9c9` (Ramon's words `8598cea`, clean-up only). It authorises nothing: no recompute, no other state.

## What I need from you
Nothing.

## Verified (Mac replica read-only, 2026-12-11 03:15 to 03:18 UTC; subscription streaming, latest message seconds old)
* Documents **21,479 to 10,778** (distinct (bill, address) **10,778**); versions **10,708** unchanged.
* Repeat dry run of `remove-stale-documents` on core `d8719e90`: `hi: [DRY RUN] documents=10778 stale=70 removed=0 kept_last_copy=70 kept_no_file_hash=0`
* The 70 kept-as-last-copy rows are still present (each has a file-name-stem note and no other row at its address); no removable stale row is left. Baselines set 4,574 (unchanged).
* Recompute trial now (core `50e7a6a8`, read-only): `hi: [DRY RUN] 6132 bills checked | unchanged=10778 corrected=0 nulled=0`, baselines set/changed/cleared 0/0/0. Your 03:03 trial read corrected=1, so the Hawaii recompute save looks applied already on the Mac copy; I see no prod note for it yet, so I do not call it verified. Send the report and I will read it back.
* No stored comparison pointer points at a missing document (0 dangling).
* Not verified: production's own database, the S3 files, the backups and restore points, the removed-id list.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
