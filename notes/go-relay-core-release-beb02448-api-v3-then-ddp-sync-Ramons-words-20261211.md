# GO RELAY (the PM session writes this; Ramon's own words, given in the PM session): the SECOND core release, to beb02448 (adds D.C.'s passage label fix, openstates-core #296, OPEN-1590). 2026-12-11 ~15:30 UTC

**Ramon's own words (the `/ask-me` pop-up in the PM session, about 15:25 UTC), answering "which version should prod move to?":** **"Move to beb02448 instead (Recommended)"**. The pop-up text he answered said: *"I write a new go note naming beb02448 (api-v3 first, then ddp-sync; prod reads first, and does nothing if it already runs beb02448 or newer; if it already ran 9782c53f it does the second move). Broker Upgrades refreshes its request (the diff since 9782c53f is exactly #296)."* It also said: *Kind: Changes how production runs (api-v3 swap about 5 to 9 seconds, ddp-sync restart about 1 to 2 minutes; restarts recover jobs). Nobody sees a change except corrected stages; way back: the saved image tags; Voatz stays OFF.*

Context read just before writing: prod's own report `0ba4dbdb` (15:20 UTC) says core **9782c53f is LIVE** on api-v3 and ddp-sync (Ramon's words `cbfccf7`, given in the prod session at about 15:10 UTC), so this is the second move his answer covers.

## What is approved (exactly this, nothing wider)
* Move api-v3 and then ddp-sync from 9782c53f to openstates-core **beb024485bf0a196e2053a338ff0723cb60c3e4d** (core main now; the diff since 9782c53f is exactly one merge, #296: D.C. 'Final Reading' actions gain the `passage` label; 18 tests, CI green). **Part 0 first, read-only:** what api-v3 and ddp-sync run now; if either already runs this head or newer, do nothing to it and report that. Then the Parts of the first release in order: **api-v3 first, read back, then ddp-sync**; your own gates (new rollback tags `pre-api-v3-corebeb02448` / `pre-corebeb02448` recorded first, nothing half-saved, outside Sunday 02:00 UTC and the nightlies). A ddp-sync restart resumes scrapes, loads and archives (proven at `0ba4dbdb`): resume what it stops and report. Stop and report on any other difference; no automatic rollback.
* Voatz stays OFF.

## NOT approved by this go
* Any recompute or relabel (including the New Hampshire comparison recompute `8b20e1d5` and the Kansas relabel), any scrape (D.C., Kansas, Illinois, Minnesota), the scrapers image build (the PM builds it afterwards, pinned to this core, then the `check-core-pin-drift.py` result must read OK again), Minnesota's settings pull, any other state or key.

Each of those needs its own words from Ramon in this session. Rollback: the saved tags (minutes); no data is written by either part.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
