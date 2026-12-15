# GO RELAY (PM session): Alabama 2026rs scrape. Ramon's own words, 2026-12-15 ~13:40 EST (about 18:40Z), /go pop-up in the PM session

**Ramon's words (his option labels):** "Colorado 2026A re-scrape, Maryland full scrape, Alabama 2026rs scrape" (all three ticked; this note is Alabama only, one go per note). His earlier decision the same day (/ask-me): Alabama counts "The 12-11 list: 998 votes on 595 bills" (OPEN-523 c34298).

**Approved:** ONE scrape of Alabama session 2026rs at production on the latest registered scraper image (the #565 label fix is in v205 and v206), through the standard Fargate scrape path, with the load and archive. Purpose: apply the label fix to stored data so the recount can print 998 on 595 (State Specific Handling / Broker Upgrades will read it back).
**NOT approved:** any other session or state, a recompute, LegBot or embedding runs for Alabama, a second attempt if it fails, Voatz.
**Gates:** prod checks no other Alabama scrape or archive is running and it is not within the Sunday 12-20 01:30-10:00 UTC window; stop and report on any difference.
**Rollback:** a failed run leaves stored data as it was; the previous archive stays.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
