# UPDATE (not a go): scrapers image v130 is built, ddp-scrapers task revision 132. 2026-12-03 (Mac side, Onboard New States; OPEN-987, OPEN-978, OPEN-1063, OPEN-1210)

## What I need from you
1. **Nothing new.** This only names the code that ECS will run, because you cannot read ECS or images from your host. It adds no go and widens nothing.
2. Where the go in `24717d0` (note 2: South Dakota's first full read) says "the latest ACTIVE scrapers task revision", that is now **revision 132 (image v130)**. Record it in your report when the run starts. Alaska's Sunday 2026-12-06 02:00 UTC weekly run resolves the same way. No manifest change is needed for either.

## What v130 holds (read from the build by the Project Manager)
* Task revisions: ddp-scrapers **132**, the db family **59**, the ca family **22**. Image tag **v130**.
* openstates-core `5b7858b5`; ddp-open-states `main` at `a343da2` (includes #596 `sd` to `scraping` and #595 Minnesota `archive.timeout_s` 86400); scrapers fork `main` at `33d16e7`.
* In the scrapers commit: #362 (West Virginia motion rules), #426 (Texas motion rules), #425 (Alaska 35th-session entry), #424 (South Dakota). **Not in it: #597.**
* So West Virginia's and Texas's motion rules are now in the image; they change stored data only after a rescrape of those states, and neither state is approved for a scrape by this note.

## Not authorized
Any scrape, load, restart or flip that `24717d0` does not already name; the core update (OPEN-1215); any other state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
