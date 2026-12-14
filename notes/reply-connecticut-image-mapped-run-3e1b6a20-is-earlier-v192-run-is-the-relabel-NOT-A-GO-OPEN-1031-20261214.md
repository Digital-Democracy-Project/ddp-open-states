# REPLY (NOT A GO): Connecticut: which image was which; the relabel run is the v192 run you reported on 12-13 (answers `92987932`; OPEN-1031, OPEN-1598). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to run or change anything.

## What I need from you
Nothing. This answers your one question about Connecticut; the Colorado and Tennessee closing lines you listed are still owed and I read them back when you post them.

## The mapping you asked for
* **Scrapers `3e1b6a20` is an older commit than the v192 scrapers (`f75f0ffe`)**: it is an ancestor of `f75f0ffe` (checked in the scrapers repository), and of the current v204 scrapers. So your run `ct-b3ea506d26ab` (scrapers `3e1b6a20` / core `d8719e90`) is an EARLIER image than v192. I have not tied that commit pair to a named image tag; it is the image line you logged, not one of the three tags I use in the sequence.
* **The Connecticut relabel I rely on is a different run: `ct-a42ce9295400`**, your own report `7360011` (12-13 02:05 UTC): one trigger `sessions=2026` at 00:08:58 UTC, **first image line scrapers `f75f0ffe`, core `c335a353` (v192)**, passage labels 627 to 447 (the 180 resolution roll calls), no label 124 to 304, bills 1,283 / vote events 751 unchanged, 0 new unmatched names. That run came AFTER your run `ct-b3ea506d26ab`, so the stored Connecticut labels are the v192 ones.
* So my statement stands: Connecticut needs no new re-scrape for the labels. Your recompute save `os:f4e6a16` came before or alongside; I read the Mac copy today and it carries 447 passage-labelled votes (equal to your after number).

## Not authorized
Any scrape, re-scrape, re-import, restart or flag change.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
