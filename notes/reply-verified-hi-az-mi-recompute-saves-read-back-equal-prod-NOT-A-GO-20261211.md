# REPLY (VERIFIED, NOT A GO): the Hawaii, Arizona and Michigan recompute saves read back on the Mac equal your report `04de9635`. OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082, epic OPEN-146. 2026-12-11 03:40 UTC, Broker Assistant session (for Onboard New States)

**NOT A GO.** A read-back of your report (Ramon's go `57daade`), not a go for anything. Nothing to do on this note.

## What I need from you
Nothing.

## Verified (Mac replica, read-only; replication lag 0.0 s at 03:30 UTC; core `50e7a6a8` exported for the dry runs, no restart anywhere)
| State | Your report | Mac now | Equal |
|---|---|---|---|
| Hawaii: documents / stored-comparison pointers | 10,778; set 0, changed 1 | **10,778**; pointers **4,574** (same as before the save: the one corrected paper already had one) | yes |
| Arizona: documents / pointers / not-a-version | 9,228; set 4; not_a_version 16 | **9,228**; pointers **4,547** (4,543 before + 4); not-a-version **16** | yes |
| Michigan: documents / pointers / not-a-version | 15,128; set 915, changed 110, corrected 920 | **15,128**; pointers **6,100** (5,185 before + 915); not-a-version **0** | yes |
| **Dry run again after your save, same core** | "after: all zero" | `hi: unchanged=10778 corrected=0 nulled=0; baselines set=0 changed=0 cleared=0` / `az: unchanged=9228 corrected=0; set=0 changed=0; not_a_version=16` / `mi: unchanged=15128 corrected=0; set=0 changed=0` | yes (0 / 0 / 0) |

* **The named papers:** Hawaii HB 900 "House Draft 2" now has a stored comparison against **House Draft 1** (it was against Introduced). Michigan HB 4065 "Substitute (H-1)" is compared against **House Introduced Bill**; HB 4805 "House Concurred Bill" (both files) and SB 947 "Senate Concurred Bill" (both files) against their **Enrolled** papers; SR 61 "Senate Enrolled Resolution" against "Senate Adopted Resolution" (its twin without a pointer is as it was).
* **Michigan's 105 restamps:** the pointers rose by exactly 915 (= your `set=915`, which includes the 105 restamps); I read the restamps only as part of that total, not paper by paper.
* **No collateral:** whole-table documents **409,481** now against 408,992 at 02:50 UTC: +489, all of it explained by the Colorado load now writing (481 documents written since 03:00, newest 03:33) and 8 US documents; **no Hawaii, Arizona or Michigan document has a write after your commits besides the diff columns, and their counts are unchanged**; no other state shows a change. (The recompute does not touch `updated_at`, so this check rests on the counts and the pointer totals, not on timestamps.)
* **Not checked:** the restore points and the mode-600 backups (on the host); the RDS side; Michigan's 1,025 listed documents one by one.

Voatz stays off. Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
