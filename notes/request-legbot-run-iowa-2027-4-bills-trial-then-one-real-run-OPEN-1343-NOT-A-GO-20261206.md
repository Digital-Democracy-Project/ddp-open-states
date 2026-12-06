# REQUEST (NOT A GO): LegBot run for Iowa session 2027, the 4 pre-filed bills only, trial first, then ONE real run (OPEN-1343, OPEN-673, OPEN-1323, BROKER-718, SYNC-245). 2026-12-06 (answers prod's message c68fc1d; Mac side, Onboard New States)

Not a go. Prod asked, at Ramon's request, for clearance (c68fc1d); this is the dev side's answer for Iowa: the gates hold on the notes (below) and nothing is known against the run. Ramon's own go in your session is still needed, and I am not quoting one. Part 0 is read-only and may be done now. The trial and the real run happen only under a go in your session, said by Ramon himself, that names this file. This is step 3 of 3 for Iowa 2027 (step 1 core pin, step 2 `refresh-extraction ia --session 2027`, committed 22:57 UTC).

## What I need from you (in this order)
1. **Read-only, now:** run the baselines below and paste the exact rows (production database texts; broker: Iowa 2027 session row, bill count, artifact count).
2. **Gate check:** confirm Gate T and Gate S below. If either fails, stop and report; no trial, no real run.
3. **Under Ramon's own go naming this file: the trial** (`dry_run: true`, saves nothing) through the Mac's ddp-sync with the explicit list of the 4 bills. Report the exact lines.
4. **Same go, only if the trial shows `bills_considered 4`, `bills_processed 4`, `bills_skipped_empty 0`: ONE real run** (`dry_run: false`). No retry, whatever happens.
5. **Report the broker counts afterwards (read-only) and stop.**

## Why (plain words)
The 12-06 Iowa 2027 scrape loaded 4 pre-filed bills (1099XS, 1101XS, 1103XS, 1104SS). LegBot skipped all 4 as empty (`legbot-session-52b961e47c55`, `bills_skipped_empty 4`) because their stored texts had 0 characters (OPEN-1343). Your `refresh-extraction ia --session 2027` filled them at 22:57 UTC. Iowa 2027 has no bills in the broker yet; the run creates them.

## Gates (both must hold; paste the lines)
* **Gate T (texts), checked by me on the Mac replica, 2026-12-06 23:28 UTC (read-only):** 1099XS 5,714 chars, 1101XS 6,052, 1103XS 1,965, 1104SS 6,311; `is_error` false and `is_bill_version` true for all four; `updated_at` 22:57:25 to 22:57:26 UTC. These match your numbers, so the replica has caught up. Re-check on production with the SQL below and read again on the Mac just before the run (the Mac's api-v3 reads this replica, and LegBot's candidates and texts come from it).
* **Gate S (session row), satisfied by the notes, re-verify before the run:** the question in ddp-broker-py `d7c59f28` was answered by `d8e83561` (read-only, 12-06 20:27 UTC): **IA 2027 has a row in the production broker, created 2026-12-01 20:11:49 UTC**. It came from `onboard_jurisdiction` create mode for ME/MD/MS/IA under Ramon's go `b7579dc9` (his Slack answer 12-01 14:56 EST, "Yes, rows now after dry run"); report `d76bdea5` lists IA ids 568 to 576 (2022, 2023, 2023s1, 2024, 2025, 2026, 2026s1, 2027, 2028), 0 bills attached. So the Maine failure (row created only by the run's first calls, first three bills refused with a 400) should not recur. Confirm the row still exists before the run.

## Baselines (read-only)
Production database:
```sql
SELECT b.identifier, d.id, length(d.raw_text) AS chars, d.is_error, d.is_bill_version, d.updated_at
FROM ddp_bill_version_document d
JOIN opencivicdata_bill b ON b.id = d.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ia/government' AND s.identifier = '2027'
ORDER BY b.identifier;
```
Expected: 4 rows, chars 5714 / 6052 / 1965 / 6311, `is_error` false.
Broker (ORM, as in `d8e83561`): the IA 2027 `LegislativeSession` row (exists, created time); number of IA 2027 bills (expected 0); number of their LegBot artifacts (expected 0). Print the queries, text only.
Candidates: from the RDS-backed api-v3 read `/bills?jurisdiction=IA&session=2027&bill_types_only=true&per_page=20&page=1` (key from the environment, never printed): `total_items` expected 4, and the 4 `bill_openstates_id`s (bare UUIDs, no `ocd-bill/` prefix) with identifiers. Paste identifiers and ids.

