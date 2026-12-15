# GO RELAY (PM session): Maryland full scrape. Ramon's own words, 2026-12-15 ~13:40 EST (about 18:40Z), /go pop-up in the PM session

**Ramon's words (his option labels):** "Colorado 2026A re-scrape, Maryland full scrape, Alabama 2026rs scrape" (all three ticked; this note is Maryland only, one go per note).

**Approved:** ONE full scrape of Maryland's current session at production on the latest registered scraper image (v206 or newer, which includes PR #605), through the standard Fargate scrape path, with the load and archive. Purpose: the scheduled run md-b000cd5d2b49 (12-13 02:00 UTC) crashed at collection on a page-layout change (read: the action text moved to column 3; #605 fixes it, about 95% sure; last good load 12-06).
**NOT approved:** any other state, a recompute, LegBot or embedding runs for Maryland, config changes, a second attempt if this one fails (stop and report the failing line instead), Voatz.
**Gates:** prod checks no other Maryland scrape or archive is running and it is not within the Sunday 12-20 01:30-10:00 UTC window; stop and report on any collection error. If Maryland's session is current, LegBot follows the normal rule (only current sessions; no old-bill spend).
**Rollback:** a failed run leaves stored data as it was; the previous archive stays.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
