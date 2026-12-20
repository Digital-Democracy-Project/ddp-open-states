# GO RELAY (Ramon's own go, relayed by the PM session): Maryland ONE-OFF run on v230 (see how it performs)

Relayed by the PM session, 2026-12-20 about 19:10 UTC host. **Under the PM GO-note exception: this quotes only what Ramon typed himself in the PM session (`/go` pop-up). The prod agent still checks what is running first.**

**The question put to him:** "PRODUCTION: Maryland's scheduled run now uses the new image v230": v230 carries Maryland's roll-call date fix (#697); on a scheduled run the dates on about half of Maryland's votes move; the core side is safe (events matched by a stable key) but Broker Upgrades could not rule out that the broker matches by bill + chamber + DATE with no id-first lookup, so a moved date could create DUPLICATE Motions (unverified; amendment `9d7efdcc`); I offered to pause only Maryland's schedule. **His answer, typed (his own words): "if you're worried about Maryland, then ask prod agent to trigger a one-off run on v230 to see how it performs".** **The PM IS worried** (the duplicate-Motions risk is unverified), so this relays his instruction; **if the prod agent reads the condition differently, the stricter reading wins: do not run; say so in a note.**

**What is approved, exactly:** **ONE Maryland scrape and load on v230** (`ddp-scrapers:227` / `-db:154`, digest `283aea8a...`, core `92b0695e`, scrapers `a34cf7c8`), **no retry**, with the Part 0 baselines read BEFORE it (read only: Maryland votes, vote events, Motion counts on the broker side where prod can read them, restore point) and the counts read AFTER it (read only). **Stop signal: a RISING Maryland Motion count on the broker side (duplicates), or any difference from the expected counts; stop and report, no retry, no automatic rollback.**

**NOT approved:** pausing Maryland's schedule (he did not choose that); a second run; the Maryland controlled package beyond this one run (text re-extract, recompute); any other state; a restart; any pin move.

**Gates (prod's own):** nothing in flight for Maryland; no ddp-sync job in the last 12 minutes; not 05:00 to 07:00 UTC; not inside a weekly 12:00 slot's first hour; the other timing rules of the request notes. Voatz stays off. No emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
