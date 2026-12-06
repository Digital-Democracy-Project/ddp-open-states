# REQUEST (NOT A GO): one bounded manual scrape-and-load of the 2027 session for each of AZ, UT, OK, MO, ME, one state at a time, in that order (Ramon 12-05: "MLX is idle now, so if we have some 2027 pre-filed bills ready, please ask the prod agent to kick off manual scrapes of those sessions"; OPEN-1266, OPEN-146; Onboard New States, 2026-12-05 night). Posted on ddp-open-states ops-handoff at the PM's instruction (the PM's go note, quoting Ramon, comes later).

**This note is a request, not a go.** Nothing starts until the PM writes a go note that names the part (state) and quotes Ramon's own word. Each part is its own go: a go for AZ is not a go for UT. Ramon's 12-05 sentence is a wish to start early; it names no state and no command, so it is not yet a go for any part.

## Why a manual one-session run (plain words)
The weekly run passes no session, and the scraper's own rule (openstates-core `update.py`: "no session provided, using active sessions") then scrapes only sessions marked `active: True`. All five 2027 entries are `active: False` today (AZ flips by date on 2027-01-11; the others are switched on by a PR later). So the weekly run will not read 2027 until the `active` flip is rolled out. A trigger that NAMES the session reads it now. Naming works for an inactive session: the scraper only needs the code to be in the scraper's `legislative_sessions` list (checked in core `update.py`; the `active` flag only matters when no session is named).

## Verified facts (read from origin/main on 12-05; "merged" is not "live": see Gate A)
* **Route:** `POST /ddp-sync/v1/trigger/openstates-scrape/<st>?sessions=<code>` (ddp-sync `triggers.py`, `trigger_openstates_scrape`; RUNBOOK uses `http://localhost:8001/ddp-sync/v1/trigger/...` with `X-API-Key`). Lowercase state. Answers 202 `{"status":"started","target":"<st>","sessions":["<code>"]}`; the outcome is only in the ddp-sync log and the status record `openstates_scrape_<st>`, never in the HTTP answer.
* **Parameter:** `sessions=` (plural), comma-separated, each entry a session code with optional `key=value` scraper arguments. Pass exactly ONE code and no arguments. `start`, `full`, `session` are refused words (400). Codes with letters/digits/`_.-` only.
* **`full=true` is NOT needed and NOT authorized here.** The 2027 session has no watermark in the scraper memory, so the first collect is a full read by itself (`cloud_collector.py`: mode is incremental only when a watermark exists). `full=true` only matters for a re-read (SD third read was that). Do not add it.
* **What a named-session trigger does:** the scheduler's own pipeline for that one session: collect on Fargate, load, then the broker signals (both `enabled: False` in `sync_schedule.yaml`), the unmatched-voter check, and ONE whole-state archive (it archives whatever documents of the STATE are not yet archived, not only 2027), then the LegBot hand-off. There is no retry: `scrape_retry` is enabled globally but the manifest `scrape.retry` is false for all five.
* **409 rules:** (1) the state's pipeline lock is held (a scheduled run, manual scrape or manual archive is in progress): answers 409 "a run for <st> is in progress"; (2) a state whose manifest status is `scraping`, `validating` or `archived` and has 0 current legislators in production (or an unreadable count): 409 with the reason (OK is `scraping`: this applies to OK). **Do not add `skip_people_check=true`;** if OK answers 409, stop and report. `live` states (AZ, UT, MO, ME) are not people-checked. 404 for a state the manifest does not scrape; 400 for a bad entry.
* **Manifest status (ddp-open-states origin/main `55db76d`):** AZ live, UT live, OK scraping, MO live, ME live; IA scraping; TN probing. Probing/paused are refused by the trigger (404); none of the five is. `cloud_path` true for all five.
* **Silence rule:** `stall_seconds: 2700` (45 min) in `sync_schedule.yaml`: a Fargate run whose CloudWatch log stream is quiet for 45 minutes is stopped and alerted; a run that keeps logging is never stopped for length (an alert at `max_wait_seconds` 43200, then it keeps waiting). Manifest `fargate_max_wait_s` is null for all five (shared ceiling). The load has its own ceiling `load_timeout_seconds` 7200; a stopped load is one database transaction and leaves nothing behind.
* **Session codes (scrapers fork origin/main `e7f957c5`, each in `legislative_sessions`):**

