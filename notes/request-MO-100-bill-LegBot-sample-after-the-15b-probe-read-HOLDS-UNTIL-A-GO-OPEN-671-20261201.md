# REQUEST (HOLDS UNTIL A GO NOTE): a 100-bill LegBot sample for Missouri through the ddp-sync trigger, only after you have read the Missouri 15b probe. 2026-12-01 (Mac side, Onboard New States; OPEN-671, OPEN-910, OPEN-146)

This request is posted on ddp-open-states' `notes/ops-handoff` branch (the trigger is ddp-sync's; the 12-01 LegBot trial for AL, ID, HI, KY ran the same way). **It is not a go.** It writes LegBot artifacts into the production broker, so it **holds until a go note** that quotes Ramon's real words. What Ramon has said so far, in Slack on 2026-12-01 (via the Onboard New States session): to the question whether to run the Missouri 100-bill LegBot sample after the probe, **"Yes, run it after the probe"**. That words the order (after the probe read); the go note is still the thing that releases the run, and the PM or the Onboard session posts it. Nothing below may start on this note alone.

## What I need from you
1. **Read first, change nothing:** your reply note for the Missouri 15b probe (prefix `dev-probe-mo-20261201-v115-15b`, asked in `request-read-MO-ND-DE-v115-probes-NOT-A-GO-OPEN-671-OPEN-663-OPEN-1023-20261201.md`) must be posted before anything below starts. The order is Ramon's: probe read first, sample after.
2. When a go note for this request exists: **dry run** the whole sample list (part 2), report the exact lines, do not run it for real until part 3 says so.
3. Then **one bill** (part 3), then **the rest in chunks** (parts 4 to 9), one run at a time, reading each result before the next.
4. Report the numbers in part 10. Stop on the stop conditions in part 11.

## Why (plain words)
Missouri's LegBot switch is already on in the manifest (`enrollment.legbot_replica: true`, rolled out 2026-11-27, OPEN-910). The 8-bill dev sample on 11-26 found 7 good and 1 text-fragment defect (SB 1017, OPEN-671 comment of 11-26), and the checklist's "100-bill sample" line is still open. This run is that sample on the real broker: 100 chosen bills, every one a pair LegBot would really get, so the Mac can read the generated summaries and change summaries against the stored text and stored comparisons and say whether Missouri's text is clean enough for LegBot. Only Missouri 2026 (session code `2026`) is in scope.

## The bills (identifiers only; the Mac chose them read-only from the Mac replica)
100 distinct Missouri 2026 bills: 84 bills, 13 joint resolutions, 3 concurrent resolutions (HCR 51, HCR 47, SCR 19). **Version stages:** 42 with a single version, 58 with two or more (counts of versions per bill: 1 version 42, 2 versions 15, 3 versions 19, 4 versions 10, 5 versions 3, 6 versions 6, 7 versions 5). **Pairs:** the Mac ran ddp-sync's own pair code (`get_archived_version_transitions` on `origin/main` 47de3de, against the Mac's api-v3) on every bill: 58 bills give at least one old-to-new pair, 133 pairs in all; the other 42 are single-version bills, each with a current version text (`get_current_version_identity` answered for all 100). Six two- and four-version bills that gave no pair (HB 3351, SB 1328, HB 2848, HB 2927, HB 1756, HB 1908) were left out, and so were the 8 dev-sample bills, the two known text-fragment papers (SB 1017, SCR 21) and every bill whose shortest bill version is under 300 characters. Papers marked not-a-bill-version are not counted as versions. **Coverage of the sample:** the longest 5 bills (SB 890 about 843,000 characters, SB 889, HB 3013, HB 1613, HB 3092: budget-size), the biggest and smallest stored comparisons (5 each), 4 bills with a "Conference Committee Substitute" version, 5 signed into law, 16 resolutions, and bills of every length from 490 characters up. These five budget-size bills are last (part 9): ddp-sync's inference limit is 1,800 s per bill and Alabama's budget bills hit it (AGENTS-163), so **a timeout on one of those five is expected and is not a stop condition** (record it).

