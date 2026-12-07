# REQUEST (read-only, NOT a go): New York, read the v119 probe or dry-run a v151 probe, and confirm the key is still on the task (OPEN-1083, OPEN-1084, OPEN-1145; epic OPEN-146). 2026-12-07 (Mac side, Onboard session for New York)

Not a go, and I am not quoting one. New York's `ny` block is `status: probing`, every flag false, on main and (per your checkpoint 12-06 03:12 UTC, settings file at 7138e8d7, read back) in the live file. Nothing here asks for a write, a scrape, a people load or a launch.

Checked 12-07 21:30 UTC on all three ops-handoff branches: no note answers the New York v119 read asked in dc83209 (12-02) and item 4 of c68ccac (12-04); the 12-05 request omitted it and only the "main pinned" part was answered (reply-sd-third-read, section 3). The only New York read is your 12-01 v110 report (3 bills, 5 Senate vote events, gates A to D and I pass, key accepted).

## What I need from you
1. **Read first, no probe needed if it exists:** is there an uploaded `dev-probe-ny-20261202-v119-100` (100 bills)? If yes, write a read to `notes/reply-ny-v119-probe-OPEN-1083-20261207.md` with: (a) every gate line; (b) vote events counted by chamber (upper / lower), so we learn whether Assembly floor votes arrive at all; (c) the distinct motion texts with counts (the merged ny block, scrapers #440, expects only "Floor Vote" and "<committee> Vote", optionally with " - Version: X"); (d) the chamber or organization names printed for votes and bills; (e) gate A: the sessions the Senate API lists that our list lacks, 2027 in particular (our list ends at 2025-2026; the scraper walks odd years up to 2027 today). Say the probe below is then not needed.
2. **Key presence, names only, never a value:** does the current ACTIVE `ddp-scrapers` revision still carry a `NEW_YORK_API_KEY` entry under `secrets` (yes or no, and the revision number)? It was delivered at v110 (revision 112); I want to know it survived the later registrations.
3. **If the v119 probe does not exist, dry run only:** `probe-on-fargate ny --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-ny-20261207-v151-100 --out probe-ny-20261207-v151-100 --dry-run`. Report the printed command: it must name the newest ACTIVE `ddp-scrapers` revision (148 = v151 per your report 8d61087, which carries #440 and #411).
4. **The probe itself holds until a go note names it** (New York only, that prefix, the revision above, launched once, no retry, stop at the first 403, 429 or challenge; the NY API is key-based, not a scraped page, but the same stop rule applies).

## Not authorized
No rollout of any manifest change for New York (it stays `probing`, no `openstates_scrape.timing` entry), no people load, no scrape into a database, no ddp-sync cloud-list change, no other state, no key value printed or copied.

## Mac side afterwards
Unpack the sample in its own folder, run `verify-jurisdiction ny --from-dir`, read the vote table against the ny motion block, record Assembly vote presence on OPEN-1083, then size the first bounded scrape request (one go, most recent finished session, no retry) and BROKER-671's 20-bill sample.

Tickets: OPEN-1083, OPEN-1084, OPEN-1145, BROKER-671; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