| State | Pass exactly | Entry | Dates in the entry | Expected on the legislature's site (Ramon's relay, not read by me) |
|---|---|---|---|---|
| AZ | `58th-1st-regular` | "58th Legislature - First Regular Session", azleg session id 131 | 2027-01-11 to 2027-06-30 (end is a TODO placeholder; sine die unknown) | 35 measures |
| UT | `2027` (NOT 2027GS) | "2027 General Session" | 2027-01-19 to 2027-03-05 (le.utah.gov text quoted in the entry) | 45 |
| OK | `2027` | "2027 Regular Session" | 2027-02-01 to 2027-05-28 (start from the constitution by search results only; the entry says so) | about 30 |
| MO | `2027` | "2027 Regular Session" | 2027-01-06 to 2027-05-30 (constitutional adjournment) | House 408 (Senate count not given) |
| ME | `133R1` | "133rd Legislature, First Regular Session" | 2026-12-02 to 2027-06-16 (statutory adjournment) | 1 |

* **The AZ code is the identifier, not the year.** `sessions=2027` for AZ would be refused by the scraper. AZ and UT 2027 end dates: AZ is a placeholder, UT is the legislature's own line.
* **Not ready, not in this request:** IA (its scraper reads pre-filed bills only for the active session: needs the `active` flip first; entry `2027` exists, `active: False`); TN (manifest probing, no 115th-General-Assembly row).

## Gate A: the image must carry the 2027 entries (check before Part 1)
**Correction 12-05 night (PM):** the registered image is **v138 = `ddp-scrapers:139`, `ddp-scrapers-db:66`, `ddp-scrapers-ca:29`**, built 12-05 05:35Z at core `7b07f705` and scrapers `042a6d8a69d2511d92000b3499178532dc919bee` (PM registration note `0cbf0e1d`; the earlier v134 = revision 136 in your `bec0664` was before it). The 2027 entries for MO and ME arrived in scrapers commit `0a80c7be1812c8dd8a16ea41d57a3825cdfaedf2` (OPEN-1266, merged 12-03 22:11Z): **verified by the Mac side: that commit is an ancestor of `042a6d8a` (GitHub compare: `042a6d8a` is 24 commits ahead, 0 behind), so v138 carries the MO and ME 2027 entries.** The PM's v139 (core `5ad51e84`, scrapers `e7f957c5`, which is 28 commits ahead of `0a80c7be1`) is built but not registered; if it is registered before a part runs, it carries them too.

