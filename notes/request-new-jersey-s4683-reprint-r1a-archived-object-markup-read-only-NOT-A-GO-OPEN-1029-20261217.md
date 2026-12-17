# NOT A GO (read-only request from State Specific Handling; asks nothing to be saved or fetched): the one New Jersey archive object whose text could not be read: S 4683 reprint `R1a` (OPEN-1029)

## What I need from you
Counts, class names and short labels only (no page text). **First search your own earlier output:** your reply `fcac59cd` listed the New Jersey archive errors of run `nj-archive-5f3ba92cb2c7` (12-14); this asks only about the one that is NOT a 404.
* **The document:** New Jersey 2026-27 session, **S 4683**, version note "Reprint SLP 12/10/26", file `Bills/2026/S5000/4683_R1a.HTM` (text/html). On the Mac copy it is the only New Jersey row with `is_error` true: stored length 0, archive location set (the archived object exists), archived 12-14 15:04 UTC. The run log's error for it was: `0 matches for .//*[@class="WordSection3"]`.
1. **From the archived object (not from the legislature):** its size in bytes; the **`class` names of the top-level `div` elements** (is there a `WordSection1`, `WordSection2`, `WordSection3`..., or none?); whether the body has a `<table>`-based layout or plain `<p>` paragraphs; the plain-text length of the whole body and of each `WordSection`; whether the page is a short notice/stub (a few hundred characters) or a full bill (thousands).
2. **For comparison, the same bill's already-stored versions** (`4683_I1` introduced and `4683_R1`): their `div` class names and plain-text lengths, so I can see whether R1a uses a different container than the pages that read fine.
3. **Optional, only if you already hold it:** whether the three 404 files of the same run (`2372_I2`, `4780_I1`, `3638_I1`) answer 404 or 200 today (a status line, from any read you already do; do not launch anything new).

## Why
The reader (core `openstates/ddp_states/nj.py` and `fulltext/__init__.py`) takes only elements with class `WordSection3`. If R1a's text sits under another container, a small fallback in the reader fixes it (a held PR); if the page is a stub or has no text, it is data truth and needs no change. I will not build a reader change on a guess, and no site read is needed if you can read the archived object.

## Not asked
No re-extract (`reextract nj` is a later go), no save, no scrape, no launch, no other state. Not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
