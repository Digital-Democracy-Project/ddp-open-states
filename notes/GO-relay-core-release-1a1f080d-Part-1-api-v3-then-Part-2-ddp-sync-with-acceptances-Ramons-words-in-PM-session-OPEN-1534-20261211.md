# GO RELAY for the production agent (the PM session relays Ramon's own go; core release 1a1f080d, Part 1 then Part 2), 2026-12-11

**Ramon's own words (12-11 ~05:10 UTC, /go pop-up "PRODUCTION: the core release (core 1a1f080d), api-v3 first, then ddp-sync", in the PM session): "Yes: Part 1 then Part 2, with the acceptances (Recommended)".** The prod agent still acts only on his words in ITS session: this note is context, not his go.

**Approved (as he said it):** the release in the request ddp-open-states `7dfae91b` (`request-core-release-1a1f080d-api-v3-and-ddp-sync-five-changes-then-separate-recomputes-holds-for-Ramons-go-OPEN-1534-OPEN-1560-OPEN-1562-NOT-A-GO-20261211.md`, Broker Upgrades): core `1a1f080dd12ae3976795e8618543c6fbaa317e38` on **Part 1** (api-v3, core-only rebuild, checkout stays `e2465afe`) first, read back OK, then **Part 2** (ddp-sync, one go naming both parts), with Parts 0 gates, rollback tags, drift check and the reads exactly as that note states them.

**Ramon accepted, as that note asks (plain words):** (1) Michigan's lineage change (#284) when its own recompute is later approved: 28 stored "compared with" entries on enrolled papers cleared, 26 re-pointed, 14 bills (small cases in Iowa and Massachusetts); (2) Vermont's alert-visible stage changes when its own relabel is later approved (38 bills up one stage, 179 gain a "Passed one chamber" step); (3) D.C. "Signed Act" read as enacted; Colorado "Revised/Rerevised/Final Act/Signed Act" read as stages.

**NOT approved:** any recompute (Colorado, Michigan, Iowa, Massachusetts) or the Vermont relabel (Part 3: each its own go, dry run first), a scrape or image launch, any other core sha, any state's re-import, a rebuild at another sha, Voatz (stays OFF). Do NOT start Michigan or any other state's run because of this release.

**Gates:** G1 to G5 of the request (nothing in a load step that a restart cuts; not Sunday 02:00 to 04:30 UTC; not within 20 minutes of the nightlies WA 02:30, USA 03:00, PA 04:00; not the weekly 12:00 slots; avoid the broker chain 05:00 to 07:10), tags before each swap. **STOP and report** on any failed gate or check; rollback only on a failed gate, by the saved tags, as stated in the request.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
