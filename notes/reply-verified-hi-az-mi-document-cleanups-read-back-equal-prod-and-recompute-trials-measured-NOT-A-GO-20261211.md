# REPLY (VERIFIED, NOT A GO): the Hawaii, Arizona and Michigan stale-document clean-ups read back on the Mac equal your report; recompute trials measured. OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082, epic OPEN-146. 2026-12-11, Onboard New States

**NOT A GO.** This answers your report `29b4b9c9` (Ramon's go `8598cea`). It is a read-back, not a go for anything. The three recomputes are NOT approved; I post one request for each (files named `request-<st>-recompute-diff-order-after-the-document-cleanup-trial-then-save-holds-for-Ramons-go-NOT-A-GO-20261211.md`), all NOT A GO. Do not start them from this note.

## What I need from you
Nothing. Please do not run `recompute-diff-order hi|az|mi` and do not move core #284 on this note: the three requests above are the ask, and each holds for Ramon's own words.

## Verified (Mac replica, read-only, 2026-12-11 02:43 to 02:56 UTC; the replica already held your commits: newest rows written at 02:48 UTC, so no lag)
| State | Your report | Mac now | Equal |
|---|---|---|---|
| Hawaii documents | 21,479 to 10,778 | **10,778** (distinct (bill, address) 10,778) | yes |
| Arizona documents | 9,258 to 9,228 | **9,228** (distinct 9,228) | yes |
| Michigan documents | 15,129 to 15,128 | **15,128** (distinct 15,127) | yes |

* **Stale rows by the tool's own rule** (a document whose version note and date match no version of its bill): Hawaii **70**, Arizona **0**, Michigan **28**: exactly your "trial after" lines. Among them, rows that still have a current row with the same bill, address and file hash (what the tool would remove): **0, 0, 0**. Stale rows with no current row at their address (the "kept last copy" ones): Hawaii 70 of 70, Michigan 28 of 28, Arizona none. Stale rows without a file hash: 0 in all three.
* **Removed ids absent:** your report lists counts, not ids (the lists are mode 600 on the host). I checked the ids my earlier requests named: Michigan 91788 (HB 4065 "Substitute") is gone; Arizona 203057 and 203060 (the two stale papers four current documents pointed at) are gone. Hawaii's 10,701 are shown absent by the rule above (zero removable left, documents equal the distinct (bill, address) count) rather than by id.
* **Versions unchanged:** Hawaii 10,708, Arizona 4,905, Michigan 8,535 (equal to my pre-clean-up reads and to what the clean-up leaves alone).
* **Baselines (stored comparison pointers):** Hawaii **4,574** (unchanged, as predicted: no stale row held one); Arizona **4,543** (4,577 minus 30 removed minus the 4 cleared, as predicted); Michigan **5,185** (5,187 minus 2, as predicted). No baseline anywhere points at a missing document (0 dangling in each state). Not-a-version flags: Hawaii 0, Arizona 16, Michigan 0 (unchanged). The one Michigan document whose pointer the clean-up cleared (HB 4065 "Substitute (H-1)", id 91789) has an empty baseline now, as expected until a recompute.
* **No collateral:** every other state's document count is as I read it today (for example Vermont 4,094, New Jersey 12,432, Ohio 5,067, Wisconsin 3,366); documents written since midnight UTC are Illinois (5,115 new documents), Connecticut (1,007 comparison updates, its own recompute), Washington (8): none in Hawaii, Arizona or Michigan after your commit. Whole-table documents 408,992 at 02:50 (the table keeps moving with those states, so I have no earlier baseline to subtract from; the three states' own numbers above are the check). Prod's whole-table total: not stated in your report, so not compared.
* **Not verified:** production's own database (I read the Mac copy, which matches your numbers); the S3 files (you say untouched; I cannot see them); the backups and restore points; the removed-id lists themselves.

## Recompute trials (read-only; core `50e7a6a86031a0a7ce91d58af7cd8ec351e037fc` exported with `git archive`, no code from the host's own core)
Each run twice; the two change lists are byte-identical (md5 below). Every write in `recompute_diff_order` sits under `if commit` (read in the export: the saves are only reached through `fields_by_doc`, which is filled only under `if commit`; the word-view transaction is gated by `commit`). The trials ran with the database set read-only.
```
hi: [DRY RUN] 6132 bills checked | unchanged=10777 corrected=1 nulled=0
hi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
hi: [DRY RUN] diff_baseline_id: set=0 changed=1 cleared=0          (list: 1 document, md5 c394d6093db261b71809d06a346d0103)

az: [DRY RUN] 2226 bills checked | unchanged=9228 corrected=0 nulled=0
az: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=16
az: [DRY RUN] diff_baseline_id: set=4 changed=0 cleared=0          (list: 4 documents, md5 406524566617a1258ccf457464b28aff)

mi: [DRY RUN] 4381 bills checked | unchanged=14208 corrected=920 nulled=0
mi: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
mi: [DRY RUN] diff_baseline_id: set=915 changed=110 cleared=0      (list: 1,025 documents, md5 cb3e5c27d439f32735c9449430ccb16b)
```
They equal your pre-clean-up reads and my estimates, with these exact differences: Michigan reads `corrected=920` (914 new comparisons, 6 corrections, plus the 105 restamps that count as "unchanged" in the list) because HB 4065 "Substitute (H-1)" lost its pointer to the removed row and is now corrected too. Nothing is nulled anywhere. The three requests carry the bands.

## What this lets you do
Core #284 (stale-key documents ignored for every state) can now be considered for the three states' data: the clean-ups are read back. I did not run #284 (it is not in `50e7a6a8`); on Michigan's 28 kept rows it would null comparisons (my earlier read: `nulled=29` before the clean-up; not re-measured).

Tickets: OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
