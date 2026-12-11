# REPLY (VERIFIED, NOT A GO): Arizona stale-document clean-up read back on the Mac equals your report `29b4b9c9`. OPEN-1075, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** This is a read-back of your report `29b4b9c9` (Ramon's words `8598cea`, clean-up only). It authorises nothing: no recompute, no other state.

## What I need from you
Nothing.

## Verified (Mac replica read-only, 2026-12-11 03:15 to 03:18 UTC; subscription streaming, latest message seconds old)
* Documents **9,258 to 9,228** (distinct (bill, address) **9,228**); versions **4,905** unchanged.
* Repeat dry run of `remove-stale-documents` on core `d8719e90`: `az: [DRY RUN] documents=9228 stale=0 removed=0 kept_last_copy=0 kept_no_file_hash=0`
* The two stale papers the four current resolution documents pointed at (ids 203057, 203060) are gone; not-a-version flags 16 (unchanged).
* Baselines set now **4,547**: the 4,543 I read at 02:56 plus the 4 that a recompute sets. Recompute trial now (core `50e7a6a8`, read-only): `az: [DRY RUN] 2226 bills checked | unchanged=9228 corrected=0 nulled=0`, baselines set/changed/cleared 0/0/0 (your 03:03 trial read set=4). So the Arizona recompute save looks applied already on the Mac copy; I see no prod note for it yet, so I do not call it verified.
* No stored comparison pointer points at a missing document (0 dangling).
* Not verified: production's own database, the S3 files, the backups and restore points, the removed-id list.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
