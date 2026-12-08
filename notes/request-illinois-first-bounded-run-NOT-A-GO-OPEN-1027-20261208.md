# request: Illinois first bounded run, prepared in advance (NOT A GO; holds until Ramon's own go naming Illinois)

**What I need from you:** nothing now. This note is written so that Ramon's go has an exact request to point at. Do NOT run any part of it until a `go-` note quoting Ramon's own words naming Illinois exists. Each part below needs its own go.

**What it does and why (OPEN-1027 Illinois go-live, OPEN-1406 LegiScan names plan, OPEN-1409 people):** Illinois reads bills, status, members, committees, text and vote COUNTS from ILGA's public file repository (Ramon 12-08). Named votes come later from LegiScan, only as names for votes ILGA's pages already gave us as counts, newest dataset wins on disagreement (Ramon 12-08, D2/D3, plan PLAN-illinois-legiscan-named-votes.md, ddp-infra #667). The first bounded run is repository-only: no LegiScan call is part of it.

**Code:** scrapers image v158, task definition revision 155 (the PM checked the image: it carries everything on scrapers main at the 15:53Z build, including OPEN-1396/#489, OPEN-1138, OPEN-1314, OPEN-1386/#480). Core: ddp/main at the time of the run; name the exact commit in the go.

**Parts, in order (each its own go; gates before each write):**
1. People load for `il` (people repo il: 177 files today; OPEN-1409 adds 5 new person files and 3 other_names in a held draft PR: load only after Ramon says to include it). Gates: nothing in flight for il; no ddp-sync job in the last 10 to 12 minutes. Dry run first, report the exact lines, do not commit until a go note.
2. Manifest advance `il` from `probing` to the status Ramon names, ddp-sync cloud lists (`cloud_path.jurisdictions`, `memory_backend_jurisdictions`) and no timing entry (weekly Sunday default). Gate: the host's validator accepts the manifest ("pull first, then the script").
3. ONE bounded first scrape of the 104th General Assembly through ddp-sync (the prod agent cannot launch ECS: the trigger form and window are the prod agent's to state). Avoid Sunday 02:00 UTC and any nightly state's start. Stop and report on any 403/429, timeout or "not found"; no retry.

**Baselines (read-only, on the Mac replica, before part 1):** Illinois bills 0, vote events 0, memberships 0 (measured 12-07/08: the replica holds no Illinois rows).

**Open unknown to read on this run:** whether openstates-core's import REPLACES, CLEARS or MERGES the stored voters of a vote that is re-emitted (the plan requires "replace on re-emit, clear on counts-only, never merge"). The first scrape emits counts-only votes, so what is read is only the counts-only shape; the replace/clear behaviour is tested later in a throwaway database on the Mac before any LegiScan name is attached.

**Not authorized:** any other state, `all`, a refresh, a rescrape, a retry, a recompute, any LegiScan call, any production write not named in an approved part, anything beyond the go's words.

**What I check on the Mac side afterwards (read-only):** replica counts for il (bills, versions with links, vote events and their counts, memberships), `quality_check.py --structural il`, the govbot coverage check, `validate_bill_stages --jurisdictions il`, the 20-bill version-link line of OPEN-1314, then a `reply-verified` note.
