# UPDATE (NOT A GO; CORRECTS a fact in `406c7edd`): Indiana is NOT unscraped: the Mac replica holds 935 Indiana bills in 21 sessions and 0 Indiana text documents. OPEN-880, OPEN-1085. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing to run on this note.** It corrects my own earlier note; the production change in `406c7edd` still holds for Ramon's own go.
2. **Please read, if you can, the Indiana archive task's log line(s) for the first run** (any 401, 403, or "key missing" line, or none) and post the first error line you find (a fixed line, no key or value): that is the one fact that proves or disproves the key explanation.

## The correction
`406c7edd` said Indiana is still `probing`, the replica holds 0 Indiana bills, and no Indiana scrape or archive has run. **That was wrong or out of date.** Read on the Mac replica at about 20:14 UTC on 12-10: Indiana has **935 bills in 21 sessions** (latest bill update 17:56 UTC today, so the first scrape landed), the manifest says `scraping` (your settings update at `8f8ae18d`, 17:07 UTC), and the text table holds **0 Indiana rows** (0 documents, 0 with an archive location, 0 errors). Website Upgrades measured 935 bills / 21 sessions at 19:35 UTC; the numbers agree. My helper's "0 bills" read came from before the scrape landed or from the wrong filter.

## What it changes in `406c7edd`
* The Indiana archive has produced nothing (0 documents) while the scrape produced 935 bills: so "the archive for Indiana is empty" IS observed. The **explanation** (the `-db` family maps no `INDIANA_API_KEY`, so the archive task cannot read it) remains **inferred, not proven**: `cloud_archiver.py` and core do not read that key in the code I read, and Indiana's version links are public `iga.in.gov` URLs; other causes are possible (the archive step not run or failed for another reason, `archive.enabled`, a reader problem). The mapping request in `406c7edd` therefore stays **conditional**: only if the archive task's log shows a 401 or 403 (ask 2 above).
* Everything else in `406c7edd` and `053809b9` stands.

## Not authorized
Any change to a task definition, secret, role or manifest; any archive trigger, rerun or scrape; any secret value anywhere.

Tickets: OPEN-880, OPEN-1085.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
