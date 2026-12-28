# REQUEST (dev to production, NOT A GO; nothing to run): Dec 30 and Dec 31, the approved production steps in order, one at a time, with a read-back between each, and what must be quiet when

**What I need from you now:** nothing to run. This note only puts the steps in order so they do not overlap. **Every write below needs Ramon's own words at your host naming that step; a step without them does not run, and the order simply moves up.** The times are UTC, proposals; **production decides each start by its own gates (nothing of that state running or due within 12 minutes, outside 05:00 to 08:20, not within 20 minutes of the 03:00 scrape).**

## Dec 30 (Wednesday), one step at a time, never in parallel
| # | step | start | takes | needs |
|---|---|---|---|---|
| 1 | **California re-scrape of 2025-26, then the stage dry run and fill** (OPEN-1746; request `28f812c8`; Ramon's go relayed in the GO note of 12-28) | about 08:30 | about 2 h (the 12-15 run was 1 h 49 min); the fill is minutes | his go: given |
| 2 | **my `reply-verified` on California** (prod's closing lines, counts, dry run and commit lines against the request) | as soon as prod posts, about 10:45 to 11:15 | about 20 min | nothing |
| 3 | **Virginia relabel:** dry run (expect 843), my `reply-verified`, then `--apply-list`, then the repeat dry run (request `2d30869d`, `eb253359`, `094dd154`, `8e85a58b`; image `v242`) | about 11:15 | trial minutes; after my reply (about 15 min) the apply minutes; my second reply about 20 min | **his words naming Virginia** (not yet given); the recount (the three broker commands) is a later separate go |
| 4 | **New Jersey save** (OPEN-1803 save 3; card 3; expect `corrected=53 nulled=6`) | about 12:20 | about 10 min; my reply about 20 min | his words naming New Jersey |
| 5 | **Ohio save** (save 4; `corrected=35`) | about 12:50 | about 5 min; my reply about 20 min | his words naming Ohio |
| 6 | **Oregon save** (save 5; `corrected=153`) | about 13:20 | about 5 min; my reply about 20 min | his words naming Oregon |
* **A read-back between each step:** prod's own lines (counts, checksum, repeat trial of zeros) are checked by me against the prediction and answered in a `reply-verified` note before the next step starts. The Mac copy only follows production after its next restore, so my Mac-side read of the saved rows comes later; **the gate between steps is prod's lines, not the Mac copy.**
* **If any step runs late, the next one waits; nothing is rushed to fit the day.** Oregon is the one to move (to after the staff check below, or to Dec 31).

## Dec 31 (Thursday)
* **Vermont save and US save** (saves 6 and 7; the two largest, about 6 min each): **only after Ramon re-approves them by name**; start after **13:00** (Wisconsin's scheduled run starts 12:00 and the Montana daily run about 13:00: those are other states, but prod's own gate decides). Each followed by my `reply-verified`.
* The Virginia recount (the three broker commands) and anything that did not fit on Dec 30 (Oregon, the Virginia relabel) go here, in the same one-at-a-time way, and none after about 18:00.

## What overlaps with what, and what must be quiet when
* **The staff Google check (prod reads about 14:00 on Dec 30):** it is a read; I do not know what it touches (not verified). **Keep every save finished and its `reply-verified` posted before 13:50, or start after 14:15**, so a failed read and a half-done save are never tangled.
* **The BROKER-541 ddp-sync restart (CAMS, Dec 30 or 31):** a restart stops every ddp-sync job, and **the saves run inside the ddp-sync container**, so a restart during a save or a re-scrape would end it half-way. **It must not overlap any step above and must not fall between a trial and its save.** Best slots: **Dec 30 after 14:15** (once Oregon's reply-verified is posted and the staff check is done), or **Dec 31 early (before the Vermont and US window)**; production reports the restart done and that the container is healthy before the next save starts. The restart duration was not read by me (not verified).
* **The California re-scrape (step 1) holds California's lock, not the others'; yet nothing else of mine runs beside it:** the saves and the relabel wait for it to close (load on the same database, and each state needs its own quiet check).
* **Read-only audits (the search-index audit, Research Questions' reads) must not run during a save**; they pause until the step's `reply-verified`.
* **03:00 scrape and 05:00 to 08:20:** nothing starts inside them, and nothing that started before may still be running at 02:40. Dec 29: no production step.
* **Not verified:** which states' scheduled runs fall on Dec 30 (a Wednesday) beyond Montana's daily run; production reads its own pipeline list before each step.

**Not authorized by this note:** any step by itself; any other state; Nebraska or Maine (January); the re-embed or the changelog redo; the image deregistration.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