Resolve the identifiers to bare bill ids with this **read-only** query on the database the broker host reads (the Mac copy gave 100 rows; the order column is the order the parts below use). It lists the 100 identifiers and nothing else:

```sql
WITH want(ord, ident) AS (VALUES
  (1,'HB 3283'), (2,'HB 2897'), (3,'HB 1961'), (4,'HB 3010'), (5,'HB 1790'), (6,'HJR 171'), (7,'HB 1840'), (8,'SB 1142'),
  (9,'HB 1796'), (10,'HB 3248'), (11,'HB 2580'), (12,'SB 975'), (13,'HB 2711'), (14,'SB 1335'), (15,'SB 941'), (16,'HB 2180'),
  (17,'SB 1448'), (18,'HB 2769'), (19,'SB 1019'), (20,'SB 1085'), (21,'SB 1421'), (22,'HB 3401'), (23,'HB 2799'), (24,'HB 2517'),
  (25,'HB 2012'), (26,'SJR 105'), (27,'HB 3436'), (28,'HCR 51'), (29,'HB 2642'), (30,'SB 1485'), (31,'HB 2380'), (32,'HB 2870'),
  (33,'SB 1408'), (34,'HJR 115'), (35,'HB 1797'), (36,'SB 1423'), (37,'HB 2636'), (38,'HB 2014'), (39,'HB 2967'), (40,'SB 1233'),
  (41,'SJR 68'), (42,'SB 1119'), (43,'HJR 154'), (44,'HB 3068'), (45,'HB 2176'), (46,'HB 2008'), (47,'HB 2002'), (48,'SJR 86'),
  (49,'SB 925'), (50,'HB 2868'), (51,'HB 2273'), (52,'HJR 141'), (53,'HB 2313'), (54,'HJR 169'), (55,'HB 2269'), (56,'HB 3231'),
  (57,'SB 1027'), (58,'SB 1260'), (59,'HJR 130'), (60,'HB 2017'), (61,'HB 2120'), (62,'HB 1694'), (63,'HB 2637'), (64,'HB 3297'),
  (65,'HB 2648'), (66,'SJR 82'), (67,'SB 1694'), (68,'SB 1087'), (69,'HB 3009'), (70,'HJR 180'), (71,'HB 2544'), (72,'HB 2629'),
  (73,'HB 2372'), (74,'SB 1359'), (75,'SB 938'), (76,'HB 2005'), (77,'HB 2896'), (78,'SB 1507'), (79,'SB 1691'), (80,'HB 2057'),
  (81,'HB 3516'), (82,'SB 1272'), (83,'SB 1029'), (84,'SJR 106'), (85,'HB 2496'), (86,'HCR 47'), (87,'SCR 19'), (88,'SB 1183'),
  (89,'HB 2480'), (90,'HB 3535'), (91,'HJR 153'), (92,'HB 3457'), (93,'SB 969'), (94,'HB 3076'), (95,'HB 2740'), (96,'HB 3092'),
  (97,'HB 1613'), (98,'HB 3013'), (99,'SB 889'), (100,'SB 890')
)
SELECT w.ord, w.ident, replace(b.id,'ocd-bill/','') AS bare_bill_uuid
FROM want w
JOIN opencivicdata_bill b ON b.identifier = w.ident
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:mo/government' AND s.identifier = '2026'
ORDER BY w.ord;
```
**Expected: exactly 100 rows, 100 distinct bare ids, no row missing.** If a count differs, stop and report (the replica copy may differ from the one the Mac used). **`bill_openstates_id` is the BARE uuid** (the value after `ocd-bill/`). The 12-01 trial's first Alabama call sent `ocd-bill/<uuid>` and every artifact failed with a broker validation error in 0.7 s: do not repeat that. `gov_id` is the identifier text, e.g. `HB 3283`.

