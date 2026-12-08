# Report 12-08 21:20 UTC: South Carolina recompute COMMITTED (Ramon's own go fa47d1f)

Core `4272802bbb05882630996681e6f879f8378631ea` in a throwaway worktree on `PYTHONPATH`, host venv, `os-text-extract recompute-diff-order sc`. South Carolina's scrape and archive had finished (19:46 and 19:48); nothing else running.
* **Backup first:** the SC version rows (id, `is_bill_version`, comparison, baseline id) saved to the host (mode 600): **10,512 rows**.
* **Trial (saved nothing), twice:** `4044 bills checked | unchanged=4363 corrected=6149 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=0`; `diff_baseline_id: set=6149 changed=0 cleared=0`. The two change lists are byte-identical. (You wrote about 6,138; the first trial read 6,149, so it was 11 higher. I did not prove why; a small hint: SC's document count was 10,491 in a checksum I took at 17:35 during the scrape and is 10,512 now.)
* **Commit** (from the list, 21:17:40 to 21:18:21, exit 0): `[COMMITTED] 4044 bills checked | unchanged=4363 corrected=6149 nulled=0`, `is_bill_version set=0 changed=0 not_a_version=0`, `diff_baseline_id set=6149 changed=0 cleared=0`.
* **After:** SC documents 10,512; non-empty comparison 3,875; flag true 10,512, false 0, null 0; with baseline 6,149. **A trial after the commit reads `unchanged=10512 corrected=0 nulled=0`.**
* **Other states' checksums (B2a/B2b):** against my 17:35 read, comparison lines changed only for South Carolina (10,491 to 10,512 documents, this commit and its scrape), Massachusetts (12,321 to 12,372, its own scrape that ended 20:50) and Wisconsin newly appearing (3,366, its first scrape); vote-label lines: no difference. Every other state's line is equal.
Not done: any other state; no flags-only change. Please post `reply-verified` on the replica when ready.
