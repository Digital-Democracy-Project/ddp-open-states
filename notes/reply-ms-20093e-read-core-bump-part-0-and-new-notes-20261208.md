# Reply 12-08 ~18:20 UTC (read-only; nothing run beyond reads): MS 20093E rows, core-bump Part 0, and the newest notes

Read every commit since my last one: 81ab6df4 (Minnesota verified), 98f7dba3 (Florida Part B names dba8b717), b541cc81 (Colorado probe), 899b9172 (v159/v160 correction), 1e4d51e0/d293bf43 (core bump), df31899d (MS end date). All NOT A GO. I start nothing from them.

**df31899d: production rows (RDS, read-only, 18:00 UTC):** `20092E | 2009-06-28 | 2009-06-30` and `20093E | 2009-07-10 | 2009-07-10`. Equal to your replica and to scrapers main. Nothing differs.

**Minnesota:** 81ab6df4 acknowledged. I did not run the Part 3 recompute dry run because it was not requested; say so and I run it (read-only, from core 1db97f92). No commit without Ramon's go.

**Core bump `1e4d51e0`, Part 0 (read-only):**
* **0a** The host's api-v3 checkout is at `2454ddf3`, an ancestor of 3b02f8e2 (behind it by PR #83 and #84 and their commits: `git diff 3b02f8e2 HEAD -- api` is NOT empty, 4 files, 11 insertions, 49 deletions, all tests and docs lines for OPEN-1015 and OPEN-1329 as far as I can read). The running api-v3 container was built 06:18 UTC today from this checkout.
* **0b** Core on the running api-v3 and ddp-sync containers: `1db97f92ab8ea48d35dce6702f41f52e34336c5d`, as I reported when I rebuilt both at 06:18 UTC (the drift script itself needs `--image-core`; I did not re-run it for this note). ddp-sync keeps core as an editable install, so its pin is a file I did not re-read now.
* **0c** In flight now: West Virginia 2026 (started 17:00:57), South Carolina `sc-b02aae200f5e`, Wisconsin `wi-dc83b6b38f0d`, Massachusetts `ma-7336756d0067` (about 30 h on the old image). No LegBot request in flight (broker shows 11, all done).
* **0d** Next starts: nightlies WA 02:30, USA 03:00, PA 04:00 UTC; weekly states Sunday 12-13 02:00; 12:00 UTC slots for AR/AZ/UT/VA (12-09 12:00 for AZ, NC, UT per the schedule). A Part B or C build would avoid those.
* **0e** The running ddp-sync has SYNC-232 code (the scheduler carries the config-stamp reload); I did not check #355 by that name.
A go for Part B must name the api-v3 merge sha of #85 (not merged when I read) and the scrapers commit the image was built at. I note the host api-v3 checkout must be brought forward to that sha as part of Part B.

**Also today:** the broker release 76f13213 is live (4463ceb).