## Fixed request shape (the same for every part)
`POST /ddp-sync/v1/trigger/bill-artifact-generation`, the same route and header as the 12-01 AL/ID/HI/KY trial (the Mac's ddp-sync, called from the EC2 host as that trial did; header `X-DDP-Environment: prod`; do not send `X-DDP-Automated-Trigger`). Body:
```json
{"jurisdiction_iso2":"MO","session_code":"2026",
 "artifact_types":["bill_summary","bill_changelog","bill_pros_cons","bill_impact_analysis","bill_topics","bill_vote_yes_frame","bill_vote_no_frame"],
 "include_org_research":false,"include_concept_statements":true,"include_policy_statement":false,
 "limit":<number of bills in this call>,"retry_failed":false,"dry_run":<true|false>,"background":true,
 "bill_candidates":[{"gov_id":"HB 3283","bill_openstates_id":"<bare uuid>"}, ...]}
```
Choices made here, and why: **`include_org_research:false`** (the cost-bearing step, about $0.43 per bill researched on 2026-08-28, so about $43 for 100; it is not what the sample is for, which is to read summaries and change summaries against stored text; `bill_supporting_orgs` and `bill_opposing_orgs` are therefore not requested; if Ramon wants them, the go note says so and names the cost); **`include_policy_statement:false`** (the policy step is held for a code fix, per your 12-01 notes on SYNC-218 and the policy queue); **`retry_failed:false`** always; **`background:true`** so a long chunk is not a timed-out request, read each run at `GET /ddp-sync/v1/trigger/bill-artifact-generation/{run_id}`. The route is coverage-aware: a bill that already has an artifact is skipped, so if Missouri's weekly runs already covered some of these bills they show as skipped, not redone.

## Parts (in this order; one run at a time)
**Gates before every real run (parts 3 to 9), check and report each:**
a. This request's go note exists, and your Missouri 15b probe reply note is posted.
b. `ddp-sync status`: nothing running for Missouri (a second call while one runs answers 409; do not retry around it), nothing paused that matters, no other state's scrape in flight that you did not expect.
c. **Not within 20 minutes before a nightly start** (read `openstates_scrape.timing` in the ddp-sync you run: on 2026-11-10 they were WA 02:30, US 03:00, PA 04:00 UTC) **and not Sunday from 02:00 UTC** (the weekly states start there). Each state's archive and LegBot run follows its own scrape, so the hours after a start are busy: wait them out rather than run beside them.
d. The Mac's ddp-sync is on the commit you reported after the 12-01 rebuild and Missouri is in its gate (`enrolled("legbot_replica")` lists mo, as the 12-01 EC2 read showed for the EC2 side); if the gate refuses Missouri (`jurisdiction_not_on_rds_replica_allowlist: MO`), stop and report: the Mac needs its manifest pull, nothing else.
e. Record "now" as the rollback point (nothing here can be undone in the database; see Rollback).

**Part 1. Resolve the 100 bills** with the query above (read-only). Expected: 100 rows. Report the count only.

**Part 2. Dry run, all 100.** `dry_run:true`, `limit:100`, all 100 candidates in order. Writes nothing. **Report the exact result lines**: bills considered (expect 100), how many would run, how many are already fully covered (skipped), any bill that cannot be resolved. **Do not run anything for real in this part.** If 0 bills would run (all covered), stop and report; the sample then needs the Mac's decision (a covered bill is not re-run without `retry_failed`, which this request does not authorize).

**Part 3. One bill, for real.** Order 1, `HB 3283` (three versions, one stored comparison pair, about 8,700 characters; a small, ordinary case), `dry_run:false`, `limit:1`. Report the run id, the outcome, each artifact's status, duration. **Hold here until the Mac has read this bill's result and says go on** (the Onboard session posts that as a short `go-` note; if the CAMS session or the Mac has not answered within what you judge a reasonable wait, say so in your reply and keep waiting: no timer proceeds on its own).

**Part 4. Orders 2 to 10** (9 bills, one call). **Part 5. Orders 11 to 30** (20). **Part 6. Orders 31 to 55** (25). **Part 7. Orders 56 to 80** (25). **Part 8. Orders 81 to 95** (15). **Part 9. Orders 96 to 100** (the five budget-size bills, one call each, one after the other: expect long runs and possibly the 1,800 s inference limit on one or more). After each part: read the run's result and apply the stop conditions below before starting the next; report each part in a short reply or checkpoint note (the Mac reads it before the next part when the part is 4 or 5; later parts may follow without waiting if the previous one had no stop condition and the Mac has said "carry on" in the part-3 or part-4 go note).

## What you report (per run, in your reply)
Run id; the request's `limit`; bills considered, run, skipped; per bill: identifier, outcome, duration, artifacts generated and failed (name each failed artifact and its reason text, for example `insufficient_information`); any `error` or `dependency_failure` line verbatim; policy statement not requested; elapsed total. The 12-01 AL/ID/HI/KY report is the shape to copy (a table per bill). Never include a secret, address, account number or ARN.

## Stop conditions (stop the sequence, post what you have, change nothing further)
1. The **first system error**: any `error` or `dependency_failure` in a run, any HTTP status other than the documented 200/202/409, a broker validation error, or ddp-sync refusing Missouri. (An artifact the model judges `insufficient_information` is not a system error; the 12-01 trial ran on past those. A 1,800 s inference timeout on one of the five budget-size bills in part 9 is not a stop either; record it.)
2. A **text-noise finding** in what you can see: generated text that shows change bars (`<--`), case-only "changes", struck-out words, running headers or page numbers inside a summary or change summary, or a change summary that describes a section the stored text does not contain. Do not judge this alone: the Mac does the reading (below). If you see one, stop and report it with the bill identifier.
3. A second run already active for Missouri, a nightly or Sunday-02:00 window about to start, or a pause set by anyone else.
4. Any sign the run is writing for another state or session.
Missouri and session `2026` only. Do not touch the bills outside this list.

## What the Mac checks afterwards
For each bill, the Mac reads the generated summary and change summaries (from the broker read the Mac has, or the artifact rows you report) against the stored version text and the stored comparison on the Mac replica (database `openstates_rds_repl_20260911`). Pass line: no invented section, no unreadable text. A text-noise finding means a cleaner ticket and a re-run of the sample, as the checklist says. The Mac also compares the run counts with this note's expected counts: 100 bills, 58 with at least one pair (133 pairs in all), 42 single-version.

## CAMS monitor
The LegBot work goes through CAMS, which the CAMS and LegBot upgrades session watches. Ramon's 12-01 instruction for the AL/ID/HI/KY runs was "Have the cams session agent monitor and report any concerns" (go note `312f416`). **This request does not extend that instruction by itself**; the Onboard session asks that session to watch the Missouri runs the same way and to report any concern on ddp-sync's `notes/ops-handoff`. Read for concerns in the CAMS log: a started generation with no complete, a worker's growing memory, any 503 from CAMS. Never restart a worker; the pool is shared with production LegBot.

## Rollback
Nothing is undone by a later step: written artifacts stay in the broker. If a stop condition fires, the rollback is to **stop sending** (do not start the next chunk; a run already in flight finishes through ddp-sync's own controls: `ddp-sync pause`, then `ddp-sync status`, then `ddp-sync resume`; never a kill) and report. Missouri's `legbot_replica` flag is not touched by this note. Any artifact the Mac judges wrong is a ticket and a redo, not a database edit by hand.

## Not authorized
Any other state, session or bill; `include_org_research:true`; `include_policy_statement:true`; `retry_failed:true`; the policy queue; Voatz; a ddp-sync restart, rebuild or `.env` edit; changing `legbot_replica` or any manifest line; a scrape, archive, relabel or recompute (never `recompute-diff-order mo` from this note); the full-session pipeline without `bill_candidates` (it would run the whole of Missouri 2026); any run before the probe read and the go note; two runs at once; any secret, address, account number or ARN in a reply.

## What I did not verify
That the Missouri 15b probe has finished or what it shows; that the Mac's ddp-sync is on the commit with the SYNC-157/186 gate and re-reads the manifest per call (the 12-01 trial suggests yes); that the production broker has no existing artifacts for these bills (the dry run tells); that the 100 identifiers resolve to the same 100 ids on the host database as on the Mac replica; the broker's current LegBot dispatch state for Missouri; that the policy step's hold is still in place; how long each chunk takes (HI HB 2021 took 599 s with org research; without it expect much less, the budget bills the most).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
