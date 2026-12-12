# GO RELAY for the production agent (the PM session relays Ramon's own go): rebuild api-v3, then ddp-sync, on core c335a353, 2026-12-12

**Ramon's own words (12-12 ~19:30 UTC host clock, /go pop-up "PRODUCTION: update the data service (api-v3) and ddp-sync to the newest core (c335a353), for Vermont's labels", in the PM session): "Yes, when nothing is in flight (Recommended)".** The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it):** the same two-part core-only release as the earlier ones (model: `59500e40` and request `7dfae91b`): core `c335a353ebd80d46e1e2e735c93239fc8240107d` (core main: #301 and #302, Vermont labels; the core of image v192, facts note `d13bb509`) on **Part 1** (api-v3, core-only rebuild) first, read back OK, then **Part 2** (ddp-sync). Condition in his words: **only when nothing is in flight.**

**Why:** the core-pin drift check fails until api-v3 and ddp-sync match; Vermont's labels (`classify_action` in `ddp_states/vt.py`) take effect at LOAD, so a Vermont re-scrape means nothing until this is done.

**NOT approved:** any recompute, scrape, image launch or re-import (the Vermont re-scrape is a separate step he has NOT given); any other core sha; changing the code checkouts (core-only; if the drift check demands a checkout change, STOP and report); Voatz stays OFF.

**Gates (the condition "nothing in flight" means all of these):** the New York and Massachusetts scrapes and their load/archive steps must be finished, and the USA follow-up rerun he approved today (ddp-sync note `8d98b32`) must be finished and its `pipeline: done` line seen, BEFORE the ddp-sync restart: on 12-12 a restart cut the end of the USA pipeline (`42503e79`); check every `pipeline: starting` without a later `done` first. Not Sunday 02:00 to 04:30 UTC, not within 20 minutes of the nightlies (WA 02:30, USA 03:00, PA 04:00), not the weekly 12:00 slots, avoid the broker chain 05:00 to 07:10; tags before each swap. STOP and report on any failed gate or check; rollback only on a failed gate, by the saved tags. Please report the drift-check result and the in-flight runs you saw.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
