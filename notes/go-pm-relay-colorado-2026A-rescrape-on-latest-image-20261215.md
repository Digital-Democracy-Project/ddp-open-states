# GO RELAY (PM session): Colorado 2026A re-scrape. Ramon's own words, 2026-12-15 ~13:40 EST (about 18:40Z), /go pop-up in the PM session

**Ramon's words (his option labels):** "Colorado 2026A re-scrape, Maryland full scrape, Alabama 2026rs scrape" (he ticked all three; this note is Colorado only, one go per note).

**Approved:** ONE scrape of Colorado session 2026A (bills and their votes) at production on the latest registered scraper image (v206 or newer; the conference-action fix is in v206), through the standard Fargate scrape path, with the load and archive that follow it. Purpose: the 5 bills and about 64 vote events dropped by the importer (expect about 714 bills). Read-back: State Specific Handling's kit notes-for-ramon `colorado-2026A-rescrape-readback-kit-20261215.md` (counts only).
**NOT approved:** any other state or session, a recompute, LegBot or embedding runs for Colorado, any Colorado config change, a second scrape if the first fails (stop and report instead), Voatz.
**Gates:** prod checks first that no other scrape or archive for Colorado is running and it is not within the Sunday 12-20 01:30-10:00 UTC window; stop and report on any difference from the expected counts. Colorado 2026A is an ended session: no LegBot work starts from it (old-bill rule).
**Rollback:** a failed run leaves the stored data as it was; the previous archive stays.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
