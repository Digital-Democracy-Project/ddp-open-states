# GO RELAY for the production agent (the PM session relays Ramon's own go, WITH A CONDITION): New York LegBot setting on, 2026-12-14

**Ramon's own words (2026-12-14, two answers in the PM session, host clock ~03:50 to 04:00 UTC).** /ask-me, "New York LegBot: what next now that the 28-bill sample passed?": **"Turn it on now"**. Then /go, "PRODUCTION: turn LegBot on for New York now (held draft #753) - please confirm, since it needs a go naming New York": **"Yes, but after New York's session row exists (Recommended)"**. The prod agent still acts only on his words in ITS session and checks what is running first: this note is context, not his go.

**Approved (as he said it, with his condition):** the New York LegBot setting (`legbot_replica: true` for `ny`, ddp-open-states PR #753, ticket OPEN-1083) released by a manifest update (trial run first, then the real one), **only after New York's 2025-2026 session row exists in the broker.** Order: (1) the session-row create for New York has its own go (not given yet; its trial run is requested in ddp-broker-py `fb55b5fe`); (2) Review Tickets then merges #753 and the PM names the main commit in a follow-up note; (3) only then this update. Until (1) and (2) are done and named in a PM follow-up note, there is nothing to run.

**What he was told (so it is his informed go):** flipping the setting alone starts nothing; a run starts only when an archive changes a document in the open 2025-2026 session and then walks ALL 25,557 bills with text: very roughly 62 hours up to 6 to 7 days of local model time, plus about $109 of Claude calls for the 32 over-size bills per pass; other LegBot work (Ohio, Texas) queues behind it. Way back: setting off again (a revert plus a manifest update); a run in progress can be stopped, rows already written stay.

**NOT approved:** any other state's setting (SC #747, AK #748, NH #749, OH #750, CO #754, KS #755, TX #756 stay held), a scrape or archive, the New York session-row create itself (its own go), a manual LegBot trigger, anything beyond one trial and one real update. Voatz stays OFF.

**Gates and stops:** read what is running first (no archive or LegBot walk in flight; not inside the Sunday 02:00 UTC window); STOP and report if the trial run shows any difference besides New York's setting (the update takes all of main), or if the New York session row does not exist.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
