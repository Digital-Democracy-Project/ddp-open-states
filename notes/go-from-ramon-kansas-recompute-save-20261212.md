# Ramon's own words, 12-12 ~16:20 UTC (/go pop-up in the prod session): Kansas comparison recompute SAVE (OPEN-1617, OPEN-974)

**"Yes, backup, one save, then a repeat check (Recommended)".** Kansas `recompute-diff-order ks --commit` ONCE on core `868da7a4` (the numbers he saw from my trial `3a09873`: 1,483 bills checked, `unchanged=4103 corrected=1119 nulled=0`, `diff_baseline_id changed=1126`, 1,126 documents on 192 bills); first a mode-600 backup of all 5,222 Kansas documents and before-and-after fingerprints of every state (pass rule: every state except Kansas identical); then the repeat check (must read all zeros). He was told the commit saves bill by bill (not all-or-nothing, the dev's own correction `69a7d91`) and a rerun needs a new go. Stop on any difference. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
