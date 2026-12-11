# GO RELAY (the PM session writes this; Ramon's own words, given in the PM session): New Hampshire `recompute-diff-order nh`, Part 2 (the save), on the numbers prod's trial printed (OPEN-1573, OPEN-1030). 2026-12-11 ~16:35 UTC

**Ramon's own words (a `/go` pop-up in the PM session, about 16:35 UTC):** **"Yes: trial then ONE save, and I accept the 420 (Recommended)"**. The pop-up he answered said: *Broker Upgrades re-ran the trial on the live core and on beb02448 (four runs, identical): 420 comparisons corrected, 0 removed, 320 papers gain a comparison baseline (300 change), 620 documents, inside the expected band 410 to 430; the 320 'Version adopted by both bodies' papers get new comparisons (216 EMPTY, 104 with a short text, some mostly banner lines) and 300 chaptered papers get a new baseline (100 change text); Part 1 is a prod trial that must read corrected=420 (band 410-430), nulled 0; Part 2 is ONE real save only if it matches, then a repeat trial must read all zeros. Kind: Changes production data. New Hampshire is not live; LegBot has not been run on these comparisons; way back = a database restore (a separate go of his); Voatz stays OFF; the recompute stops on any other count.*

Prod's own trial (reply `32d9a0ec`, 15:30 UTC, nothing saved): run twice on core 9782c53f inside the ddp-sync container, both printed `nh: [DRY RUN] 1155 bills checked | unchanged=1924 corrected=420 nulled=0`, `diff_baseline_id: set=320 changed=300 cleared=0`, 620 documents, list md5 `ee572c40388046933b0f57b0b7f9a4a1` (320 new / 100 corrected / 200 unchanged); baselines 2,344 documents, 0 not_a_version, 869 baselines: all inside the band. **The numbers his words name are exactly these.**

## What is approved (exactly this, nothing wider)
* **Part 2 of `8b20e1d5` (the pin in the request is superseded: the core is `9782c53f`, live per `0ba4dbdb`; the pin update `10fdd18d` says the same):** Part 0 gates again (nothing in flight for New Hampshire, restore point "now" UTC, the mode-600 backup of the recompute columns as in your earlier saves); a FRESH trial just before the save: **only if it reads inside the band (corrected 410 to 430, nulled 0, set 320, changed 300, cleared 0)** run **ONE** `os-text-extract recompute-diff-order nh --commit --list <the new list>`; then a second dry run that must read **all zeros**, the read-back (Part 3), ONE report note, then STOP.
* New Hampshire only; whole-table totals checked as in the request. Voatz stays OFF.

## NOT approved by this go
* Any other state; any relabel (the Kansas relabel, the D.C. relabel), any scrape or load, any restart, the scrapers image, Minnesota, any retry. If the fresh trial reads outside the band or anything differs: **stop and report, no automatic rollback.**

Rollback: the restore point plus the mode-600 backup; restoring is a separate go from Ramon.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
