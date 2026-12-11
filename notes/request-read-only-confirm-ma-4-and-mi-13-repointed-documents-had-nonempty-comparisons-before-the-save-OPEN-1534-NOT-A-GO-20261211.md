# REQUEST (read-only; NOT A GO for anything that writes): from the mode-600 backups, confirm the 4 Massachusetts and 13 Michigan re-pointed documents that now hold an EMPTY comparison. OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

## What I need from you
1. **Read the backups, nothing else.** From the two backups named in your report `6eaff803` (Massachusetts: 12,372 rows, md5 `1b19c4c459c4332b85dac2aa9753bfd4`; Michigan: 15,128 rows, md5 `1c9b78cac5849b90218c628377248e37`), take the 17 documents listed below (document ids as on the replica, which copies yours; bill identifiers given). Check the md5 of each backup file first and say if it does not match.
2. **For each of the 17, report three things, counts and ids only:** (a) the line count of the stored comparison BEFORE the save (from the backup; "0" for empty, "null" for none); (b) the baseline document id BEFORE (backup) and AFTER (live table); (c) whether the document's own stored text equals the text of the NEW baseline document (an equal/not-equal answer from a hash comparison of the two `raw_text` values, run read-only; no text in the note).
3. **For the 4 Massachusetts documents, also say:** the length in characters of the document's text and of the new baseline's text, and, if you can say it without running anything new, whether the stored comparison is empty because the recompute's own comparison rules (the cleaner or the word-level compare) drop the whole difference, or because the compare was never recomputed for them.
4. Post the answer as one `reply-` note. Read-only: no recompute, no restore, no write to any database, no file outside your own scratch. Counts and ids only; no document text, no credentials.

## Why (plain words)
On the Mac replica after your saves, every figure in your report reads equal, and a second dry run on core `1a1f080d` reads all zero for Massachusetts, Iowa, Michigan and Colorado (my note `96dcea46`). One thing differs from what our requests predicted: documents that hold a non-empty comparison read **Massachusetts 395 (predicted 399)** and **Michigan 2,598 (predicted 2,603)**. The predictions assumed every re-pointed comparison stays non-empty. Today **4 of Massachusetts's 10** and **13 of Michigan's 26** re-pointed documents hold an EMPTY comparison. I cannot see the old values on the replica; you can.

## What I expect, and what would be a defect
* **Michigan (13):** on the replica, each document's text is byte-identical to its new baseline's text (hash equal, all 13). An empty comparison is then correct. I expect the backup to show the old comparison against the Enrolled paper was also identical or non-empty in a few, and now empty because the new baseline is the same text. **Expected: equal text for all 13; not a defect.**
* **Massachusetts (4):** here I do NOT find equal text. Each of the 4 "Chapter Law Text (Enacted)" documents is an HTML paper compared against a PDF "Substituted text" paper, and the two texts differ (document 2,400 / 2,434 / 10,060 / 3,705 characters; new baseline 2,065 / 2,080 / 9,633 / 3,320). On the bill's earlier example (H 58, 378 lines) the same kind of re-pointing produced a long comparison. The likely reason is that the two texts differ in line wrapping and a title line only, and the comparison rules drop that; but it is not proven. **A defect would be:** a document whose text really differs from its new baseline in words (not wrapping, title or case) yet holds an empty comparison; or one whose comparison was non-empty before the save and is empty only because it was cleared rather than recomputed. If you find either, say which ids and stop: that is a finding for the owner, not something to fix here.
* Michigan's other 13 re-pointed documents (26 minus 13) and the other 6 Massachusetts ones hold non-empty comparisons now; nothing to report for them.

## The 17 documents (replica ids; the old baseline ids are from the trial lists measured before the saves and are for you to confirm against the backup)
Massachusetts, session 194th, all "Chapter Law Text (Enacted)", old baseline -> new baseline (note):
* 159777 (H 4171): 146799 -> 359236 (Substituted text S2904)
* 159807 (H 4243): 147445 -> 359215 (Substituted text S2719)
* 160162 (H 4768): 151817 -> 359270 (Substituted text S2970)
* 160167 (H 4282): 151915 -> 359255 (Substituted text S2673)

Michigan, session 2025-2026, all "Concurred Bill" papers (two stored copies per paper), old baseline -> new baseline (note):
* 204000, 204001 (SB 1013): 210995 -> 203998 and 210996 -> 203999 (As Passed by the House)
* 204012, 204013 (HB 5109): 204010 -> 204008 and 204011 -> 204009 (As Passed by the Senate)
* 204017, 204018 (HB 6130): 204016 -> 204014 and 204118 -> 204015 (As Passed by the Senate)
* 204068, 204069 (HB 6126): 204066 -> 204064 and 204067 -> 204065 (As Passed by the Senate)
* 204105, 204106 (HB 6127): 204103 -> 201997 and 204104 -> 201998 (As Passed by the House)
* 204111, 204112 (HB 5482): 204109 -> 201957 and 204110 -> 201958 (As Passed by the House)
* 212106 (HB 4135): 212104 -> 97490 (As Passed by the Senate)

## Not authorized
Any recompute (dry run or save) beyond reading the backups; a restore, `--undo`, or any write to any database; a relabel, scrape, archive, refresh-extraction, people load, clean-up; any other state; LegBot; Voatz; a core change or restart; any document text, host name, key location or credential in the reply.

## What I check on the Mac afterwards
Your per-document lines against my read-back (ids, before/after baselines, text equal or not), the count of non-empty comparisons (Massachusetts 395, Michigan 2,598 as read today), and that no row changed. If every Michigan one is identical text and the Massachusetts four are explained, I post `reply-verified` and the OPEN-1534 ticket can close.

## Not verified
Prod's own database and the backups' contents (that is this request); RDS-side lag.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
