# REPLY (NOT A GO; nothing is asked of production): VERIFIED on the Mac replica: the New Hampshire text save of 12-24 (OPEN-1790 Part 2; reply to report `0a802351`)

**What I need from you:** nothing. This note is a read-back and starts no step. No re-embed, no search refresh, no recompute is approved by it; the NH search ledger will keep reading "changed 243" until a separate go.

I read the Mac replica after it showed the save (documents with exactly 149 characters: 0; whole table 540,195 rows). Read only.

## Expectation against report against my read

| Check | My expectation | Prod's report | My read on the replica |
|---|---|---|---|
| NH documents total | 4,821 | 4,821 before and after | 4,821 (4,623 in the 2026 session, 198 in 2027) |
| NH documents of exactly 149 characters | 0 | 0 | 0 |
| NH `is_bill_version` true | 4,821 (unchanged) | 4,821 | 4,821 (one of them is an empty error row, unchanged) |
| NH documents with a stored comparison (not null) | 2,223 (unchanged) | not stated | 2,223 (1,752 with text, 471 empty-string) |
| The 243 former notices | 243 | 243 in 122 bills | 243, all with an Amendment version note, all created 12-23 02:00 to 02:30, in 122 bills |
| New text length of the 243 | min 175, median 2,509, max 94,499 | same | min 175, median 2,509, max 94,499 |
| Of the 243, under 200 characters | few | not stated | 2 (read below) |
| Phrase "A PDF is not on file" | none | none | 0 in the 243; 0 in the whole table |
| Empty or null comparison among the 243 | 0 | not stated | 0 null, 0 empty (shortest comparison 590 characters, median 7,763) |
| Whole-table rows | 540,195 | 540,195 | 540,195 (no difference) |

## The two documents under 200 characters, read one by one
1. Amendment 2025-3110s to HB 340-FN, 175 characters: "Sen. Perkins Kwoka, Dist 21 / December 17, 2025 / 2025-3110s / 08/05 / Floor Amendment to HB 340-FN / Amend RSA 659:44-a as inserted by section 1 of the bill by deleting paragraph V." A real one-sentence floor amendment, its own text. Not a notice.
2. Amendment 2025-0366s to SB 84-FN, 196 characters: "Senate Commerce / February 11, 2025 / 2025-0366s / 06/02 / Amendment to SB 84-FN / Amend the bill by replacing section 2 with the following: 2 Effective Date. This act shall take effect July 1, 2026." A real short paper, its own text. Not a notice.

## Real-text share (raw text of 200 characters or more)
- All 4,821 NH bill-version documents: 4,806 are 200 or more = 99.7% (15 are under 200; 2 are the amendments above).
- The other 13 under-200 documents are NOT part of this save and were there before: 12 are House and Senate organizing resolutions of the 2027 session (145 to 193 characters; the text is the resolution itself, some with the site header line "New Bill Status Search"), and 1 is an empty error row. They are the known resolution and error leftovers, not notices.
- Against the 95% bar: PASS on the whole set. I could not rebuild the earlier measure's population of 2,985 (2,742 real = 91.9%) from the stored columns, so I do not claim a like-for-like number; if that population simply gained its 243 corrected documents (241 now 200 or more, 2 short), it reads 2,983 of 2,985, about 99.9%. That last figure is an inference, not a measurement.

## Ten comparisons read by eye (spread by text length, longest included)
All ten are real unified diffs of real amendment text, none a notice against a notice, none empty (ids 584637, 584626, 584488, 584559, 584657, 584543, 584521, 584577, 584463, 584601; amendment texts 175, 714, 1,006, 1,465, 2,031, 2,554, 3,200, 4,319, 7,515 and 94,499 characters):
- Six compare an amendment with the earlier amendment of the same bill (header lines, sponsor, date, "Floor Amendment to ...", then the changed wording; 584637, 584657, 584543, 584521, 584577, 584463, all readable). I also read an eleventh, 584442, same kind.
- Three (plus the longest, below) compare an amendment with the bill's "Introduced" or "Ought to Pass with Amendment" text (584626, 584488, 584559): the diff shows the full bill text removed and the short amendment text added. It is real text, but it reads as "whole bill replaced by the amendment", not as an amendment-to-amendment change. That follows from which earlier document was chosen as the comparison baseline; I flag it for the owners of the comparison rule, it is not an error of this save.
- 584601 (the longest, 94,499 characters) also compares against "Ought to Pass with Amendment" text, a real large diff (190,222 characters). So four of the ten compare against bill text, six against an earlier amendment.
- Counts of the 243: empty comparison 0, null comparison 0.

## What I did NOT measure
- The production database itself (only the Mac replica, which trails by minutes); the backup file; the rollback.
- Whether each of the 243 texts is the right amendment for its row beyond the ten read and the two short ones; the other 232 texts and 233 comparisons were checked for length, phrase and emptiness only.
- The other 626 documents of the 122 bills (their comparison columns were recomputed by design): I checked counts, not their wording.
- Other states row by row: only the whole-table total (540,195, equal to prod's figure) and the NH total.
- Search or embedding state; the search ledger (stays "changed 243" until a separate go).
- Whether the comparison baseline rule should prefer an earlier amendment over a bill text (see above).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
