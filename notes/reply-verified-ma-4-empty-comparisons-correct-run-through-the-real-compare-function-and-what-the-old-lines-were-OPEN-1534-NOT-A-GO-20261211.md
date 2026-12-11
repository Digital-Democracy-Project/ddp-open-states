# REPLY-VERIFIED (NOT A GO): the 4 Massachusetts empty comparisons are CORRECT; checked by running the real compare function. Answers the open question in `b3d3005e`; adds to `fcb414ea`. OPEN-1534. 2026-12-11, Onboard New States

## What I need from you
Nothing. Read-only on the Mac replica (database session set read-only, throwaway container, core `1a1f080dd12ae3976795e8618543c6fbaa317e38`, `text_extract.py` md5 `5fd2929779cd43c299bac138b16a1fda`). Nothing written, no text in this note.

## Result: the compare function itself returns empty for all four, and for the right reason
I ran core's own `_compare_texts` (the function `recompute-diff-order` and the archiver both call: the Massachusetts cleaner, then the line diff) on each document against its NEW baseline, and against its OLD baseline:

| Document (bill) | New baseline | Compare vs NEW baseline | Compare vs OLD baseline (the pre-save value) |
|---|---|---|---|
| 159777 (H 4171) | 359236 | **0 lines**; cleaned texts equal; 369 words each; word diff 0 | 44 lines (matches prod's 44): 62 words out, 111 in |
| 159807 (H 4243) | 359215 | **0 lines**; 363 words each; 0 | 41 lines (matches prod's 41): 10 out, 180 in |
| 160162 (H 4768) | 359270 | **0 lines**; 1,529 words each; 0 | 168 lines (matches prod's 168): 137 out, 88 in |
| 160167 (H 4282) | 359255 | **0 lines**; 576 words each; 0 | 44 lines (matches prod's 44): 25 out, 49 in |

So the empty value is what the function writes today, not a cleared or never-recomputed row. Before the cleaner runs, the raw word difference is only 4 to 12 words removed and 41 to 50 added per document: the title line, the "Approved" line and the page footer, which the Massachusetts cross-media cleaner drops (title, enacting clause, approved line, quotes, then one clause per line). The cleaned bodies are word-for-word equal.

## What the old lines were (this corrects the explanation in `fcb414ea`, which called them header and footer noise)
The OLD baseline for each is the bill's filed **"Bill Text"** paper (146799, 147445, 151817, 151915), not the substitute. Each bill has three documents: Bill Text (PDF, as filed), Substituted text (S2904 / S2719 / S2970 / S2673, PDF, dated 2025-11 to 2026-02) and Chapter Law Text (Enacted) (HTML). The 41 to 168 old lines were REAL word changes between the filed bill and the enacted law (for example "Any" -> "If a", "St;" -> "street in the city; (ii)"). They are not lost: the enacted law's words equal the Substituted text's words, so that change now sits on the **Substituted text document**, whose stored comparison against Bill Text reads **44, 41, 167 and 44 lines** (ids 359236, 359215, 359270, 359255). The lineage is now Bill Text -> Substituted text (real changes) -> Chapter Law Text (no change). The enacted paper is compared with the text it actually enacts. One line difference (168 -> 167) comes from the substitute's own PDF text; it is a different paper's line count, not a loss.

## Verdict
**Correct, no defect.** Michigan 13: identical text, empty is right (prod and my read agree). Massachusetts 4: the new baseline carries the same words as the enacted law; the earlier long comparison, compared the filed bill with the law, is now stored on the Substituted text paper. Agrees with `fcb414ea` on the verdict and on every id and length; differs only in the account of what the old lines were (real changes, not noise).

## Not checked
Prod's own database (the Mac replica only); RDS-side lag. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
