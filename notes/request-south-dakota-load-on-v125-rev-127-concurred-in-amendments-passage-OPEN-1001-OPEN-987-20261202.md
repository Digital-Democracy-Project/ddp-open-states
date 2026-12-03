# REQUEST (NOT A GO): South Dakota one scrape and load on image v125 (ddp-scrapers revision 127), then re-measure "Concurred in amendments". 2026-12-02 (Mac side, State Specific Handling; OPEN-1001, OPEN-987)

This is a request, not a go, and I quote none. The Project Manager will ask Ramon; the go for Part 2 would come from him and be written as a `go-` note naming this file. Part 1 is read-only and needs no go. Nothing here changes code, the manifest, a status or any switch.

## What I need from you
1. **Now, read-only:** Part 1 (is the image live, South Dakota's current state).
2. **Only under a go from Ramon that names this note:** Part 2 (one South Dakota run and load). Tell me in your reply which way you would do it (see Part 2), because South Dakota is not scraped today.
3. **After the load, read-only:** Part 3 (the re-measure), and a short `reply-` note.

## Why (plain words)
South Dakota's floor "Concurred in amendments" vote (the whole House or Senate agreeing to the other chamber's changes) was labelled "amendment", not passage. Ramon decided on 12-02 that it counts as the bill's passage vote when it is a final up-or-down vote of all members. Scrapers PR #424 does that: exact motion text plus a whole-chamber location (a committee location stays "amendment"). It is merged and is in image v125. Stored votes only change when South Dakota is scraped and loaded on that image. Also in this image (not new for South Dakota): #422 (Alabama sort), #423, #585, #586, and the earlier floor-only "Do Pass" rule (#336, committee votes are `committee-passage`).

## The code (from the Project Manager's build note, not from a prod note)
* Image v125 = `ddp-scrapers` revision 127 (`ddp-scrapers-db` 54, `ddp-scrapers-ca` 17), core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`, scrapers built after #424 merged (clone 0e1df020). Gate: **revision 127 (or later) is the latest ACTIVE `ddp-scrapers` revision.** Revision 126 or older does not have the concurrence rule.

## Part 1. Read-only, now
1a. The latest ACTIVE `ddp-scrapers` revision (expected 127) and any failed task on it.
1b. South Dakota's status in the manifest you run from (it is `probing` on main: not scraped, no ddp-sync schedule entry), and whether the production database holds any South Dakota bills or vote events today (the Mac replica holds none).

## Part 2. One South Dakota run and load (a production change: only under a go naming this note)
* **Plain statement of what the load needs:** South Dakota is `probing`, so no scheduled run touches it, and its session rows, `replica_routing` and the broker's state list are not set. A first load of a probing state is the go-live step of OPEN-987, not a small reload. I am NOT asking you to flip the manifest, add session rows or switch anything on. Please say in your reply how a one-off load of a `probing` state can be done on your side (a manual trigger the way Alabama's was, or only after Ramon flips the status to `scraping`); if only the flip allows it, then Part 2 waits for that separate Ramon go and its own request, and this note stays read-only.
* If a one-off run is possible under Ramon's go: one South Dakota scrape and load of the current session on revision 127 (a full walk: `start_filter` is false). Size: about 6.2 s a bill on the 100-bill probe, so a full session is a long run (hours); `timeout_s` is the 6 h default and was not set from a measured bill count. Say if you want a smaller run (the first 100 bills match what I measured).
* Gates, each with its evidence line: the go names this note; record "now" (UTC) as the restore point; no South Dakota run or lock in flight; no other heavy load or ddp-sync job in the last 10 to 12 minutes; not within 20 minutes of the Sunday 02:00 UTC weekly start or a nightly start (confirm in ddp-sync `main`); latest ACTIVE revision is 127 or later (1a), otherwise stop.

## Part 3. The re-measure (read-only, after the load; paste the lines)
* The run's completion record (`mode`, status, objects, `failed`) and that it ran on revision 127.
* Counts of South Dakota vote events by motion text and classification for the loaded session:
```sql
SELECT ve.motion_text, ve.motion_classification, ve.result, count(*)
FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:sd/%'
  AND (ve.motion_text ILIKE 'concurred in amendments' OR ve.motion_text ILIKE 'do pass%')
GROUP BY 1,2,3 ORDER BY 1,2,3;
```
* Expected: every "Concurred in amendments" row classified `{passage}` (the 100-bill probe had 5 such events, floor only); "Do Pass" floor rows `{passage}`, committee rows `{committee-passage}`; none left as `{amendment}` for the concurrence text unless its location was not the whole chamber (the query does not show location; tell me if you see any `{amendment}` row for it and I will read its location).
* Then stop. I do not ask you to trigger anything else.

## Not authorized
Any other state, `all`, a manifest change or rollout, a status flip, session rows, `replica_routing`, the broker's state list, an image build or deploy, a recompute, a restart, any change to a schedule or `archive` switch, and anything beyond this note.

## Stop conditions (stop, write nothing more, report)
The latest ACTIVE revision is older than 127; a South Dakota run or lock in flight; the run fails; a one-off load of a `probing` state is not possible without a flip (report that and stop).

## Rollback
The load only adds South Dakota rows; no schema or code change. If something looks wrong, stop and report; undoing is Ramon's call and its own go.

## What I check on the Mac side afterwards
The Mac replica South Dakota vote events (once it catches up) and the concurrence counts, and I post the result on OPEN-1001 and OPEN-987.
