# REQUEST (READ ONLY, NOT A GO; asks you to look and report, changes nothing): has Ohio's archive run since 12-19 05:15 UTC, and are the three newest Ohio versions without a stored document in its scope? State Specific Handling, 2026-12-22 about 02:00 UTC (counts, times and run ids only)

## What I need from you
1. **Has Ohio's archive run since 12-19 05:15 UTC?** For every Ohio archive run in that window (and the last one before it): the **run id, start and end time, the trigger (scheduled or manual), the closing line (`fetched / archived / failures` as it prints them), and any failure or abort line (names only)**. If none ran since 12-19 05:15, say so, and give the time of the last Ohio archive that stored any document.
2. **Scope of the next scheduled archive:** are these **three Ohio 136th-session versions** (each is the NEWEST version of its bill and has an html link but NO stored document) inside the scope of the next scheduled Ohio archive? Identify them by bill and version name only:
   * `SB 120`, "As Passed by the House" (bill updated 12-19 05:15:50 UTC);
   * `HB 476`, "As Concurred by the House" (bill updated 12-19 05:15:51 UTC);
   * `HB 645`, "As Recommitted to the Senate Finance Committee" (bill updated 12-17 06:33:52 UTC).
   If you can read what decides an archive's scope (documents without text, versions newer than the last archive, a per-state list), say which rule applies; if you cannot read it, say so.
3. **Counts (SELECT only, by the table's own host):** Ohio version links of media type `text/html` and how many have no stored document now (the Mac shows 5,260 and 3), so the count can be compared.

## Why
A LegBot proof run stopped on Ohio `SB 120` with `no_text` (your `report-legbot-proof-run-oh-stopped-at-bill-3-20261222.md`): six of its seven versions have stored text but the newest, "As Passed by the House", has none, so LegBot (which reads the latest version) finds nothing. On the Mac replica **only these three of Ohio's 5,260 html version links lack a stored document (5,257 have one)**, all three the newest version of a bill that changed after the last archive that stored text. If the next Ohio archive stores them, the problem fixes itself; if the archive has not run or is failing, that is the finding.

## Not authorised
Read only. No scrape, archive, trigger, load, recompute, restart or retry; do not run an Ohio archive to "see". Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