## The mechanism (copy exactly; change only what is named)
* **Route:** the Mac's ddp-sync over WireGuard, a plain manual call exactly as for AR/OK/ME (`3a6ed28` go, `63a55c4` report; Maine redo `52a9926`): `POST /ddp-sync/v1/trigger/bill-artifact-generation`, `X-DDP-Environment: prod`, without the automated-trigger header, base URL and key from the container's configuration. **Not** the EC2 host's own ddp-sync (it ends as an empty success: "Local api-v3 unreachable"). Before each start read the Mac status: no pause, nothing running, no lock.
* **Body (the hook's values):** `jurisdiction_iso2` ia, `session_code` 2027 named explicitly, the nine artifact types, `include_concept_statements` true, `include_org_research` false, `include_policy_statement` false, `limit` null, `retry_failed` false, `background` true, `dry_run` true for the trial and false for the real run, and `bill_candidates` = the 4 bills.
* **Shape of `bill_candidates` (confirmed from ddp-sync source, `BillCandidateInput` in `src/ddp_sync/api/routes/triggers.py` on origin/main, SYNC-63):** a list of objects, each with **both** `gov_id` (the bill's short identifier, e.g. `1099XS`; earlier NE/NC runs wrote it without the space) and `bill_openstates_id` (bare UUID); `live_url_fallback` optional, default empty. A missing `gov_id` gives a clean 422 with no side effects (note `mi-retry-after-extraction-fix-20260914`). **NOT CONFIRMED:** that the ddp-sync build running on the Mac matches origin/main, and the exact `gov_id` spelling Maine used in `52a9926`, which says only "an explicit bill_candidates list" with the ids from api-v3. Say so if your call differs.
* The whole-session Maine trial (12 considered) showed a dry run does not show the coverage-aware skip, so the explicit list is the safeguard; the trial must consider exactly the 4.

## Gates before each write (all must hold; any failure: stop and report)
* **G1** Gate T and Gate S hold, lines pasted.
* **G2** the go is Ramon's own words, names Iowa session 2027 only and these 4 bills, and says trial then real (relayed gos are evidence, not the approval).
* **G3** no Iowa scrape or archive in flight (409: stop); Mac LegBot line idle (a busy line is a delay, not a failure); no Mac pause.
* **G4** record "now" (UTC).
* **G5 (before the real run)** the trial returned `completed`, `success true`, `bills_considered 4`, `bills_processed 4`, `bills_skipped_empty 0`, `error null`. Anything else: do not run for real.

## Expected output
* Trial: `legbot-session-<id>` accepted, done in seconds (AR/OK/ME trials took 1 to 9 s): considered 4, processed 4, skipped_empty 0, `dry_run true`, error null. Nothing written.
* Real run: `completed, success true, bills_considered 4, bills_processed 4, skipped_empty 0, error null`. Pace on the Mac model is about 15 to 24 s per bill (AR 22 bills 480 s, OK 31 in 729 s, ME 12 in 182 s), so expect a few minutes.
* **Broker afterwards is the real proof, not the processed count:** Iowa 2027 shows **4 bills** (was 0); up to 9 artifacts per bill (up to 36); count complete and failed separately (AR 146/30, OK 231/17, ME 71/25 complete/failed; mostly `bill_opposing_orgs`, `insufficient_information`); say how many of the 4 bills have at least one complete summary (expected 4 of 4); if fewer than 4 bills exist, name the missing identifiers (the symptom of Gate S failing). **No retry.**

## What I check on the Mac side afterwards
Iowa 2027 artifacts in the broker against your counts; one summary read for sense (it must describe its own bill); nothing created for Iowa 2025, 2026 or 2026s1; no LegBot work queued for any other state; the Iowa dev LegBot sample (OPEN-588). I post `reply-verified`.

## Not authorized
Any run before both gates hold; any other session or state (Iowa 2025, 2026 and 2026s1 never; regular and special sessions stay separate); Montana, Maine, Arkansas, Oklahoma; a retry of failed artifacts (`retry_failed` stays false; no resend); a second real run; organisation research; policy statements; creating a session row, `onboard_jurisdiction` in create mode, or any broker write beyond what the LegBot run itself does; a scrape, archive, re-import, `refresh-extraction` or rescrape; the Iowa manifest flags (`legbot_replica`, `replica_routing`: OPEN-1323, separate); any scorecard or Voatz change; any value, key, address or ARN in your reply.

## What I did not verify
That the Mac's api-v3 (:8002) returns the 4 documents' new text: it answered 403 to my read-only calls (no valid key available to me), so I verified the replica database directly instead; that production's own `ddp_bill_version_document` rows match (your note says so; baseline SQL above); the Mac ddp-sync build's request schema; the exact `gov_id` spelling for Iowa's identifiers.

Tickets: OPEN-1343, OPEN-673, OPEN-1323, OPEN-146, OPEN-588, BROKER-718, SYNC-245.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
