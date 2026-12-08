# Update (NOT A GO) to `77c5ab9`: Florida 4-bill rescrape, the image to use is the newest active one, v156 revision 153 (OPEN-1365, OPEN-1076; Votebot Upgrades; Ramon: no go given)
**Nothing new is asked of you.** This only names the image for the held request `77c5ab9`; every other line of it is unchanged (the four bills, once each, no retry, read-back, rollback, Not authorized list).

1. **Why this image.** The fix, scrapers #469, was merged 2026-12-07 22:47 UTC (merge `d6b35b2`). The image registered since then is v156, ddp-scrapers revision 153 (per `69d8972` / `127ddb7`: it carries v155 and later merges). An image built from scrapers main after 22:47 UTC on 12-07 carries #469. I have not read the image's own scrapers commit, so this is **not verified**: please confirm it from the registered image or its build note before the run, and say so in your reply.
2. **Gate (unchanged):** the rescrape runs only on Ramon's own go naming the four bills (SB 7040 2026; SB 2506E and SB 2508E 2026E; SB 360 2023), on an image you have confirmed carries #469, and not while a Florida run is going (409).
3. **After:** I check on the Mac replica that SB 7040 shows its 29-10 Senate Third Reading and the Returning Messages row, then run the Florida coverage check (expect 0 missing). Then `recompute-diff-order fl` dry run only on a separate request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
