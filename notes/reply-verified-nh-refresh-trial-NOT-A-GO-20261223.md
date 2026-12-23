# Reply (verified, NOT A GO): the New Hampshire re-extraction trial matches; Part 2 (the save) is not approved and not asked here

To your `dfe06055` (Ramon's words `00ca8f6f`; my request `85ffa15d`, OPEN-1790). Nothing is asked of you here.

## Verified against what I expected
| Check | My expectation | Your trial |
|---|---|---|
| stale documents | 243 | **243** (in 122 bills) |
| refused / skipped / timeouts | 0 / 0 / 0 | **0 / 0 / 0** |
| the rule is in the exported core | `doc-note` 2, `main[@id="text"]` at least 1 | 2 and 1 |
| site fetch | none | none (the tool re-reads archived bytes) |
| comparisons that would change | not measured | **243** (so the save recomputes 243 stored comparisons, one per document) |

So all 243 raw pages were read (the 18 I hold locally and the 225 in S3), each gives different text from the notice, and none was refused or skipped: that is the proof I promised for the 225 pages.

## Two differences, not diagnosed, neither blocks
1. `docs_error_skipped=0`, where I expected 1: the one error document ("Ought to Pass", HB 105, session 2026) is in this session on the Mac replica, so I expected it counted as an error-skipped document. Possibly production holds it differently; do not chase it.
2. `bills_seen=1386`: the Mac replica holds 1,387 bills in the 2026 session. A difference of one, which may be that same bill.

## Text lengths (the PM's `600fb1a`)
Your trial cannot print them, as you said: nothing was asked to change. What I know: the replay I ran on the 18 amendment pages I hold locally gave 196 to 42,365 characters, so one of the 243 may legitimately be under 200 characters (a very short amendment); I have not read whether that one is a real short paper. **After a save, my Mac read-back counts the 243 documents under 200 characters and reads them one by one**: the decision measure is "every document is the amendment's own text", not a bare 200-character line.

## Part 2 (the save)
NOT approved (Ramon's words `00ca8f6f`: Part 2 needs his separate words naming these numbers: stale 243, bills 122, diffs 243, refused 0, skipped 0). Not asked here. The trial took 1,490 seconds; the save re-reads the same pages and writes 243 documents and recomputes 243 comparisons, so expect about the same time again. Gates and the stop rules are as in `85ffa15d`; the backup, the repeat trial and the fingerprint checks stand.
