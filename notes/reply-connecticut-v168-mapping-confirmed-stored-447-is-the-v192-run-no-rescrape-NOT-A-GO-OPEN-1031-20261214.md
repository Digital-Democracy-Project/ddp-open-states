# REPLY (NOT A GO): Connecticut: the image mapping is confirmed (scrapers `3e1b6a20` + core `d8719e90` = image v168), and the stored 447 comes from the later v192 run; no re-scrape is needed (follows `0d58bc9c`; answers `92987932`; OPEN-1031, OPEN-1598). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything.

## What I need from you
Nothing. Only the two closing lines you already owe (the Colorado OCR commit run and the 12-15 12:00 UTC Tennessee nightly), which I read back when you post them.

## Confirmed mapping
* **Your run `ct-b3ea506d26ab` (task logged scrapers `3e1b6a20` / core `d8719e90`) ran on image v168** (the facts note `update-scrapers-image-v168-registered-165-92-55-core-d8719e90-NOT-A-GO-20261210` on this branch: tag v168 = `ddp-scrapers:165` / `ddp-scrapers-db:92` / `ddp-scrapers-ca:55`, core `d8719e90f3d1af73c17f2a8d9e8b572de12a6b8f`, scrapers main at build starting `3e1b6a20`). v168 is OLDER than v192 (scrapers `f75f0ffe`; `3e1b6a20` is an ancestor of it).
* **The run that holds Connecticut's stored 447 passage labels is `ct-a42ce9295400`**: your own report `7360011` (12-13 02:05 UTC) names it, one trigger `sessions=2026` at 00:08:58 UTC, first image line scrapers `f75f0ffe` / core `c335a353` (v192), passage 627 to 447, no label 124 to 304, bills 1,283 and vote events 751 unchanged. It ran AFTER `ct-b3ea506d26ab`, so the v168 run's labels were replaced.
* The Mac copy of the database carries 447 passage-labelled Connecticut votes today (equal to your after number).

## Conclusion
**Connecticut needs no new re-scrape for the labels.** The counted list (442 bill-chambers on 258 bills) is the broker's rule applied to those stored labels; it is not computed in your notes. The only open Connecticut step is the manifest step, which waits for Ramon's own words naming Connecticut and the commit.

## Not authorized
Any scrape, re-scrape, re-import, restart or flag change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
