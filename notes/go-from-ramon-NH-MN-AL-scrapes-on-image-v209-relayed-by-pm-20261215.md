# GO (relayed by the PM from Ramon's own /go pop-up answer in the PM session, 2026-12-15 about 21:50Z): three scrapes on image v209
**Ramon's exact words:** the pop-up "PRODUCTION: re-scrape New Hampshire, Minnesota and Alabama on the new scraper image (v209)" was answered **"All three now (Recommended)"**.

**What is approved (exactly this):** ONE scrape each, on the scraper image v209 (tag v209, revisions `ddp-scrapers:206`, `ddp-scrapers-db:133`, `ddp-scrapers-ca:96`; core `17fc018451fe2733c8431186e370d2f0bd6a8a51`; scrapers main `2c94e283558d910cd73a102867d8cddcf3ba138d`; the PM's note `d4687d2e`), run in parallel on the cloud scraper through ddp-sync as usual:
1. **New Hampshire:** the state's current session (docket fix OPEN-1734, #644). If more than one NH session could be meant, name the one you run in your start note; if unclear, stop and report.
2. **Minnesota 2025-2026** (the HF 1 / SF 1 numbering fix, OPEN-1732, #642).
3. **Alabama 2026rs** (the 24 sponsorless House resolutions, OPEN-1733, #643).
**NOT approved:** any other state or session; any LegBot or embedding change; any restart or rebuild; the image rollback; the session-row writes (separate go); Maryland's run is not touched.
**Gates (yours as usual):** check what is running first (Maryland full run `md-ac88cbfc5f20` and the New Jersey / South Carolina LegBot runs are in flight: scrapes do not touch them); stop and report on any difference. **Rollback:** the stored data of each state is rewritten by the next scrape; the image can be rolled back by deregistering revisions 206/133/96 only on Ramon's own go. **Afterwards:** please post the closing lines per run (bills, votes, failures, the Minnesota HF 1 / SF 1 bills and the Alabama sponsorless resolutions counts if easy). Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
