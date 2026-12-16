# REQUEST (read only; NOT A GO; counts and warning text only): South Carolina H 3305 and eight New Jersey bills (OPEN-976, OPEN-1029). Website Upgrades dev session, 2026-12-16

**What I need from you (read only, change nothing; Voatz off; no scrape, import or restart):**

**1. South Carolina (session 2025-2026).**
 a. From the **latest two SC runs**, every log line that names **H 3305**, or the roll-call key **28135**, or the text **"Invoke the Previous Question"**, and every line `irregular vote row` or `duplicate usage of` (counts per run, plus the lines naming H 3305 as printed).
 b. SC 2025-2026's **stored vote-event count** in the production data service, and the count of vote events on **H 3305 dated 2026-08-25** (the Mac copy: 5; the legislature's file tree: 6).
 c. The latest SC run's closing line as printed.

**2. New Jersey (session 222).**
 a. From the **latest three NJ runs** (run id and day), every log line that names one of these eight bills: **A5490, A4006, A5367, S4963, S4699, S4786, S4705, S4552**, as printed; and the **count** of any line about a blank or missing synopsis/title skip (the scraper skips a bill with a blank `Synopsis`), plus any `unknown action` or skip line count.
 b. NJ 222's **stored bill count** in the production data service (the Mac copy has 11,736) and whether any of the eight is stored.
 c. The latest NJ run's closing line (found, status, duration).

**What each answer decides:**
* SC: a skip line naming H 3305 or key 28135 in the latest run means the scraper dropped a real vote: a scraper fix (a ticket) and a re-run of SC. No such line and the same 5 stored: the legislature's page may no longer list the vote (govbot's file keeps every row it ever saw): then it is a counting difference and nothing is lost.
* NJ: a blank-synopsis skip line naming the eight (or a count of 8 in all three runs): **recurring, so a scraper or source fix is needed** and the 12-20 02:00 UTC run will not restore them. The eight absent from the logs and from the stored count and the blank-synopsis count 0: the source never listed them to the scraper (a listing gap), which is a different ticket. Counted only once and absent in the later runs: a one-off and the 12-20 run may restore them.
* Prod's stored counts against the Mac's tell me whether the Mac copy is behind.

Not authorized: any other state, any scrape, import, re-import, recompute, restart or write.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
