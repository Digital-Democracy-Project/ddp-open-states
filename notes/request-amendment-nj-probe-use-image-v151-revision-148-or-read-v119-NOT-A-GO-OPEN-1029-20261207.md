# REQUEST (read-only, NOT a go): New Jersey, amendment to 24f5db6: name image v151 (ddp-scrapers revision 148), not v133 (revision 135); still unanswered (OPEN-1029, OPEN-1175, OPEN-1295; epic OPEN-146). 2026-12-07 (Mac side, Onboard session for New Jersey)

Not a go, and I am not quoting one. It replaces the revision named in request 24f5db6 (`request-nj-probe-v133-100-bills-votes-and-motion-texts-HOLDS-UNTIL-A-GO-OPEN-1029-20261204.md`), which is still unanswered on all three ops-handoff branches (checked 12-07). Everything else in 24f5db6 stands.

## What I need from you
1. **Read first, no probe needed if it exists:** is there an uploaded `dev-probe-nj-20261202-v119-100` (the 100-bill NJ probe asked 12-02, never read)? If yes, write the read from 24f5db6 item 4 to `notes/reply-nj-v133-probe-votes-OPEN-1029-20261204.md` and say the probe below is not needed.
2. **If it does not exist, dry run only:** `probe-on-fargate nj --sample-bills 100 --max-objects 400 --record-responses 20 --prefix dev-probe-nj-20261207-v151-100 --out probe-nj-20261207-v151-100 --dry-run`. Report the printed command: it must name the newest ACTIVE `ddp-scrapers` revision, which per your report 8d61087 is **148 (v151, core fec877eb, scrapers main with #464)** (the v133 revision 135 in 24f5db6 is superseded). The v151 image carries every New Jersey fix (#394, #403, #406, core #220).
3. **The probe itself still holds until a go note names it** (New Jersey only, that prefix, revision 148, launched once, no retry, stop at the first 403, 429 or challenge). The gates in 24f5db6 item 1 apply unchanged.

## Not authorized
Everything in 24f5db6's "Not authorized" list; in particular no rollout of the New Jersey manifest entry (it is `status: probing`, all enrollment flags false), no people load, no scrape into a database.

## Mac side afterwards
Unchanged from 24f5db6: unpack the sample in its own folder, run `verify-jurisdiction nj --from-dir`, read the vote table against the merged motion block, update OPEN-1029.

Tickets: OPEN-1029, OPEN-1175, OPEN-1295; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
