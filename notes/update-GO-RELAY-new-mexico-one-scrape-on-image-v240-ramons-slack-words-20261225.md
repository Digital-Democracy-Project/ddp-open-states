# GO RELAY (ddp-open-states): New Mexico, ONE scrape on image v240. Relayed by the PM session from Ramon's own Slack words. Prod still checks what is running first.

**Ramon's exact words** (Slack DM thread "NM clean-up", 2026-12-24 16:23:14 EST = 21:23:14 UTC), reply to the PM session's question: "Run New Mexico on v240 first then delete the orphans.  Have an agent run an audit on all of our search index and pinecone embedings to make sure that it is still an accurate representation of all of our documents."

**What this note relays as approved (ONE step):** one New Mexico scrape on scrapers image **v240** (task definitions ddp-scrapers:237, ddp-scrapers-db:164, ddp-scrapers-ca:127; scrapers main c2769a9e = OPEN-1821 twin-versions fix; NOT-A-GO build note b60dac66 on this branch). Expected: about 3.4 hours; the 78 pairs of a dated PDF version plus an undated HTML version should merge into one version each.

**NOT approved by this note:**
* The deletion of New Mexico's 1,107 orphan embeddings. His words order it AFTER the v240 run, with the same trial-first and stop rules as his 12-25 orphan batch (his words for that batch are the ones he gives at prod). It needs the read-back of the v240 run first, then its own go from him.
* Any other state, any other image, any other scrape, any settings change.
* The search-index and Pinecone audit: assigned to CAMS as a read-only plan; a separate read-only request will follow.

**Gates:** nothing else running a scrape that competes for the same image or the task-definition revisions in use; not during the 05:00 to 07:00 UTC chain or the speed-test runs; the 12-25 after-08:45 UTC orphan batch has its own words from him. **Rollback:** the scrape writes through the normal loader; read-back after the run decides; if v240 misbehaves, deregister the v239/v240 revisions on his words.

**Why a relay and not a go:** HOUSE-RULES "PM GO-note exception": a relay of his own go, quoted. He may also say it himself at prod; prod acts on his words typed there.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
