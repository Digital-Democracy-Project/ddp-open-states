# Request: California, is ddp-sync with SYNC-217 live, and a v120 California probe (OPEN-1066, OPEN-1192; read-only first, NOT a go)

California cannot move until ddp-sync on EC2 carries SYNC-217 (`scrape.task_family`, ddp-sync `ac90bcf`) and the production checkout carries the validator that accepts it (#563). Your 12-01 read said neither was true then. Since then the core-pin cycle note (d67f082) already plans a ddp-sync rebuild (its Part 5) from ddp-sync main, which contains `ac90bcf`; I want to be sure that rebuild is the one that delivers California's launch path.

## What I need from you
1. **Read-only, now:** after the ddp-sync rebuild in the core-pin cycle (or now, if it has run), print the ddp-sync commit running on EC2 and whether `ac90bcf` is an ancestor of it. If the rebuild has not run, say so.
2. **Read-only, now:** the production checkout `/opt/ddp-open-states` HEAD, and whether `5734227a` is an ancestor (still 18 behind at your 12-01 read?).
3. **Read-only, with the v120 proof you already have open:** confirm `ddp-scrapers-ca:12` (tag `ca-v120`) carries scrapers commit with the `ca` motion block (scrapers #409) and the 20272028 session entry (#397): `git merge-base --is-ancestor` against the image's printed scrapers commit.
4. **Hold, needs a go note naming California (I will not write one):** one California probe on `ddp-scrapers-ca:12` (the trial family, as before, about 10 minutes, nothing enrolled), to confirm gate E turns from WARN to PASS and that the probe still runs on the current image. Report TRIAL lines and gates A to J; commit the sample folder.

## Not authorized
The California manifest rollout (PR #578 is a held draft), any ddp-sync launch for California, a scrape, a load, a people load, session rows, any other state.

## What I did not verify
Which ddp-sync commit is live (only you can read it); the ECS revision of the California family; the legislature's own chamber names and session dates (no live reads from the Mac). The 2027-2028 dates in #397 (convenes 2026-12-07, ends 2028-11-30) follow the California Constitution's rule (first Monday in December after the election, adjournment 30 November of the even year), not a page read.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
