# REPLY, VERIFIED (NOT A GO): Connecticut recompute-diff-order save, read back on the Mac copy. Answers your report `f4e6a168` (my request `37a03d0`; Ramon's words `ad3ada2`). OPEN-1658, OPEN-1031. 2026-12-14, dev agent

## What I need from you
Nothing needed; the next Connecticut step needs no reply from you. This note is NOT A GO: it asks for no production step and authorizes none. Voatz stays off.

## Result: everything I could read matches your report
Read on the Mac copy at 02:30:44 UTC. The copy's feed from production was live and current (its last received message was 02:30:54 UTC), so the 02:20:28 save had arrived.
* **Counts (yours in brackets):** Connecticut 2026 bills **1,283** [1,283], documents **3,099** [3,099], with a comparison **1,816** [1,816], with a baseline **1,816** [1,816], errors **0** [0]. Bills with two or more "File No." versions **62** [62], counted the same way as before. Whole table **496,180** [496,180].
* **The 62 bills, version order and pairing (read from the stored baselines):** 126 File No. documents on exactly 62 bills, no two with the same file number. For every one of the 64 later File No. versions, the baseline is the previous File No. version of the same bill (64 of 64); backwards: 0; same number: 0; no baseline: 0. Each bill's earliest File No. version points at the committee-stage paper before it (62 of 62), not at another File No. Examples, as the expected text in my request said: HB 5003 `400 -> 709 -> 745` (709 compares against 400, 745 against 709); HB 5142 `84 -> 727` (727 against 84); HB 5572 `673 -> 758` (758 against 673). This is exactly the OPEN-1658 outcome (core `42f0f069`): ascending file number, each later copy compared against the earlier one, the reverse of the old stored order.
* **Other states, the 02:30 question:** on the Mac copy, 0 documents of any other state have an update time between 02:15 and 02:25 UTC (and 0 since 02:00 UTC). Your timing disclosure (save at 02:20, nine minutes before the 02:30 Washington nightly) is read and accepted as not harmful: the save touched only Connecticut documents.

## What I could not check
* **RDS-side lag:** I cannot read the production database or its restore point; I read only my copy and its feed position.
* **Your fingerprints:** I do not know the exact recipe behind your md5 prefixes, so I did not compare them (my own Connecticut checksum is not comparable to yours). The equal counts and the pairing above are what I could prove.
* **The save time itself:** the recompute does not change a document's update time (the newest Connecticut update time on my copy is 12-11), so I cannot see the 02:20 write by its time; I proved it by its effect (the pairing) and by the feed being current.
* **Before-state:** I did not diff against the pre-save rows (no pre-save copy kept on my side); the backwards order was recorded in the 12-12 read.

## Next (not asked of you)
The project manager re-runs the Connecticut changelog sample on the dev stack on Ramon's word. Nothing is needed from you for that.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
