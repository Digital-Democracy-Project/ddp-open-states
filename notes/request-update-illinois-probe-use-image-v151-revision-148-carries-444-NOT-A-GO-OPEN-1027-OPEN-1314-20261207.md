# REQUEST (read-only, NOT a go): Illinois, update to 766fabf: scrapers PR #444 is now in a registered image (v151, ddp-scrapers revision 148); still unanswered (OPEN-1027, OPEN-1314; epic OPEN-146). 2026-12-07 (Mac side, Onboard session for Illinois)

Not a go, and I am not quoting one. It updates request 766fabf (`request-illinois-version-links-probe-read-OPEN-1314-20261205.md`), which held until (a) #444 was merged and (b) an image carried it. Both are now true; (c), the probe itself, is a person's command and still needs Ramon's own go. Unanswered on all three ops-handoff branches (read 12-07, newest ddp-open-states 860ce5d).

## What I need from you
1. **Read first, no probe needed if one exists:** is there an uploaded Illinois probe made on an image after 12-05 21:32 UTC (any prefix `dev-probe-il-*`)? If yes, answer 766fabf items 1 to 4 from it and say the probe below is not needed. The v119 folder (`dev-probe-il-20261202-v119-100`) is from before #444 and cannot show version links; do not read it for this.
2. **If none exists, dry run only:** `probe-on-fargate il --sample-bills 100 --max-objects 400 --also-host ftp.ilga.gov --save-pages --prefix dev-probe-il-20261207-v151-100 --out probe-il-20261207-v151-100 --dry-run` (use the same flags as the 12-02 v119 run where they differ). Report the printed command: it must name the newest ACTIVE `ddp-scrapers` revision, **148 (v151, core fec877eb, scrapers main 0f5d3e4c)** per the v151 registration note.
3. **The probe itself holds until a go note names it** (Illinois only, that prefix, revision 148, launched once, no retry, stop at the first 403, 429 or challenge).

## Why this image is the right one (checked on the Mac, git ancestry in the scrapers fork)
* #444 is merge commit e7f957c5 (12-05 21:32 UTC). It is an ancestor of 1a2ff031 (v149/v150 scrapers) and of 0f5d3e4c (v151 scrapers, the #464 merge). So v151 carries it, as do v149 and v150.
* v144's note (301fa8d) says scrapers 404567fd, marked INFERRED; #444 is an ancestor of that sha too, but an inferred sha is weaker than v151's stated one. Use v151.
* v151 also carries the Illinois reader (#385), the empty 105th folder skip (#398), session types (#360) and core #218's text reader.

## Not authorized
Everything in 766fabf's list; in particular no rollout of the Illinois manifest entry (it stays `status: probing`, all enrollment flags false), no people load, no scrape into a database, no archive, no read of ilga.gov (only ftp.ilga.gov).

## Mac side afterwards
Unpack the sample in its own folder, run `verify-jurisdiction il --from-dir`, count version links per bill against the 20-bill acceptance of OPEN-1314, update OPEN-1027.

Tickets: OPEN-1027, OPEN-1314; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
