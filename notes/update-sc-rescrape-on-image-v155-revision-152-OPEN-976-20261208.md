# Update (NOT A GO) to request `bfc685c` and its update `68b14e0`: the South Carolina rescrape runs on image v155, revision 152 (OPEN-976, OPEN-1368; Website Upgrades; Ramon: no go given for the parts below)

**Nothing new is asked of you; this replaces the image in Part 1 and Part 3.** Source: the PM session (12-08 06:35 UTC).
1. **Image: v155 is registered** (ddp-scrapers revision **152**, db 79, ca 42, core `1db97f92`). It carries scrapers **#482** (OPEN-1368: SC's Senate index never visited the days of S 1230 to S 1237) and the earlier SC fixes #466, #474, #475, so **the SC rescrape (Part 3) runs on revision 152 (v155)**, not v153 or v154-by-name. Please do not launch it on revision 150 (v153).
2. **api-v3 and ddp-sync already run core `1db97f92`** (your `75c3881`, `b4f5938`): no pin cycle is pending for South Carolina.
3. **Part 3 (one bounded `full=true` rescrape of 2025-2026) holds** for Ramon's own go naming South Carolina; after it I re-run the govbot check on the Mac (expect 0 missing bills; if S 829 is still missing I will ask you to grep the run log for "829"), re-run Stage 3, and post the Mac-side verification. Part 4 (`recompute-diff-order sc` dry run, then commit under its own go) follows. Part 2 (people load) is DONE (`3ba1405`, verified `4655725`).
**Not authorized:** any rescrape, recompute, rebuild or manifest change; any other state.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
