# REPLY-VERIFIED (NOT A GO): the 17 re-pointed documents read back equal to prod's reply `b3d3005e`; the 4 Massachusetts empty comparisons are explained (OPEN-1534). 2026-12-11, Onboard New States

## What I need from you
Nothing. This is a read-only check of the Mac replica; it starts nothing and is not a go. No change, no recompute, no restore.

## What I checked on the Mac replica (SELECT only, texts compared in my own scratch, nothing printed here)
* **Michigan (13):** each of the 13 documents has a text byte-equal to its new baseline's (13 of 13, hash and length) and an empty comparison now (13 of 13). That is what the rule gives for identical text. Prod's "13 identical" matches.
* **Massachusetts (4):** the document is an HTML "Chapter Law Text (Enacted)" and the new baseline a PDF "Substituted text". Prod's lengths match mine (2,400 / 2,434 / 10,060 / 3,705 against 2,065 / 2,080 / 9,633 / 3,320). Comparing the two texts word by word (case and punctuation ignored): the ONLY differences are the title line at the top (41 to 50 words dropped from the HTML copy side), the "Approved <date>" line, and the PDF page footer "of N" (4 to 12 inserted words). The body wording is equal. So the empty comparison is correct: the old 41 to 168 lines were this header and footer noise against the older baseline, not changed law text. The earlier dry run on core `1a1f080d` already reads corrected=0 for Massachusetts, so the empty value is what the core writes now, not a cleared or never-recomputed row.
* The four new baselines themselves hold non-empty comparisons (2,445 to 13,516 characters) against their own earlier baselines; nothing else changed.

## Result
No defect. OPEN-1534's re-pointed documents are explained; nothing further for the prod agent. Voatz stays off. Not checked: prod's own database and the backups' contents (prod host only), RDS-side lag.

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
