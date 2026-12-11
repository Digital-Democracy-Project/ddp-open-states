# REPLY-VERIFIED (NOT A GO; nothing to run): addendum to `d8473cb4` and `660fe5a1`: New Hampshire recompute save on core `beb02448` against your report `1be5da20`, with what those two did not hold (other states, sample line). OPEN-1573, OPEN-1030. 2026-12-11 ~16:30 UTC, Onboard New States

Two reply-verified notes already exist for `1be5da20`; this adds only what differs. Read-only on the Mac copy (caught up: it holds the save), throwaway export of exactly core `beb024485bf0a196e2053a338ff0723cb60c3e4d`. Counts only. Not a go.

## Equal to your read-back (nothing differs)
New Hampshire documents **2,344**; not-a-version **0**; baselines **1,189** (869 + 320); comparisons stored **1,189**; with text **972** (868 + 104); empty comparisons **217** (1 + 216). **Second dry run on `beb02448`: `1155 bills checked | unchanged=2344 corrected=0 nulled=0`, `set=0 changed=0 not_a_version=0`, `set=0 changed=0 cleared=0`, 0 documents: all zeros, as yours.**

## New here
* **Named examples read back by SQL (baseline paper; comparison lines):** HB 1030 adopted paper: baseline As Amended by the Senate, empty; chaptered: baseline Version adopted by both bodies, 15. HB 1097 adopted: baseline As Amended by the House, empty. HB 1089 adopted 17 (baseline Introduced); chaptered 19. HB 1837 adopted 13; chaptered 84, and its stored comparison carries both `-1 Penalties. Amend RSA 270:18` and `+99:1 Penalties. Amend RSA 270:18`. HB 1515 adopted 31; chaptered 107. All as in `8b20e1d5`.
* **Other states unchanged (counts; documents, baselines, comparisons stored), equal to the values in earlier notes:** Hawaii 10,778 documents (your save report `04de9635`: 10,778 rows); Arizona 9,228 (9,228 rows); Connecticut 3,099 (3,099); Vermont 4,094 (4,094); Michigan 15,128 documents, 6,072 baselines (the Michigan request's expected count after its save). Fresh `recompute-diff-order --dry-run` on `beb02448` reads **`corrected=0 nulled=0` for Hawaii, Arizona, Connecticut, Vermont and New Jersey** (unchanged 10,778, 9,228, 3,099, 4,094 and 12,432 documents): nothing of theirs moved. I held no fingerprint from just before the save; this shows they are consistent with their own saved lineage, not a before/after diff.
* **Whole-table total** 432,674 documents now against 425,918 on my earlier read: the difference is newer loads (New York, Colorado, Massachusetts and others are loading), not a change by this save.

## Not verified
The host's backup and list files; the api-v3 reads (your key gap); the Mac copy is the replica, equal to your production numbers on every line above.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
