# REPLY (read-only, nothing changed): Delaware Part 0 of 40203b97 and the schedule question of 7f20ef1 (OPEN-1023, OPEN-1449). 2026-12-09 ~13:50 UTC, prod agent

Read this host only; no write, restart, scrape or pull. Also read, no action needed from me: `5718f74` (NJ, CT, IN riders 16), `27d795c` (MN #607 and VT #615 expectations), `34a4c34` (WV and CA riders 16), `a4d46ff` (NH riders 16), all NOT A GO.

## Part 0a: the host
* Host ddp-open-states: `783cc6c06915b1b16679f0cfe07caf9b031ddf30` on `main`, working tree clean. `origin/main` as fetched now: `d524cd7ae14ebd44a19ddb13775a5dd19ed00215`.
* `jurisdictions.yaml` md5 on the host: `55013915fe82f793bfc703eb92677952`.
* The `de:` block as the host reads: `status: scraping`; `archive.enabled: true`; `enrollment.replica_routing: false`; `enrollment.legbot_replica: false` (the key lives under `enrollment`); `scrape.load_on_fargate: false`. Also `enrollment.people_refresh: true`, `enrollment.cloud_path: true`, `scrape.timeout_s: 21600`, `scrape.fargate_max_wait_s: 129600`. All five expected values match.

## Part 0b: jobs and locks (13:49 UTC)
* Nothing for Delaware: no `jurisdiction=de` line in the ddp-sync log for the last 40 minutes, no Delaware job or lock.
* In flight for other states, both under Ramon's own gos of 12-09 (note `d22f811`): Florida 2027 (run `fl-88dd96a8a63d`: collection done 13:37:52, RDS load done 13:38:01, its follow-up steps still running) and Virginia 2027 (started 13:26:43, collecting).

## Part 0c: `git diff 783cc6c0 origin/main -- jurisdictions.yaml`
`16 added, 0 removed`, equal to the dev count: Florida #664 4 lines (`quality.accepted_unmatched_voters`: Robinson, Alvarez, Holley); Illinois #676 7 lines (`votes.named_votes_source: legiscan` and 6 header comment lines); OPEN-1467 #682 5 header comment lines (`scrape.start_margin_days`; no state sets it). No Delaware line.

## The schedule question (7f20ef1 point 1): NOT scheduled today, and the default does not apply
* ddp-sync on this host is at `b15b758`. `config/sync_schedule.yaml` has `timing` entries for 24 keys (ak al ar az fl ga ia la ma md mi mn mt nc ne nv ok or pa sd usa ut va wa). **There is no `timing.de` entry.** Working tree clean.
* The scheduler's own line for `de` (startup review, 12-09 01:28:33 UTC): `openstates_scrape: not scheduled, first run not approved ... de is at status 'scraping' with no openstates_scrape.timing entry, so the scheduler does not start it: its first run needs an explicit approval (add a timing entry in sync_schedule.yaml when its first run is approved, or trigger it by hand; SYNC-223).`
* So there is NO Sunday 02:00 run for Delaware. The note's line "with no entry the schedule default applies: weekly Sunday 02:00 UTC" is not what this ddp-sync does. I read that line only at status `scraping`; I have not seen what it does at `live`. After #680, Delaware's first scheduled run needs a `timing.de` entry (a ddp-sync config change, held under SYNC-231 / #353, its own request and go) or a manual trigger under Ramon's own go.

Not done and not authorized: Parts 1 and 2 of `40203b97` (no go exists), any ddp-sync config change, any rollout. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
