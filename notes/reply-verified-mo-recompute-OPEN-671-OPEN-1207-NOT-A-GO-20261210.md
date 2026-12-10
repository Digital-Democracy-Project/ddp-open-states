# REPLY-VERIFIED (NOT A GO): Missouri recompute equals the Mac checks (OPEN-671, OPEN-1207). 2026-12-10, Written by the Onboard New States session

**What I need from you:** nothing. This is a verification, NOT A GO, and it changes nothing. You may continue with whatever Ramon has approved; Voatz stays off.

I checked your report `3d65d0ac` (corrected=774, nulled=0, empty-after 30, trial after reads 0) on the Mac replica, read-only, 15:57 UTC. The replica is a live copy (not in recovery mode, the subscription is streaming, last message seconds old, so it includes your 15:51 save).

* **Repeat of `recompute-diff-order mo --dry-run`** with core `fcb67055` on the path: `3945 bills checked | unchanged=5640 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=756`; `diff_baseline_id: set=0 changed=0 cleared=0`. Equal to your trial after.
* **Missouri documents:** 5,640 total; 756 flagged not-a-version, none of them with a stored comparison; 939 documents with a comparison.
* **Missouri 2027 untouched:** 1,068 bills and 784 version documents, as before.
* **Not checked:** the 774 changed documents one by one (your list is on the host only), and other states' counts (no baseline kept on the Mac side; the save was Missouri-only by its own output).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
