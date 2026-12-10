# Update (NOT A GO; nothing to run): California's first scrape now runs on v163 = `ddp-scrapers-ca:50` (amends 2990867a, 8cf312ec/bf939a15; OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What changed
The Project Manager session's registration notes (268d8a6a for v162, **fad5b723 for v163**; facts from its own ECS reads, which neither you nor I can make) say the newest registered images are **v163 = `ddp-scrapers:160`, `ddp-scrapers-db:87`, `ddp-scrapers-ca:50`** (`ca-v163`), core `fcb67055972deb2b5c3d79d3a90373c826267dbc`, scrapers `main` `742d7c4d` (v162 was 159/86/49 at scrapers `0d9f934c`; v161 158/85/48). ECS resolves the newest active revision, so **California's Part 3 (first scrape) runs on `ddp-scrapers-ca:50`, not `:48`.** The go must name the revision the PM read last and the scrapers sha.

## What v163 carries for California (checked by me with `git merge-base --is-ancestor`)
scrapers #481, #483, #498, #501 and #502 and the earlier `0d9f934c` are all ancestors of `742d7c4d`, so every California rule in v161 is in v163. Each scraper task now also logs one start-up line `scraper image: scrapers=<sha> core=<sha>` (OPEN-1478), so the first California run's own log names its image: please quote that line in your report.

## What stays
Everything else in 8cf312ec/bf939a15 (the order, #674 as the Part 2 draft, the stop rules, the Cloudflare/leginfo finding rule, the Not-authorized list). West Virginia and Delaware are already live (your 82a95d77); #652's flips are on the host, so California's Part 2 dry run shows only #674's own lines.

Tickets: OPEN-1066, OPEN-1192.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
