# GO RELAY for the production agent (the PM session relays Ramon's own go): rebuild api-v3, then ddp-sync, on core 868da7a4, 2026-12-12

**Ramon's own words (12-12 ~05:25 UTC host clock, /go pop-up "PRODUCTION: update the data service and ddp-sync to the new core (868da7a4)", in the PM session). He first asked "is this on the mac or ec2?" and was told: production's EC2 host (the Mac copy is a separate step the PM does itself). His answer: "yes, go now. scrapers are not affected".** The prod agent still acts only on his words in ITS session: this note is context, not his go.

**Approved (as he said it):** the same two-part release as the earlier core releases (request ddp-open-states `7dfae91b` is the model for the parts, gates, tags, drift check and reads): core `868da7a4a2cfbc6747a17aa7ec97546688d5e0eb` (the core of image v190, facts note `6dccf4c9`) on **Part 1** (api-v3, core-only rebuild) first, read back OK, then **Part 2** (ddp-sync). He said now: the running v190 scrapes (Kansas, Vermont, Massachusetts, Connecticut) do NOT by themselves block it; they run on Fargate.

**Why:** `check-core-pin-drift` fails until the data service and ddp-sync match core 868da7a4; the label fixes and the Illinois header cleaner / Kansas version order are in this core.

**NOT approved:** any recompute, scrape, image launch or re-import; any other core sha; a rebuild at another sha; changing the code checkouts (core-only, as in `7dfae91b`; if the drift check demands a checkout change, STOP and report); Voatz (stays OFF).

**Gates:** the prod agent's own gates stay: nothing in a step that a restart would cut (a load or an archive in flight that ddp-sync cannot resume: your check), not Sunday 02:00 to 04:30 UTC, not within 20 minutes of the nightlies (WA 02:30, USA 03:00, PA 04:00), not the weekly 12:00 slots, avoid the broker chain 05:00 to 07:10; tags before each swap. **STOP and report** on any failed gate or check; rollback only on a failed gate, by the saved tags. Please report the drift-check result and the in-flight runs you saw.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
