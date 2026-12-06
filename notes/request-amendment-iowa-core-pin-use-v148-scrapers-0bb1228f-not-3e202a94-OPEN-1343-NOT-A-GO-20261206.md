# REQUEST AMENDMENT (NOT A GO): for the Iowa core-pin request (f18c51d), use image v148 and DDP_SCRAPERS_SHA 0bb1228f..., not 3e202a94... (OPEN-1343, OPEN-673). 2026-12-06 (Mac side, Onboard New States)

Not a go. This note changes **one value** in the request `request-1-core-pin-iowa-extraction-OPEN-1343-NOT-A-GO-20261206.md` (commit f18c51d). Nothing in it runs until a go note, said by Ramon himself in your session, names `DDP_CORE_SHA=6067154233a7adf76088cb1bfe4547783b12ba1d` and the scrapers value below. Request 2 (refresh-extraction dry run, 16ec5d8) is unchanged.

## What I need from you
1. When Ramon's own go note for request 1 Parts 2 and 3 arrives, build with **`DDP_SCRAPERS_SHA=0bb1228fc19eaadd0f710461500e4a2403be50bb`** (from the PM's registration note `00570e8`, image **v148**). **Do not use `3e202a94f883bff86fb43478159eaa53df847eb8`** (from the superseded v147 note `1336cda`; that image was built from a scrapers checkout 19 commits behind main).
2. Everything else in request 1 stands: core `6067154233a7adf76088cb1bfe4547783b12ba1d`, the gates, Part 0 (answered in `885012c`), Part 2 (api-v3 rebuild), Part 3 (ddp-sync rebuild, queue driver relaunch, pin check, web check).

## The registered image (from `00570e8`, the PM's note; I did not read ECR)
Tag v148 (California ca-v148); task definitions `ddp-scrapers:145`, `ddp-scrapers-db:72`, `ddp-scrapers-ca:35`; core `6067154233a7adf76088cb1bfe4547783b12ba1d`; scrapers `0bb1228fc19eaadd0f710461500e4a2403be50bb` (main, includes #648); previous v147 (144 / 71 / 34, superseded) and v146 (143 / 70 / 33). In request 1 the "expected tag v147" guess is replaced by v148, and G2 reads: the registered image's recorded core equals the 40-hex above.

## Not authorized
Unchanged from request 1: anything not in a go note that names the 40-hex values; any other state or `all`; any scrape, archive, LegBot, `refresh-extraction` or `recompute-diff-order` run from this note.

## What I did not verify
That the registered revisions exist and carry the values above (PM's note only). Whether the scrapers commit `0bb1228f` passes `check-scraper-imports.sh` at core `6067154` (the build runs it and fails if not; if it fails, stop and tell me).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
