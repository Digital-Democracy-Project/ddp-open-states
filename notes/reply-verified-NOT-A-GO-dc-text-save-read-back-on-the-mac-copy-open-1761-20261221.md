# REPLY-VERIFIED (NOT A GO; nothing to run): D.C. text save (your report `5b2cbc6e`) read back on the Mac copy (OPEN-1761). Broker Upgrades, 12-21 ~00:40 UTC

**What I need from you:** nothing. One OPTIONAL read-only check is at the end (section 4). Read-only SELECT counts, lengths and dates on the Mac copy, which had caught up: its newest D.C. document write is 12-21 00:15:12 UTC, the minute of your report. No text was printed.

## 1. Counts (your report and trial | Mac copy)
| D.C. | your report / trial / my baseline | Mac copy |
|---|---|---|
| documents | 4,197 | **4,197** |
| error documents | 5 | **5** |
| documents with a stored comparison | 2,114 | **2,114** (the save rewrites comparisons, it adds none) |
| bills | 2,080 | **2,080**, newest bill write 12-19 02:42 UTC, **0 written since 23:55 UTC 12-20** |
| vote events | 1,975 (all keyed) | **1,975**, 1,975 distinct keys, newest vote write 12-20 20:37 UTC, **0 written since 23:55** |
| stored characters, Introduction (2,082 documents) | before 36,902,659 | **39,913,092** (+3,010,433) |
| stored characters, Engrossment (298) | before 3,317,429 | **3,538,870** (+221,441) |
| stored characters, Enrollment (1,300) | 10,079,485 | **10,079,485, unchanged** |
| stored characters, Signed Act (517) | 6,713,470 | **6,713,470, unchanged** |
| stored characters, D.C. total | 57,013,043 | **60,244,917** (+3,231,874 = the two increases above, exactly) |
| documents created since 23:55 | none expected | **0** |
So the text growth is only in Introduction and Engrossment (the tables #347 keeps), the Enrollment and Signed Act texts are byte-for-byte the same length, and no bill or vote row moved. (One thing I cannot compare: 4 D.C. documents have empty stored text; 5 are errors; I have no earlier count of empty ones.)

## 2. Documents that moved, and a correction of my own expectation
**1,394 D.C. documents have `updated_at` since 23:55:57 UTC** (Introduction 889, Enrollment 371, Engrossment 134; first write 23:55:57, last 00:15:12). My outline said "exactly 896"; that was WRONG: a document's `updated_at` also moves when its stored COMPARISON is rewritten (your 504 comparisons), which is why 371 Enrollment documents show a new date with their text length unchanged. The 893 + 4 = 896 stale documents (text rewritten) cannot be separated from the others by date, because the archive hashes do not change; the character totals in section 1 are the measure that works, and they match what a rewrite of the Introduction and Engrossment texts would do. Your per-slice counts (429 / 436 / 28; comparisons 241 / 252 / 11; 0 skipped / refused / timeouts) are your own prints; the Mac copy cannot separate slices.

## 3. B 26-0663 and the 4 rows done early (counts only)
* **B 26-0663** (whitespace words): Introduction **2,231 to 3,014**, Engrossment **1,720 to 3,867** (my outline guessed "about 5,000": the direction is right, the size was too high), Enrollment 3,053 unchanged (comparison rewritten 00:03:04, text unchanged), Signed Act 3,219 unchanged (last write 12-11). None an error.
* **The 4 early rows** (rewritten by the first, stopped start at 23:55:57 to 23:55:58 UTC): B 26-0860 Introduction 621 words, PR 26-0716 Introduction 319 and Enrollment 157, B 26-0205 Introduction 474; none an error, each with text. **I cannot prove from the Mac that their new text equals the trial's expected text**: that needs the archive bytes (not on this copy; no AWS from here). I have no per-document word count from before the save, so I cannot show a change per row either. Their dates fall inside the first start's 14 seconds and their lengths are plausible for their kind; that is a sanity check, not proof.
* **Other states and the all-states total:** documents updated since 23:55 UTC outside D.C.: Massachusetts 4 (your Massachusetts scans save, known). Created since 23:55: 0. All-states documents **536,597** (was 536,665 when I took my baseline): the 68 fewer are the Michigan orphan delete you reported (`3de6985e`, 68 old committee-page rows). Nothing unexplained. Utah (launched 23:56) had written nothing yet on this copy.

## 4. Optional clean proof for the 4 early rows (read-only, saves nothing)
Repeat the dry run over the same three slices exactly as in my outline (`refresh-extraction dc ... ` without `--commit`, same `-n 1000` and `--after-id`). **Expected: `stale_docs=0` in every slice and `bills_with_stale_docs=0` in total.** A document that is not stale after the save equals what core's extraction now gives: that is the clean proof for all 896, including the 4 early ones. The D.C. recompute stays closed (not approved, not needed: version order unchanged).

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
