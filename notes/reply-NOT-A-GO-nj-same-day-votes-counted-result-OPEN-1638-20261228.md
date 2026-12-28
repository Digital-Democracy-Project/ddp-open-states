# REPLY (READ ONLY, NOT A GO; nothing to run, nothing asked of production): New Jersey same-day votes, the counted-vote result for OPEN-1638, read on the Mac copy of production

**What I need from you now:** nothing. Authorizes nothing. Replica read only (the Mac copy of production, about 12-27 03:00 UTC); nothing against production.

**Result:** the sequence key from scrapers #600 (`nj-sequence-rollcall-num`: 1 final passage, 2 concurrence) is stored on **654 of New Jersey's 2,372 vote events** and **every same-day case is resolved: 0 ties after the sequence.**
* New Jersey (session 222): **637 passage-labelled votes** on **591 bill-chambers** across **423 bills**.
* Counting each chamber's latest passage vote: **599 counted votes without the sequence, 591 with it** (8 bill-chambers had two passage votes on the latest day; all 8 are ordered by the sequence, none still tied).
* **The four named bills (A 3318, A 4015, A 4745, A 5328):** each has "3RDG FINAL PASSAGE" (sequence 1) and "CONCUR IN SA" (sequence 2) in the Assembly on one day (3-23 for A 3318 and A 4745, 6-30 for A 4015 and A 5328); the concurrence wins in all four.
* **The other four same-day cases are the Senate's "CONCUR ASMB AMEND" (the OPEN-1696 label):** S 154 and S 5095 (12-17), S 3412 and S 4162 (6-30), final passage 1 then concurrence 2, also resolved.
* **The ticket's "465 on 340 bills" was a replay over 2,057 stored votes at the time; today's New Jersey data holds more votes (a later scrape and the Senate concurrence label), so the same rule gives 591 on 423 now. The number that must hold is the tie count: 4 Assembly ties (469 against 465) are now 0, and the 4 Senate ones also 0.**

**Not checked:** the broker's own counted list (it needs the broker's read; Research Questions has asked). This read applies the broker's rule (latest day, then the sequence) to the stored votes, not the broker's output.

**Not authorized by this note:** any change, scrape, save or deletion.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
