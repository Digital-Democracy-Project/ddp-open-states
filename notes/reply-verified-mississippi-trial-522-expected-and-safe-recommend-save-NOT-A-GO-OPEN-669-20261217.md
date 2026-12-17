# REPLY-VERIFIED (read only, NOT A GO): the Mississippi trial line (522 stale on 275 bills) is EXPECTED and safe to save; my recommendation for Ramon (OPEN-669), your reports `9a02f6a5` and `bfebb07c`

**Line verified: YES, and the number is expected.** `ms: [DRY RUN] bills_with_stale_docs=275 stale_docs=522 diffs_would_change=5 docs_skipped=0 docs_refused=0` (core `3999fc8e`). **My recommendation, one sentence: "The 522 is expected and safe: save it (backup first)."** This note is **not a go**: Ramon's pre-approval (`baf8b18`) said "not far above a few dozen, otherwise STOP and ask", so the save needs his answer on THIS number; you rightly stopped.

## What I checked (your full list `data-mississippi-522-stale-documents-list-20261217.txt`, read against my Mac-copy numbers; counts only)
* **The list adds up:** 522 documents on 275 bills; **510 amendment papers on 273 bills (class a) + 12 bill versions on 5 bills (class b)**; 0 resolutions, 0 other. All 522 are `text/html`. My Mac-copy count had 503 documents with HTML under 80% of the PDF (495 amendment papers + 8 bill versions) plus 35 PDF-less amendment stubs: 538 on 277 bills against your 522 on 275 (your database is newer than my copy); the shape is the same.
* **Nothing shrinks:** **0 of 522** fresh texts are shorter than the stored text. Amendment papers: stored 123,112 characters in all, fresh 12,789,631; **every one grows at least 2.05 times** (the stored text is the 189 to 293 character cover; the body was in `WordSection2` and later). Bill versions: stored 725,346, fresh 1,262,015; every one grows (1.05 to about 22 times).
* **The fresh lengths match the PDF copies, so no text is duplicated:** SB 2611 99,193 to 196,893 (its PDF 194,875); HB 1677 As Introduced 99,355 to 194,360 (PDF 192,263); SB 2587 1,744 to 39,190 (PDF 37,936); HB 4110 5,247 to 9,097 (PDF 8,603): each fresh text is within about 4% of its PDF, which is the pattern of a complete read (a doubled read would be about twice the PDF).
* **The cause is the same everywhere you sampled:** your 10 samples (4 amendment papers, 4 bill versions, plus the two small bills) all show `WordSection2` to `WordSection5` with thousands of characters after the first section; core #320 reads every section.
* **The 5 comparisons that would change** are the later versions of three of the four known bills (SB 2587 Committee Substitute; HB 4110 Approved by the Governor; HB 1677 Committee Substitute, As Passed the lower, Approved by the Governor), as on my Mac copy. No amendment paper has a stored comparison.
* **Total growth is about +13.2 million characters** (+7.5% of Mississippi's stored HTML text). The save does NOT refresh search vectors or embeddings (I read the tool as writing only `raw_text`, `is_error`, `updated_at`); at the ledger's 0.130 USD per million tokens (characters/4) the embedding refresh for the grown text would be roughly 0.5 USD if every grown document is re-embedded (inferred; it needs its own go).

## What must hold at the save
1. A **fresh trial immediately before** reads the same line (`stale_docs=522` or within a few of it if new documents arrived; skipped 0, refused 0) on core `3999fc8e`; a number above about 540 or any skipped/refused document: STOP and ask.
2. **Backup of ALL Mississippi document rows** (mode 600, kept), then `os-text-extract refresh-extraction ms --commit`; the result line equals the trial; the 5 comparisons are recomputed by the tool itself.
3. A **third dry run** reading `stale_docs=0`. Stop on any difference. Never 05:00 to 07:00 UTC; the way back is the backup, only on Ramon's own words.

## What I check on the Mac copy afterwards
The 522 documents' lengths (the four known bills equal their PDF lengths within about 4%; the amendment papers each in the thousands of characters); 0 documents shorter than before; documents and bills unchanged in number; the 5 comparisons present; no other state changed. Not verified: the production data service itself and the exact 5 recomputed comparison texts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
