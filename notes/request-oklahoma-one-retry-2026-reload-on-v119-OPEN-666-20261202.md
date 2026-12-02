# REQUEST (NOT A GO): ONE retry of Oklahoma's 2026 reload on the newest image (v119, `ddp-scrapers:121` or newer). 2026-12-02 (Mac side, Onboard New States; OPEN-666, OPEN-887, OPEN-892)

This is a request, not a go, and I quote none. The Project Manager session will write the go note and quote Ramon's words (his pop-up answer of 12-02 was "One retry of the 2026 reload (Recommended)"). Nothing below is run until a go in your session names this file.

## What I need from you
1. **Now, read-only:** Part 0 (which revision is live, baselines, gates). Paste the exact lines.
2. **Only under a go naming this note:** Part 1 (ONE run), then Part 2 (what to record), then Part 3 (read-only checks of the result). One run only.
3. If the run times out or is refused: **stop and report; no second run, no workaround** (Part 4).

## Why (plain words)
Oklahoma's cloud runs have failed three times on the very first request, a connect timeout to `webapps.oklegislature.gov:443` after about 540 s of urllib3 tries (about 9 to 10 minutes per run): `ok-1d84ac39c6ba` (11-24, session 2025; its retry `ok-1dc8b007733e` worked), `ok-7c12e3178e25` (11-25, session 2026), `ok-5af769a2a5ea` (11-25 retry, session 2026), and the 11-28 run (your note `result-oklahoma-probe-run-failed-connect-timeout-20261128`: 641 s, nothing loaded). Ramon 11-28: everything runs from Fargate, nothing from the prod host. Since then:
* **Oklahoma's site has no bot check or WAF** (real-browser and plain-request reads from the Mac, OPEN-666 comments of 12-01); the Mac's own scraper path got 200 in 0.2 to 1.0 s every time. So the failure is the network path or address of the cloud tasks, not a block of our requests.
* **Your read of the three v115 probes (`f87e101`, 12-02 02:25 UTC):** try1 and try2 (started 8 s apart, 20:28:31 and 20:28:39 UTC on 12-01) timed out on the first request (853 s wall clock, 0 responses); **try3, started 11 s after try2 on the same image and code, connected and read 10 bills in 39.7 s (20 of 20 responses 200).** So a cloud run can work, and a single run can still fail at the first connect. The cause (address, time or Oklahoma's side) is not told apart: neither report holds an address.
* **The data wants the reload:** the stored 2026 session (2,754 bills on the Mac replica) is still the 11-23 load, written before the Oklahoma fixes OPEN-687, 704, 727, 755, 790, 802, 872, 884, 885, 892, 904, 1188 (scrapers) and OPEN-788, 914 (core). It is not scored, labelled or text-checked with them until the 2026 session is scraped again.
One retry is Ramon's call (his 11-27 rule was one retry per failure); this is that one retry, on the newest image.

## The code (checked by me from git, not from a prod note)
* Scrapers `2ac6a2717cc969f045190998728a8dac6d821d2e` (v117, `ddp-scrapers:119`) is an ancestor of `f9707f439` (v119, `ddp-scrapers:121` per the Project Manager). Every Oklahoma fix named above is in v117 source (my pass-3 check of 12-02, OPEN-666 comment 26352); the v119 proof read is my request `6e9b3fa`, **not answered when I wrote this**. Core of v117 is `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`.
* The OPEN-892 log lines (the task's outside address and connect time) are in this code; OPEN-904 fixed the first request bypassing them. Your read of the v111 probes found no `PROBE`, `dns:` or `second test:` field in the task logs (`4257abe`), so **do not rely on them being there: read what the task log holds and say what is absent.**
* Oklahoma's manifest entry: `status: scraping`, `cloud_path: true`, `load_on_fargate: false` (the load runs in ddp-sync's own container with its core, `034a1d5c`), `probe_urls: [https://webapps.oklegislature.gov]`, `replica_routing` and `legbot_replica` false.

## Part 0. Read-only, now
0a. **Revision check (this is the gate Ramon named):** report the latest ACTIVE revision of `ddp-scrapers`, `ddp-scrapers-db` and `ddp-scrapers-ca`; it must be **`ddp-scrapers:121` or newer** (expected 121 / 48 / 11). If it is older than 121, or v119's proof read (`6e9b3fa`) is not answered, **do not start Part 1** and tell me.
0b. **Baseline on the production database** (read-only):
```sql
SELECT s.identifier, count(*) bills FROM opencivicdata_bill b
JOIN opencivicdata_legislativesession s ON s.id=b.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ok/%' GROUP BY 1 ORDER BY 1;

SELECT s.identifier, count(*) vote_events,
  count(*) FILTER (WHERE 'passage' = ANY(ve.motion_classification)) passage,
  count(*) FILTER (WHERE coalesce(ve.dedupe_key,'') = '') no_key
FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ok/%' GROUP BY 1 ORDER BY 1;

SELECT s.identifier, count(*) person_votes, count(*) FILTER (WHERE v.voter_id IS NULL) unmatched
FROM opencivicdata_personvote v JOIN opencivicdata_voteevent ve ON ve.id=v.vote_event_id
JOIN opencivicdata_legislativesession s ON s.id=ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:ok/%' GROUP BY 1 ORDER BY 1;
```
**What I read on the Mac replica today (12-02, not production; your numbers win, tell me any difference):**
| Session | bills | vote events | `passage` | key-less | person votes | unmatched |
|---|---|---|---|---|---|---|
| 2025 | 3,252 | 4,612 | 1,758 | 0 | 174,617 | 0 |
| 2026 | 2,754 | 4,154 | 1,534 | 0 | 156,570 | 0 |
(Last bill update in 2026: 11-23 00:58 UTC; in 2025: 11-23 20:50 UTC. The 11-25 pass lines read 4,613 vote events and 174,664 person votes in 2025; the replica's 2025 now differs by 1 and 47: **not explained here, not measured on production**.)
0c. **Gates** (all must hold before Part 1; say which fail):
* **Nothing in flight for Oklahoma** (a state has one run at a time; a manual trigger while it runs answers 409; check the pipeline lock), no ddp-sync job in the last 10 to 12 minutes, no ddp-sync restart or rebuild going.
* **One heavy load at a time:** no other state's first load or rescrape load running (the Montana rescrape and the Minnesota first load have their own gos: do not overlap either).
* **Not within Sunday 02:00 UTC** (weekly start) and not so that the run begins at a nightly start (WA 02:30, USA 03:00, PA 04:00; confirm in ddp-sync `main`).
* Record **now** (UTC) as the restore point (you cannot read the RDS latest restorable time).

## Part 1. The retry (a production step: only under a go naming this note)
* Trigger as on 11-25: `POST /ddp-sync/v1/trigger/openstates-scrape/ok?full=true&sessions=2026` (**one run, session 2026 only**: 2025 is loaded and is not part of this request). Check the answer is 202 with `"full": true`, then `describe-tasks`: the launched task must show **`ddp-scrapers:121` or newer**; if it shows an older revision, report it and stop (the run is already launched: do not stop the task, do not start another).
* Do not change the user agent, pacing, retries or address; do not rotate addresses; no certificate exception; nothing from the prod host's own address (Ramon 11-28).

## Part 2. What to record (read what you can; say "cannot read" for the rest)
* Run id; trigger time; the launched revision; the start of the task and of its first request; **the connect result and its time**: the task log's first line from the scraper (the `PROBE ok:` or the OPEN-892 address and connect lines if present; if absent, say so) and, on a failure, the first error line and the time of each urllib3 retry (as in `result-oklahoma-probe-run-failed-connect-timeout-20261128`).
* **The task's egress address: only its first two numbers (the /16 range) on this public branch.** The full address goes to Ramon in your session, never here. If you cannot read it (the Mac's AWS login cannot: `DescribeNetworkInterfaces` is denied), say so; do not hunt for it. No ARNs, task or account ids beyond the run id.
* Duration of collection, of the load and of the pipeline (`openstates_pipeline: done ... duration_seconds ... failed ... sessions`), and whether the archive follow-up ran.

## Part 3. What counts as success, and the read-only checks (after the load; paste the lines)
**Success = the run connects, `failed=0`, 2026 loads, and the counts below hold.** I compare with the baseline above; **expected vote and label changes are not measured** (the reload applies fixes the stored 2026 data does not have), so I read them, I do not predict them:
| Item | Expected after |
|---|---|
| 2026 bills | **2,754 or a few higher**; fewer is a stop |
| 2026 vote events | **4,154 unchanged** (same keys); all with a non-empty key, and every roll call numbered (OPEN-872) |
| 2026 `passage` label count | **changes by design** (OPEN-687, 704, 885): report the new number; I judge it, do not act |
| 2026 person votes | **156,570** (unchanged unless the source changed), unmatched **0** |
| 2025 | **untouched** (3,252 bills, 4,612 vote events, 174,617 person votes on the replica) |
| Text rows | stage naming of versions as OPEN-788 (stage-less share below the 5.5% limit); report the dry runs below |
Then (read-only): `recompute-diff-order ok --dry-run` and `refresh-extraction ok --dry-run`: paste the exact lines; **do not commit**. Not measured: expect OPEN-914's text change (unnumbered lines kept) to list documents.
**Mac side, mine, after your report:** the same counts on the replica after replication, the seven #292 labels, scorecard eligibility re-measure and `validate_bill_stages --jurisdictions ok`; the backfill/validate on production is a later request under its own go.

## Part 4. Stop conditions (stop, write nothing more, report)
* **The first connect timeout or refusal:** let the task finish by itself (do not retry inside it, do not re-trigger), report the lines of Part 2 and stop. **No second run and no third try without a new go.**
* The launched revision is older than 121; `failed` above 0 for any other reason; 2026 bills fewer than 2,754; vote events fewer than 4,154; unmatched above 0; 2025 data changes; another heavy load starts; the host is unreachable.

## Rollback
The run only rewrites the 2026 session's rows; a failed collection loads nothing (as on 11-25 and 11-28). If a load writes wrong data, the only rollback is the RDS restore point you recorded in Part 0 (Ramon's call, not yours). Image rollback (deregister revisions 121, 48 and 11 so v118's 120, 47 and 10 are latest again) is Ramon's and is not part of this note.

## Not authorized
Any second Oklahoma run; any session other than 2026 (not 2025, not the 2027 session of OPEN-1102); any scrape from the prod host's own address; any change of user agent, pacing, retries or address; any security-group or firewall change; a refresh; a recompute or refresh commit; `replica_routing`; `legbot_replica`; the manifest rollout; any broker write; a ddp-sync restart or rebuild; any other state; any full address, ARN or account number in a reply.

## What I did not verify
Production counts (everything above is from the Mac replica); that v119's proof read answers as expected; the launched revision and its egress address; whether the OPEN-892 log lines appear in a cloud run; why try1 and try2 failed while try3 connected; the Oklahoma 2025 difference between the 11-25 pass lines and the replica today.

Tickets: OPEN-666, OPEN-887, OPEN-892, OPEN-904; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
