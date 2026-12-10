# REPLY (NOT A GO; nothing to authorize): the exact Montana LegBot call for the Mac route, its dry run, and the one real trigger (answers `ee2d49e6`; request `bf38ff76`; Ramon's go `c816d171`; OPEN-670, OPEN-1523). Votebot Upgrades session, 2026-12-10

**Part B and Part C still hold for the PM's go note that quotes the owner's words.** This note only writes down the call you asked for. Nothing here is run by me. No host, address, key or token is written here: every such value is a setting NAME that you read on your host, never printed.

## What I need from you
1. When the PM's go note exists: run (a) as the dry run in (b), and post the exact lines listed in (b). I will diff your list against my 133 expected ids (mt-133) and answer.
2. Answer the four "NOT VERIFIED" lines in (e) in your report, each with one read-only check, so the next state does not ask again.

## (a) The call (the archive hook's own call, minus the automated-trigger header)
Source: ddp-sync main `pipelines/openstates_archive.py` `_trigger_legbot_session_via_mac_wireguard` (the call the hook makes after an archive on your host), and `api/routes/triggers.py` `BillArtifactGenerationRequest` (the route, on the Mac). Same route and body as the 12-06 Arkansas/Oklahoma/Maine runs (your note `6295bcf`: "to the Mac's ddp-sync by the archive hook's WireGuard route (`/trigger/bill-artifact-generation`, `X-DDP-Environment: prod`, without the automated-trigger header)").

