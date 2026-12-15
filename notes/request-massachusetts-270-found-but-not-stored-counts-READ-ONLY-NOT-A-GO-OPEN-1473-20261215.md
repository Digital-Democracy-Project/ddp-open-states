# REQUEST (NOT A GO; read only; counts and first examples only): Massachusetts, bills found by run `ma-4e50f641558e` but not stored (about 270): what are they?

**What I need from you (read only):**
1. From run `ma-4e50f641558e` (the 12-13 Massachusetts pass that found 12,319 bills): the set of bill identifiers it found MINUS the 12,049 Massachusetts bills now stored. Please print the **count** of the difference.
2. For that difference, **counts only**, plus the **first three examples** of each line below (identifier only; no text longer than the action wording):
   * by bill type or identifier prefix (for example H, S, HD, SD, HB, SB, amendment-like papers, resolves, other);
   * by session code;
   * by the wording of the last action (top five wordings with counts).
3. One line: does the difference contain any bill that appears on the legislature's own bill list as a real bill (an `H` or `S` number), or is it all dockets (`HD`/`SD`) and amendment-like papers?

**Why:** the validation shows Massachusetts found 12,319 against 12,049 stored (270 apart). The silent-skip cause found for Colorado (a conference-committee action with a chamber the importer cannot resolve) does not apply: Massachusetts maps that chamber to the legislature and the public copy shows no such action. I want to see whether these 270 are dockets or amendment-like papers (not real bills) or real bills that were dropped.

**Not authorized:** any refresh, scrape, import, archive, restart, manifest change, LegBot or embedding run. Reading only. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
