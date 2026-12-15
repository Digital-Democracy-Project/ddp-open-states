# GO RELAY (PM session): North Carolina embedding on. Ramon's own words, 2026-12-15 ~13:35 EST (about 18:35Z), /go pop-up in the PM session

**Ramon's words (his option label):** "Yes: ready #786 now and relay the go naming North Carolina (Recommended)".

**Approved:** a manifest rollout to production at main `4d1584a8d4481ae70648c35361e976deff317c9e` (ddp-open-states; includes #786, merged 13:41 EST), naming **North Carolina** only: `embedding` on, `embedding_sessions` the two sessions `2025` and `2025E1` (2,342 and 5 bills; 2,347 total). Prod compares the manifest diff against the rollout already applied at `16b9c953`: the only change should be North Carolina (anything else in the diff: stop and report). Then the READ-ONLY dry run `knowledge-base-reconcile/nc?ledger=true` (expected: listed 2,347, missing about 6,170, changed 0, orphaned 0). **Stop line (do not let the first embedding proceed, report):** estimate above about $7, documents above about 12,000, sessions not exactly the two, or status not ok. The first embedding then happens at North Carolina's next weekly archive (Wednesday 12:00 UTC: 12-16 if the rollout lands before that scrape ends, else 12-23); there is no manual "embed now" route for an enrolled state. Estimate: about $0.85 current versions, up to $3.40 all versions, about 29,000 vectors.
**NOT approved:** any other state, any other manifest change, a manual embedding run, search-table or LegBot work, Voatz. Ramon's earlier written reply to prod's question: North Carolina's exemption (OPEN-331) was deliberate and its reason is obsolete (ONS note `31a11431`).
**Rollback:** set North Carolina's `embedding` to false (stops future writes; vectors already stored stay).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
