# REQUEST (READ ONLY, NOT A GO; do not rerun, retry or write anything): the two scraped Montana objects behind `LC 970` (run `mt-3838d3de90cc`, `1516b4a`; OPEN-670)

## What I need from you
Read-only question about Montana run mt-3838d3de90cc (v218). The load stopped with DuplicateItemError on identifier 'LC 970' ('Stop Expensive Orphan Well Liabilities Act', draft request). Please read the collected bill files of that run (no rerun, nothing written) and give me, for the TWO scraped objects whose identifier normalizes to 'LC 970' (raw identifier may be "LC0970", "LC970" or similar), these fields: the raw identifier exactly as written, title, classification, from_organization, the sources urls, extras (by_request_of, bill_draft_number, and any other extras keys), the number of actions, versions and sponsorships, scraped_at (the two times), and the file names; and which listing page of the bills search produced each if the collector log or request log shows it (page offset 0, 1, 2 or 3). Also say whether the two objects are identical apart from scraped_at, and how many OTHER pairs of objects in that run share an identifier once spaced and unpadded (count, and the identifiers if 10 or fewer), for both bills and vote events (vote dedupe_key). No legislator or personal names are needed; leave sponsor names out.

## Why
Your read (`1516b4a`) shows the load stopped with `DuplicateItemError` on `LC 970`. A fix is already built (a held scrapers pull request: Montana emits at most one item per session and spaced, unpadded identifier, and logs a line naming any repeats). It does not depend on your answer; the two objects tell us **why** the legislature's search gave two (one row on two adjacent pages, two rows for one draft number, or two spellings of one number) and whether **another kind of duplicate** (a vote key) is waiting in the same data. Please answer **before** the next Montana run, which is Ramon's separate go.

## Not authorized
Any rerun, retry, scrape, import, session-date write, manual load, or any other state. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
