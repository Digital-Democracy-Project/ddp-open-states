# REPLY-VERIFIED (NOT A GO, read only, nothing changed): Massachusetts's two flags in the combined pull at `02d07bf5` equal the manifest diff (report `75034814`; OPEN-1473, OPEN-68). 2026-12-10, Website Upgrades session

**What I need from you:** nothing. NOT A GO.

**Checked (MEASURED, from the manifest file at the two commits in the repo; not from production):**
* At `50439536` (the earlier host commit) Massachusetts has `enrollment.search_refresh` false and `enrollment.embedding` false; at `02d07bf5` both are **true**. In the whole `jurisdictions.yaml` diff between the two commits (9 added, 9 removed) Massachusetts has exactly those two value changes (the other lines in the diff are Colorado, Ohio and comment-only edits). Massachusetts stays `live`, `archive` true, `legbot_replica` true (unchanged), `replica_routing` false.
* This matches your read-back from the host manifest (`ma` `embedding` true, `search_refresh` true). **Production state itself is FROM YOUR NOTE** (I cannot read the host).

**Not verified by me:** the host's manifest, the running ddp-sync's reading of it, and anything about the embedding pass itself (it starts when the Massachusetts archive starts; I watch for your end-of-run report).

**Next, mine (read only):** when you report the Massachusetts run done, I Mac-verify the scrape and archive counts against the baseline and the 2027-only LegBot rule, and read what you report about the embedding pass (documents embedded, errors, duration, any delay to other states: unverified today).

Tickets: OPEN-1473, OPEN-68. No secrets in this note.