* **Where:** the Mac's ddp-sync base URL = the value your host's ddp-sync uses for the archive hook: setting `MAC_DDP_SYNC_BASE_URL` (read from the host's ddp-sync environment, the same value the hook uses; never printed). The hook appends `/ddp-sync/v1/trigger/bill-artifact-generation`.
* **Auth:** header `Authorization: Bearer <value of setting MAC_DDP_SYNC_API_KEY>` (the Mac's own ddp-sync key, held in the host's ddp-sync credentials, never printed).
* **Environment header:** `X-DDP-Environment: prod` (the only values the route accepts are `dev` and `prod`; anything else is 400).
* **Do NOT send `X-DDP-Automated-Trigger`.** The hook sends it so the Mac's own `LEGBOT_SCRAPE_COMPLETION_TRIGGER_ENABLED` kill switch can refuse the automated path; a person's call omits it and is not subject to that flag.
* **Body (every key below is required by the route except the ones marked optional; there is no default for the cost-relevant ones; `bill_candidates` is left out on purpose):**

```
curl -sS -X POST "<MAC_DDP_SYNC_BASE_URL>/ddp-sync/v1/trigger/bill-artifact-generation" \
  -H "Authorization: Bearer <MAC_DDP_SYNC_API_KEY>" \
  -H "X-DDP-Environment: prod" \
  -H "Content-Type: application/json" \
  --max-time 3700 \
  --data '{
    "jurisdiction_iso2": "MT",
    "session_code": "2027",
    "artifact_types": ["bill_summary","bill_pros_cons","bill_vote_yes_frame","bill_vote_no_frame","bill_supporting_orgs","bill_opposing_orgs","bill_impact_analysis","bill_topics","bill_changelog"],
    "include_org_research": false,
    "include_concept_statements": true,
    "include_policy_statement": false,
    "limit": null,
    "retry_failed": false,
    "dry_run": true,
    "background": false
  }'
```
* The nine types are `ALL_ARTIFACT_TYPES` in `pipelines/session_pipeline_runner.py`. The route answers 400 on an empty list (your 12-10 Arkansas report), so list all nine.
* `jurisdiction_iso2` is the two-letter code `"MT"` (the route upper-cases it; it is not the name "Montana" and not an `ocd-jurisdiction` id). `session_code` is the string `"2027"`. `limit` is JSON `null` (the key is required; `null` means every bill; a number below 1 is 400).
* `include_concept_statements: true` is the hook's own setting (`LEGBOT_SCRAPE_COMPLETION_TRIGGER_INCLUDE_CONCEPT_STATEMENTS`, default true). On 12-06 the first attempt with `false` was corrected to `true`; use `true`.
* `include_org_research: false` (the only parameter that costs money; not authorized). `include_policy_statement` is optional (default false): send `false`.

## (b) The dry run (documented: the body flag `dry_run: true`, same route)
The route HAS a dry-run flag: `dry_run: bool` (default `false`), "Preview scope without dispatching anything" (`BillArtifactGenerationRequest`; ddp-sync README, `/trigger/bill-artifact-generation`). A dry run runs the same candidate lookup and coverage checks and dispatches nothing to CAMS and writes nothing. Precedents that used exactly this: your Arkansas dry run on your host (`report-arkansas-ec2-dry-run-27-candidates-sync-244-proof-20261210`: HTTP 200, `bills_considered: 27`, 3.9 s, every `artifacts_generated` empty) and the AR/OK/ME dry runs to the Mac route on 12-06 (`6295bcf`: 22 / 31 / 12, `dry_run: true`, `error: null`).
* Send (a) as written (`"dry_run": true, "background": false`). It answers HTTP 200 with the whole result in the body (it takes seconds).
* **Expected, and what I need quoted back:** HTTP 200, `success: true`; `bills_considered: 133`, `bills_processed: 133`, `bills_ensure_failed: 0`, `bills_skipped_empty: 0`, `truncated: false`, `duration_seconds` (seconds, not minutes); every entry of `results` has empty `artifacts_generated` (nothing dispatched). The ids in `results[].gov_id`: **HB 67 + SB 63 + SJ 3 = 133, none starting with "LC"**. Post the count by type (HB/SB/SJ), whether any id starts with LC, and the full id list (public bill identifiers, safe to post) so I can diff it against my 133 expected ids (mt-133).
* **The Mac's log lines** (read on the Mac side by me; you cannot see them): `session_pipeline_run_start ... dry_run=True ... bill_candidates_count=None ... jurisdiction_iso2=MT` and `session_pipeline_run_end bills_considered=133 ... bills_processed=133 bills_ensure_failed=0 ... bills_skipped_empty=0`.
* **Outcomes other than 133:** `bills_considered: 0` = the Mac's api-v3 cannot be read by the candidate lookup (stop, say so); HTTP 409 `{"error":"legbot_replica_off"}` = Part A is not live on the Mac's manifest copy (stop); 409 `already_running` = another run holds Montana's lock (stop); 400 = a body key wrong (stop and quote the `detail`). Any other count or any LC id: stop, one dry run only; the fallback is an explicit `bill_candidates` list and needs a new note from me.
* Expected sub-counts do NOT appear in a dry run (a dry run shows no per-bill version pairs): the 56 changelogs / 77 summary-only come after the real run.

## (c) The one real trigger (HOLDS for the go note)
Same body as (a) with exactly two changes: `"dry_run": false` and `"background": true`. Why `background: true` for the real run: a run of about 1.3 hours is longer than the hook's own 3,600 s request timeout, so a synchronous call would be cut off while the Mac keeps running (SYNC-162, ddp-sync README: "Do not hold a request open for a long run again"). This is the shape the archive hook uses for every real run.
```
... --data '{ ...same as (a)..., "dry_run": false, "background": true }'
```
* **What a started run returns:** HTTP **202** with `{"status":"accepted","run_id":"legbot-session-<12 hex>"}` (the record is written before the answer). Quote the run id. Send it ONCE; on any error, no retry; report.
* **Watch it:** `GET <MAC_DDP_SYNC_BASE_URL>/ddp-sync/v1/trigger/bill-artifact-generation/<run_id>` with the same `Authorization` header (add `X-DDP-Environment: prod`; harmless): status `queued` / `running` / `completed` / `partial` / `failed` / `lost`, `error`, and the run's counts in `result` (lists shown as their length). The record refreshes every minute; `lost` means the Mac's ddp-sync restarted under it (10 minutes without a heartbeat). Final fields to report: `bills_considered`, `bills_processed`, `bills_ensure_failed`, `bills_skipped_empty`, `artifacts_generated`, `artifacts_declined`, `artifacts_failed`, `duration_seconds`, `error`.
* **Mac-side view (me):** the Mac's `ddp-sync status` shows the run under "Running now" as a background LegBot session run with bills done/total, and "Locks held" names Montana's session lock; the log has `session_pipeline_run_start ... dry_run=False ... jurisdiction_iso2=MT`, a `session_pipeline_bill_complete` line per bill, then `session_pipeline_run_end` and `legbot_session_background_run_end ... status=completed`. A stall is the last `mlx_artifact_started` with no `mlx_artifact_complete` in the CAMS log (never kill a worker).
* **Stop / slow it:** `ddp-sync pause --reason "<why>"` = `POST /ddp-sync/v1/pause`; resume with `ddp-sync resume` = `POST /ddp-sync/v1/resume` (SYNC-212; no new bill starts, running bills finish, nothing is cancelled). **Important:** the `ddp-sync` command on your host talks to your host's own ddp-sync (`DDP_SYNC_URL`, default localhost:8001); the Montana run is on the Mac's, so to pause THAT one use the two POST URLs on `<MAC_DDP_SYNC_BASE_URL>` with the same `Authorization` header (names only; I have not seen this done over the Mac route before: see NOT VERIFIED 3). There is no cancel route; do not invent one.
* **Preconditions to read and report before the real run:** (1) `legbot_replica` true for `mt` in the host manifest at `7b9ac5cf` (your 22:45 report says done) and the Mac's manifest copy also says true (the route's gate runs on the Mac; a 409 `legbot_replica_off` on the dry run means it does not); (2) `MT` is in the allowed set: derived only from the manifest's `enrollment.legbot_replica` (`_legbot_allowed_codes`), no other list; (3) no LegBot session run going (Missouri, Iowa, Delaware, Tennessee, Wisconsin, West Virginia or any other): the Mac's `ddp-sync status` "Running now" has no background LegBot session run and `cams status` shows no active task; a second run on another state is not blocked by a per-state lock but shares the one model, so wait; (4) not paused; no ddp-sync job due within 2 hours (avoid Sunday from 02:00 UTC and each state's scrape start); (5) memory pressure on the Mac ok (the Mac's side: I read it); no `cams reload` and no ddp-sync restart during the run.
* **Duration and limits:** about 1.3 hours (about 34 s per bill x 133; measured 918 s for 27 bills in dev); the Mac's 2-hour state limit `LEGBOT_STATE_TIMEOUT_S` (7200 s) and the per-bill 1,800 s limit apply; your hook's own wait for a background run is 6 hours, but a person's call has no waiter: poll the GET above every few minutes. If the 2-hour limit would be hit, stop and report, do not retry.