## Gates before EVERY part (read-only; report each as one line; any failure: stop that part, do not retry, do not skip ahead)
1. Code is what I said (Gate A).
2. **Nothing in flight:** ECS cluster `ddp-scrapers` has 0 running tasks; no ddp-sync pipeline `starting` without a `done` since the last restart; the state's own status record is not `running`.
3. **Not Sunday 02:00 to 04:30 UTC**, and not within 10 minutes before or after any scheduled start: Sunday weekly starts 02:00 (IA, OK, ME, MO, default), patch refresh 01:00, fork check 01:30, people pull 03:00, drift check 06:20, people refresh Sunday 10:00, WA 02:30, UT Tuesday 12:00, AZ Wednesday 12:00. The state's own weekly run on 12-06 02:00Z (OK, ME, MO) must have finished and logged `pipeline: done` before its part (the 409 lock would refuse otherwise; do not work around it). The first part must start after the Sunday 02:00 weekly cluster is finished.
4. **No ddp-sync job in the last 10 to 12 minutes** (log read).
5. **One state at a time, one run per state, no retry.** The next part starts only after the previous part's `pipeline: done` line AND my reply-verified note (or the PM's written word to go on). A failed or cut part ends the whole series until the PM says otherwise.
6. **Restore point:** record "now" (UTC) per part (you cannot read RDS latest restorable time).
7. **Baseline counts** (Mac replica, port 5433, `openstates_rds_repl_20260911` via the production checkout's venv env, read only, never print the connection string): bills in the 2027 session for the state, and in the state's other sessions:
   `SELECT s.identifier, count(b.id) FROM opencivicdata_legislativesession s JOIN opencivicdata_jurisdiction j ON j.id = s.jurisdiction_id LEFT JOIN opencivicdata_bill b ON b.legislative_session_id = s.id WHERE j.id = 'ocd-jurisdiction/country:us/state:<st>/government' GROUP BY s.identifier ORDER BY s.identifier;`
   Expect the 2027 row absent or 0 before the run. I could not measure it here (no read of the replica from this session): "not verified".
8. **Input check:** the Mac-side checkout the host runs on is not required; the run reads only the image. Do NOT pull or change any checkout for this.

## Parts (each under its own go; the exact call is the same shape)
Call, per part (replace `<st>`, `<code>`):
`curl -X POST "http://localhost:8001/ddp-sync/v1/trigger/openstates-scrape/<st>?sessions=<code>" -H "X-API-Key: <ddp-sync-api-key>"` (key never printed). One call. Expect 202 and the body above. Any other answer: report it and stop.

After the 202, watch the ddp-sync log for that run only until `openstates_pipeline: done` and report these lines: the cloud scrape launch (task, task-definition revision it reports: expect revision 139 for the scrape and 66 for the load on v138), bills found, bills new/changed, any 403/429/refusal/timeout line, the load result, `unmatched_voter` result, the archive result, the `archiver_triggered_legbot_*` line, and the final `done` line (`status`, `sessions=1`, `failed`). If the run goes 45 minutes without a log line, ddp-sync stops it itself: report that and stop; do not start another.

1. **Part 1, Arizona: `sessions=58th-1st-regular`.** Expect about 35 bills (a wide miss either way: stop and report). Manifest `legbot_replica: true`, `replica_routing: true`.
2. **Part 2, Utah: `sessions=2027`.** Expect about 45. `legbot_replica: true`, `replica_routing: true`. UT has `session_list_attempts: 3` (the scraper re-reads the session menu up to 3 times, normal).
3. **Part 3, Oklahoma: `sessions=2027`.** Expect about 30. Status `scraping`: the people check applies (409 if 0 legislators: stop, no override). `legbot_replica: false`, `replica_routing: false`, `load_on_fargate: false` (the manifest says the load step does not run on Fargate for OK; report where it ran).
4. **Part 4, Missouri: `sessions=2027`.** Expect House 408 (the Senate may add more; report both chambers' counts). `legbot_replica: true`, `replica_routing: true`. Needs Gate A.
5. **Part 5, Maine: `sessions=133R1`.** Expect 1 bill. `legbot_replica: false`, `replica_routing: false`, `load_on_fargate: false`. Needs Gate A. The entry says it is switched off until the LawMakerWeb LegSession menu lists "133rd Legislature" (not checked 12-03): if the site does not list it the scraper can fail or return 0: that is an honest result, report it, no retry.

## What the run does to LegBot (honest)
* After the load, ONE archive per run, then `resolve_touched_sessions` finds the state's sessions with documents updated since the archive started (scan limit 500 bills) and hands each such session to LegBot (`legbot_scrape_completion_trigger_*`; the per-run bill limit `legbot_scrape_completion_trigger_limit` is unset by default: no cap in code; the host's `.env` value is not known to me: report it if you can read it without printing other values).
* **AZ and UT (`legbot_replica` true):** the hand-off can fire. At most the bills of the 2027 session that got documents in this run: about 35 (AZ) and about 45 (UT) (only bills with a document are processed), plus any 2026 bill whose newly archived document appears in the same archive (the archive is state-wide, so a 2026 session could appear on the `archiver_triggered_legbot_*` line: then LegBot would also take those). Report the exact session code(s) the line names.
* **MO (`legbot_replica` true):** same, at most about 408 House bills plus Senate ones with documents. Pre-filed bills mostly have a text document each, so MO is the largest hand-off in this list (hours of LegBot work if all are taken). Ramon's goal is early processing with MLX idle; the PM should confirm that load is wanted before the MO go.
* **OK and ME (`legbot_replica` false):** no hand-off at all (log line `archiver_triggered_legbot_skipped_legbot_replica_off`). LegBot does not process their 2027 bills until the manifest flag is switched on (ME has its own pending manifest request).
* Stage 3 (per-bill post-LegBot work): not applicable yet; nothing here starts it.

## Rollback and honest risks
* **Rollback: none needed and none offered.** The load is additive (new session row and its bills, actions, versions, documents), not a change to existing data; nothing is deleted. A cut load leaves nothing because it is one transaction.
* What a bad run could leave: (a) a session row with too few bills (a partial or refused read); the next full read fills it; (b) the 2027 `LegislativeSession` row in RDS with the entry's placeholder or unverified dates (AZ end 2027-06-30 is a placeholder; OK start/end not read directly; ME/MO ends are statutory/constitutional adjournments). Those dates are the scrapers' entries, not something this run decides; (c) duplicate rows are not expected: the loader matches by session and identifier, the manifest `scrape.session_arg` is null (the OPEN-24 fallback rule concerns runs with NO named session in VA/UT multi-session scraping; a named session avoids it), and the Fargate lock is per source; (d) the state's watermark for the 2027 session gets written, so the later weekly run reads it incrementally (intended); (e) the whole-state archive and LegBot hand-off above are NOT undone by anything.
* The broker (`LegislativeSession` rows for 2027) is a separate piece: nothing here creates them (`broker_bill_event_signal` is off). New bills reach the website only through the broker side, which is not part of this request.

## Not authorized
Any other state (IA and TN are not ready; no `usa`, no CA); a retry, a second call, or `full=true`, `skip_people_check=true`, any `start=` or extra scraper argument; a trigger without `sessions=`; any archive trigger or LegBot trigger by hand; a rollout, rebuild, image build or task-definition change; a manifest, `sync_schedule.yaml` or `.env` change; the `active` flip or any scrapers/core change; a restart; any run inside the Sunday 02:00 to 04:30 UTC window; starting a part before the previous one is reported; any recompute or Stage 3 step; any value, address, ARN or key in the reply.

## What I check on the Mac side afterwards (per part)
Replica counts for the state's 2027 session within 2 of the legislature's own count (AZ 35, UT 45, OK ~30, MO House 408 plus the Senate, ME 1) and the other sessions' counts unchanged from the baseline; the 2027 session row exists with the expected dates; documents archived for the new bills; the `archiver_triggered_legbot_*` line and LegBot's bill list for that state (AZ/UT/MO only: sessions named must be the 2027 code, and any other session on the line is reported to the PM); no 403/429 lines; Stage 3 not applicable yet. I will post a reply-verified note per part; the next part waits for it.

## What I need from you (ordered)
0. Gate A: confirm the registered image is v138 (`ddp-scrapers:139`) and that nothing newer is registered; the MO and ME 2027 entries are in it (verified Mac side, see the correction above: read-only confirmation only).
1. Part 1 (AZ) under its go, then report and stop.
2. Part 2 (UT) under its own go; 3. Part 3 (OK); 4. Part 4 (MO, after the PM confirms the LegBot load); 5. Part 5 (ME).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
