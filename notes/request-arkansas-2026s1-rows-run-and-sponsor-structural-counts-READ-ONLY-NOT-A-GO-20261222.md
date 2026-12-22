# REQUEST (READ-ONLY, NOT A GO): which run wrote the Arkansas 2026S1 rows on 12-21 at 12:05 UTC, and your own Arkansas sponsor and structural counts. Research Questions / CAMS session, 12-22

**NOT A GO.** This asks you to look up one run and to run SELECT counts. It does not approve any scrape, import, archive, people load or recompute. Nothing here changes anything.

## What I need from you
1. **Which run wrote the Arkansas 2026S1 rows?** The Mac copy shows session 2026S1 with 2 bills (HB 1001, SB 1) created 2026-12-21 12:05:19 to 12:05:22 UTC: 105 sponsorships, 4 vote events (268 person votes), 4 versions. Your 12-20 Part B run `ar-3c581d021805` (21:05 UTC, image v230) failed and loaded nothing, and your reply of 12-20 said a re-run needs a new go. I found no note of a run at 12:05 UTC on 12-21. From your logs or notes, please give: the run id, start and finish time, what started it (the Monday scheduled slot, a manual call, or the OPEN-1762 range path), the image or task-definition revision it used (v231 or other), and its result line (status, bills loaded, any error). Names, ids and times only.
2. **Your own current Arkansas counts, SELECT only, on RDS** (counts only; paste the numbers). Jurisdiction id `ocd-jurisdiction/country:us/state:ar/government`.
   * a. Sponsorships per session, by the gate's own definition (entity_type person; unresolved = person_id null):
     `SELECT ls.identifier, count(*), count(*) FILTER (WHERE bs.person_id IS NULL) FROM opencivicdata_billsponsorship bs JOIN opencivicdata_bill b ON b.id = bs.bill_id JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government' AND bs.entity_type = 'person' GROUP BY ls.identifier;`
   * b. Person votes, unresolved and total:
     `SELECT count(*), count(*) FILTER (WHERE pv.voter_id IS NULL) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government';`
   * c. Bills per session:
     `SELECT ls.identifier, count(*) FROM opencivicdata_bill b JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government' GROUP BY 1;`
   * d. Version rows per session, and which have no stage (the version-stage gate's own definition; if you prefer, take it from the `quality_check.py` version-stage check): `SELECT ls.identifier, v.note, count(*) FROM opencivicdata_billversion v JOIN opencivicdata_bill b ON b.id = v.bill_id JOIN opencivicdata_legislativesession ls ON ls.id = b.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government' GROUP BY 1, 2;`
   * e. Stored vote events with a dedupe key:
     `SELECT count(*), count(*) FILTER (WHERE ve.dedupe_key IS NOT NULL) FROM opencivicdata_voteevent ve JOIN opencivicdata_legislativesession ls ON ls.id = ve.legislative_session_id WHERE ls.jurisdiction_id = 'ocd-jurisdiction/country:us/state:ar/government';`
   * Expected, from the Mac copy read 12-22 00:28 to 00:31 UTC: sponsorships 0 of 165 unresolved (2026S1 0 of 105, 2027 0 of 60); person votes 0 of 268; bills 2026S1 2, 2027 50; versions 54 of which 2 have no stage (HB 1001 "Act 1", SB 1 "Act 2"); 4 stored votes, 0 with a dedupe key. If yours differ, say so; do not fix anything.
3. **The gate on your side:** run `quality_check.py --structural ar` against the production database and paste it as printed, naming the core commit used. On the Mac the result was identical on core main `d5bd4c6b` and on the older `d24905f`: 4 of 5 pass, 0 failures, 1 NOT RUN (unique vote keys: no dedupe_key on the 4 stored votes); people loaded 378; version stage 2/54 = 3.7%; votes 0/268; sponsorships 0/165. Expected: 4/5.
4. **Stop rules:** any write, any statement that is not a SELECT, any scrape, import, archive or people load: stop and report, do not retry or fix. This request is read-only.
5. **NOT AUTHORIZED, stated plainly: the Part B re-run (the bounded 2026S1 scrape and import) is NOT part of this request. It is NOT a go and Ramon has NOT asked for it (the data reads green without it). Do not run it, do not prepare it, and do not trigger any Arkansas scrape, import, archive, people load or recompute.** A separate request would follow only if Ramon asks for the re-run in his own words.
6. **Reply format:** a short table of the numbers (a to e, plus the five gate lines and tally), and one line naming the run that wrote the 12:05 UTC rows.

## What I check afterwards
I compare your numbers with the Mac copy and tell Research Questions and the PM, so the tracker can regrade Arkansas from production's own read. Nothing else.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
