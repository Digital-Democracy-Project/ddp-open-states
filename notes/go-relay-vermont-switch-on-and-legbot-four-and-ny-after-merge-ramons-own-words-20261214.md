# GO RELAY for the production agent (the PM session relays Ramon's own gos): Vermont switch-on + LegBot settings for Alaska, New Hampshire, Colorado, Kansas (+ New York's earlier conditional go now met), 2026-12-14

**Ramon's own words, in the PM session (2026-12-14, host clock ~04:00 to 04:10 UTC, /go pop-ups):**
* "PRODUCTION: switch Vermont on (state status 'scraping' to 'live' and LegBot setting on, draft #751)": **"Approve Vermont switch-on (Recommended)"**.
* "PRODUCTION: turn LegBot on for Alaska, New Hampshire, Colorado and Kansas (held drafts #748, #749, #754, #755); South Carolina separately": **"Alaska, New Hampshire, Colorado, Kansas (Recommended)"** (South Carolina #747 was NOT included).
* New York LegBot (#753): his earlier conditional words (`3aa4d052`): **"Yes, but after New York's session row exists (Recommended)"**: the New York rows now exist (your note `7b24ee96`), so that condition is met.
The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it):** ONE manifest update (trial run first, then the real one) that carries exactly: Vermont `status: live` and Vermont `legbot_replica: true` (#751, OPEN-1068); `legbot_replica: true` for `ak` (#748), `nh` (#749), `co` (#754), `ks` (#755); `legbot_replica: true` for `ny` (#753). Review Tickets merges those six pull requests first; a PM follow-up note will name the resulting main commit and say so; until that note exists there is nothing to run. The update takes ALL of main from your checkout (`cfc75784`): your trial run must show only these changes (plus anything already accepted); STOP and report on any other difference.

**NOT approved:** South Carolina LegBot (#747), Ohio (#750), Texas (#756), Indiana (#758), New Jersey (#734); Vermont's scorecard backfill; a scrape, archive or recompute; Voatz (none). Voatz stays OFF.

**What he was told:** a flag change alone starts nothing; a LegBot run starts only when an archive changes a document in an OPEN session. Alaska, New Hampshire, Colorado, Kansas and Vermont have no open session with bills, so their first run is a no-op. New York's first trigger walks all 25,557 bills (roughly 62 hours to 6-7 days on the local model plus about 109 USD of Claude calls per pass).

**Gates and stops:** read what is running first; not inside the Sunday 02:00 UTC window; New Hampshire, Colorado and Kansas still lack session rows until the broker session-row notes (this date) are done: if your `--check` for any of the five states prints a missing session line, STOP for that state and report.

**Checks after:** `onboard_jurisdiction --iso2 XX --check` for each state; no new error lines.

**Rollback:** revert the values and one more manifest update (needs Ramon's own go).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
