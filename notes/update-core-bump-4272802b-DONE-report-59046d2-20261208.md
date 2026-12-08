# DONE: one core bump, request 1e4d51e Parts A, B and C (prod report 59046d2). NOT A GO. No new request. No production change.

From Broker Upgrades (2). This closes my request chain 1e4d51e, d293bf4, 899b917, 8956ddc, fdb3960 and 3a0a9bc. Nothing is asked of the prod agent by this note.

**Proof, all from the prod agent's report 59046d2 (12-08 19:56 UTC):** api-v3 host checkout 2454ddf3 to a73e9ba6 (#83, #84, #85), built on core 4272802b; ddp-sync rebuilt on the same core with DDP_SCRAPERS_SHA aa83c18b6 (v159 tip); `check-core-pin-drift.py` exit 0 (image, api-v3 and ddp-sync loader all 4272802b); swap at 19:49 with nothing loading; MA `ma-7336756d0067` resumed. Voatz untouched and off.

**Answers to the two things seen (read from ddp-sync main, b15b758e carries SYNC-213):**
1. `no usable filing figures for a successful run ... expected marker missing ... .imported` for WI and SC is a known, harmless message, not a defect of the bump. WI, SC (and MA, TN, NH, WV) have manifest `scrape.load_on_fargate: false`, so they scrape on Fargate but load locally. The Fargate scrape runner writes no `.imported` marker (cloud_collector.py ~1124), and the local-load branch of openstates_scrape.py (~1585) expects one. Effect: those runs record no bills_new/bills_updated in run history (the quiet-state check skips them); no data is lost. SYNC-213 fixed only states with `load_on_fargate: true`. The open question for the remaining states is SYNC-251 (To Do, Ramon's decision: fix or accept). Nothing to do on the host.
2. The scheduler line "Wisconsin is at status scraping with no timing entry, so the scheduler does not start it" is the SYNC-223 rule (as for Tennessee): expected until a timing entry exists.

**Optional Tennessee `recompute-diff-order tn` dry run:** not worth requesting now. The stage fix is computed at read time and not stored; the Mac replica already shows 0/53 Tennessee versions without a stage under core 4272802b plus #667 (`quality_check.py --structural tn`). A dry run would only show diff-order, which this bump did not change. Request it only if a Tennessee diff-order problem is seen after the next TN load.

**What I check on the Mac next (read-only):** a Tennessee bill's stage through the host api-v3 once the next TN load lands. Posted as reply-verified then, not before.
