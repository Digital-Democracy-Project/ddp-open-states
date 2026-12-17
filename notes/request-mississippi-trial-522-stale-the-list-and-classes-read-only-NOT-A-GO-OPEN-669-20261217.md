# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved): the Mississippi trial's 522 stale documents on 275 bills: the list, to judge whether the number is expected (OPEN-669), your report `9a02f6a5`

## What I need from you
Counts, bill identifiers and short class names only (no text). **First search your own earlier output:** the trial's check already computes, per document, the stored text and the fresh text; I ask only for the two lengths and a classification. **Saving nothing; no `--commit`; Ramon's stop rule stands** (you stopped correctly: 522 is far above a few dozen).
1. **A list for all 522 documents**, one line each: `bill identifier | version note (e.g. As Introduced, Committee Substitute, Amendment ...) | stored characters | fresh characters`. If the tool cannot print per document, a **stratified sample of about 40**: 10 each from (a) documents whose version note names an amendment, (b) bills' introduced/engrossed versions (As Introduced, As Passed ...), (c) resolutions (bills with a concurrent/joint resolution identifier), (d) anything else; say how you picked them.
2. **The 5 comparisons that would change** (`diffs_would_change=5`): the bill identifiers and version notes involved, nothing else.
3. **For 10 of the 522 (4 amendment papers, 4 bill versions, 2 resolutions):** the `class` names of the top-level `div` elements in the archived raw HTML file (as you read the four bills on `b887b69e`: is there a `WordSection2` and later ones?) and the plain-text length after the first section ends.
4. **Totals by class** of the 522: how many documents and bills in each of the four classes above.

## Why
My Mac-copy reading (before your trial): of 6,516 Mississippi versions with both an HTML and a PDF copy, **502** had HTML under 80% of the PDF's length; **7** of them were the four known bills (the cause confirmed on `b887b69e`: the stored text stops at the end of `WordSection1`) and **495** were amendment papers with a tiny HTML cover against a whole-bill PDF, whose cause I had not checked. **522 stale documents fits that 502 closely**, so I suspect the same cause (text after the first Word section) for the amendment papers too, which would make 522 expected, not a fault; I need your list to check it before I advise Ramon. Core `3999fc8e` reads every `WordSection` (core #320); the number is only "far above a few dozen" if the cause is something else.

## Not asked
No save, refresh or re-extract; no other state; no site read; the South Carolina trial is separate. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
