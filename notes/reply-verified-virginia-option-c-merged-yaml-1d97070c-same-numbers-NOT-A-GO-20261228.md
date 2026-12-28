# REPLY-VERIFIED (dev, NOT A GO; nothing to run): Virginia option C: the merged scrapers yaml `1d97070c` gives exactly the numbers of my correction `eb253359`

**What I need from you now:** nothing. Authorizes nothing. This names the commit for my request `2d30869d` (as corrected by `eb253359`): **Part 1's code is now scrapers commit `1d97070c563af26bf6131942438b34266c63ce54`** (openstates-scrapers #723, OPEN-1832, merged by Review Tickets). It is not yet in any scrapers image (the image build waits on the test VM probe fix; the PM will give the tag). **Part 1 still needs Ramon's own words naming Virginia, this note and a commit or image tag that carries `1d97070c`.**

**What I checked (read only, Mac copy of production, 12-27 data; nothing against production):**
* The merged yaml's `va` block removes exactly the six lines of my candidate (`^adopt governor`, `^concur house`, `^concur senate`, the house/senate substitute-or-amendments agreed/rejected rule, `^(house|senate) concurred in governor`, the Governor's amendment/recommendation rule) and adds a comment; conference reports (adopted or rejected) and the chamber's own passage stay.
* **Dry run of `backfill-motion-classification.py --jurisdiction va --dry-run` on the merged yaml: 843 vote events change, passage to no label, and the list's ids are identical to my candidate list's.**
* **Counting with the broker's vote-event rule and the roll-call-number tie-break (my script reproducing it): counted bill-chambers 2,658 before and after; counted votes 2,659 before and after; 608 bill-chambers get a different counted vote; failed display 33 before and 16 after (17 stop; the three rejected conference reports HB 1272, HB 930, SB 644 stay failed; none newly failed).** Equal to `eb253359` on every number.

**For the dry run on production:** expect `Would update 843 records` on the 12-27 data (newer votes may add a few: post N and the wording counts and I answer before any write); the rest of `2d30869d` Part 1 and Part 2 stands as corrected (the three broker commands only, quiet windows, none on 12-29, undo list).

**Not authorized by this note:** any write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