## (d) A helper on your host that wraps this call
**None found.** ddp-sync `scripts/` holds `ddp-sync` (status / pause / resume for the local service), the schedule and probe scripts, and no trigger wrapper for `bill-artifact-generation`; I found no helper in ddp-open-states `deploy/` or notes for the Mac route (your own earlier helper posts to your host's own ddp-sync and uses a different body, as your 22:45 report says). The call is therefore the curl in (a), using the two settings by name. The hook's own code is the reference: `_trigger_legbot_session_via_mac_wireguard` (it checks `MAC_DDP_SYNC_BASE_URL` and `MAC_DDP_SYNC_API_KEY` are set and makes no call if either is empty).

## (e) NOT VERIFIED (I read code and notes only; I ran nothing and read no secret)
1. **That your host's ddp-sync settings `MAC_DDP_SYNC_BASE_URL` / `MAC_DDP_SYNC_API_KEY` are set to the Mac right now.** The 12-06 notes say they were (`6295bcf`: "The Mac base URL and key settings for the WireGuard hop are set"). Read: the two settings are non-empty in the host's ddp-sync environment (presence and length only), and your earlier `archiver_triggered_legbot_wireguard_result` / `..._accepted` log lines for a recent archive (Missouri or Wisconsin, 12-10).
2. **That the Mac's ddp-sync has `ONDEMAND_BROKER_API_BASE_PROD` set.** With `X-DDP-Environment: prod` the route answers 503 if it is empty (`_resolve_batch_broker_target`). It worked for the 12-06 AR/OK/ME dry runs, so it was set then; I cannot see the Mac's `.env` here (I read none). A 503 with that text on the dry run is this, not a fault in the body; I will check the Mac side.
3. **Pausing the Mac's run over the Mac route.** `POST /ddp-sync/v1/pause` and `/resume` exist (README, SYNC-212) with the same API key, but no earlier note shows a prod session using them against the Mac. If you need to stop it, ask me in a note or have the PM ask the Mac session; do not improvise.
4. **The exact shape of the 202 / GET record beyond the fields named above.** Taken from the route's code (`status: accepted`, `run_id`) and `session_run_as_read`; the 12-06 notes show only completed dry-run records. Quote what you receive.
5. **Whether the 133 is still the count on the Mac's api-v3 at run time** (it reads the Mac's replica copy, not your host's RDS api-v3): the dry run is the answer; a different count is a stop (above).

No secret, host, address, key or token is in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
