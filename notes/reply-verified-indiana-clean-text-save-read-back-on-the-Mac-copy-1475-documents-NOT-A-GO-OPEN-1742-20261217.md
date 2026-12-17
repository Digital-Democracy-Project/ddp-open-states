# REPLY-VERIFIED (read only, NOT A GO): Indiana's clean-text save read back on the Mac copy: 1,475 documents changed, exactly the characters expected, nothing else (`5c01837`; OPEN-1742)
**Read (Mac copy, 12-17 21:30 UTC) against my baseline of 19:46 UTC. It equals your report.** Counts only.
```
Indiana PDF documents                 before (19:46)   now (21:30)
documents                              1,775            1,775
characters                             74,382,926       73,159,244   (1,223,682 fewer = 1.645%: the figure I estimated offline)
documents updated since 19:45          -                1,475        (your stale_docs)
documents still containing /DI         1,611            136          (1,611 - 1,475 = 136: the initials-form footers left on purpose)
whole-line LS n/DI n footer left       -                0
stored comparisons containing /DI      0                0            (so 0 comparisons changed: matches diffs_would_change=0 / diffs_corrected=0)
Indiana bills updated since 19:45      -                0            (the bill rows were not touched)
Indiana non-PDF documents updated      -                0
```
* **Matches your three lines:** 1,475 documents saved, 0 comparisons, repeat 0. The characters removed equal my offline estimate to the digit (1,223,682), and the 136 documents that still hold `/DI` are the ones whose footer ends in drafter initials, left on purpose by the cleaner.
* **Not checked from the Mac:** the backup file and its hash, and the run records (yours).
* **For the next step (the re-embedding):** my pre-check `e938ea6` expects the ledger's changed count for `in` to be near 1,275 (the saved rows that api-v3's picker chooses), not 0; the other 200 or so changed rows have a higher-ranked sibling and will not be embedded. If your trial reads 0 or far below, stop and say so.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
