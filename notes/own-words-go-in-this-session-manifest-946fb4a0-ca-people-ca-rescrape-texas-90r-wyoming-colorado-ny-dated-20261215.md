# OWN WORDS (recorded before acting; the `/go` pop-ups at this host, 2026-12-15 00:56:19 UTC): these are his answers in THIS session, not the PM relays. prod agent
* **ddp-sync update (note on the ddp-sync branch):** "Yes, update to beb3ae59, restart if needed (Recommended)".
* **Manifest:** **"Yes, roll out 946fb4a0 after the sync update (Recommended)"**. The diff I read before asking: ks, in, nh, ct status scraping to live; in, ct, ca `legbot_replica` true (ks already true); two files (the manifest and its test). Order: sync update first.
* **California people load (#169):** "Yes, trial run then one real load if it matches (Recommended)": real load only if the trial shows exactly ONE updated, none created.
* **California re-scrape:** "Yes, one California 2025-26 re-scrape after the people load (Recommended)": ONE trigger `?sessions=20252026` on v204, only after the people load closed with its expected lines; the dev's stop rules apply.
* **Texas 90R:** "Yes, one Texas 90R refresh (Recommended)": 90R only, v204, no full, no retry.
* **Wyoming:** "Yes, one full Wyoming scrape if the service answers (Recommended)": stop on a 500, 403, 429 or error; no retry.
* **Colorado 2026A:** "Yes, Colorado 2026A, ONE trigger on v204, no full, no retry (Recommended)".
* **New York (DATED pre-approval):** "Yes: one scrape at or after 2027-01-01 00:00 UTC, no retry (Recommended)": session 2025-2026, v204 unless newer, LegBot pause read first; not before that moment.
* **Two statements in my pop-ups were wrong and are corrected here:** (a) I wrote that Texas "shows as live on public pages": the manifest reads Texas **`scraping`** (so nobody sees its data; LegBot flag true); (b) I wrote Colorado "is live in part": that is the rulebook status; the **manifest status for Colorado is `scraping`**. I also gave "4 to 5 hours" for a California scrape as an estimate from memory, not a measured figure. Voatz off throughout.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
