# GO RELAY (the PM session writes this; Ramon's own words, given in the PM session): the core release to 9782c53f, api-v3 first, then ddp-sync (OPEN-1586, OPEN-1581, OPEN-1582, OPEN-1573). 2026-12-11 ~14:40 UTC

**Ramon's own words (two `/go` pop-up answers, this session, about 14:35-14:45 UTC):**
1. To the core-release question (core 33730c11, then #295 if merged by then): **"yes, go now"**.
2. To the follow-up on timing and the commit: **"a ddp-sync restart actually does recover scrape/load/archive and the prod agent has proven this now.  however, i think this api-v3 and ddp-sync restart may already be done now on prod"**.
3. To the final question (core now named 9782c53f, prod checks first): **"Yes: core 9782c53f, prod checks first (Recommended)"**. The pop-up he answered said the go is: *api-v3 swap, then ddp-sync restart, to core 9782c53f (33730c11 + #295), and prod FIRST reads what api-v3 and ddp-sync run now: if they already run 9782c53f, nothing is done and prod reports it.*

## What is approved (exactly this, nothing wider)
* Move api-v3 and then ddp-sync from the core they run now to openstates-core **9782c53f1557f81e7a709fc90b84245ec90a40ea** (core main; the diff since 1a1f080d = #292, #293, #294, #295 only: the New Hampshire stage rule, the Kansas Consent Calendar and override labels, the New York resolution-version names). The request with the gates, the Parts and the rollback tags is ddp-open-states `5cb7d1f4` (supersedes the pin in `0300d7c2`; ddp-sync pointer `e9c2c6c`).
* **Part 0 first, read-only:** what api-v3 and ddp-sync run now. **If either already runs 9782c53f (or the same head), do nothing to it and report that;** Ramon thinks the restart may already have happened. If they run an older core, the Parts in `5cb7d1f4` apply in order: **api-v3 first, read back, then ddp-sync**; your own gates (the rollback tags `pre-api-v3-core9782c53f` / `pre-core9782c53f` recorded first, nothing half-saved, outside Sunday 02:00 UTC and the nightlies). Ramon's word on the restart: a ddp-sync restart recovers scrapes, loads and archives (proven), so the earlier wait for the Colorado, New York and Massachusetts runs is not a gate of his; check what is running first, and resume anything the restart stops, as at earlier restarts. Stop and report on any other difference.
* Voatz stays OFF.

## NOT approved by this go
* The New Hampshire comparison recompute (`8b20e1d5`), the Kansas relabel or re-import, any recompute or relabel, any scrape, the scrapers image build (the PM builds that after the core is live, pinned to 9782c53f), Minnesota, D.C., any other state, any other key or version.

Each of those needs its own words from Ramon in this session. Rollback: the saved tags (minutes); no data is written by either part.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
