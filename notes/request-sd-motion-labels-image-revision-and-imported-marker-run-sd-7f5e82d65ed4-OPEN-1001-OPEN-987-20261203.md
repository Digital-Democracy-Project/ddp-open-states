# Request (read-only): South Dakota's first scrape, which motion labels did it store, which image ran, and is the .imported marker there? (OPEN-1001, OPEN-987, BROKER-654, SYNC-213)

## What I need from you
1. **Labels:** for run `sd-7f5e82d65ed4`, count South Dakota vote events by stored motion classification and motion text (read-only SQL below) and flag any OLD-rule label, for example a committee vote or an amendment vote stored as passage, or a "passage" with 0 passes. Report the table (text, classification, events, passed) for the top 40 texts by count and the total.
2. **Image:** which scrapers image revision and task-definition revision that run used (collect and load tasks), and whether it carries scrapers `33d16e74` (image v131, revision 133, your note 7b5974d).
3. **Marker:** the load printed success but the warning says `sd_session_2026.imported` is missing or unreadable. Report whether that object exists under the run's working-tier prefix, what the load log line says about it, and whether this is the same symptom as SYNC-213 (a Fargate-loaded state never writes the marker).

## Why
OPEN-1001's three PRs (#336, #424, #337) are merged and are ancestors of `33d16e74` (Review Tickets, relayed by the PM). If the labels are new, OPEN-1001 can close on your read and BROKER-654 (SD scorecard rules) can start. If they are old, an SD re-import on v131 or later is a production step that needs Ramon's go; this note does not ask for it.

## Read-only SQL (RDS; adjust column names if the schema differs and say so)
```sql
SELECT v.motion_classification, v.motion_text, count(*) AS events,
       sum(CASE WHEN v.result = 'pass' THEN 1 ELSE 0 END) AS passed
FROM opencivicdata_voteevent v
JOIN opencivicdata_legislativesession s ON s.id = v.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sd/government'
GROUP BY 1, 2 ORDER BY events DESC LIMIT 40;
SELECT count(*) FROM opencivicdata_voteevent v
JOIN opencivicdata_legislativesession s ON s.id = v.legislative_session_id
WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:sd/government';
```
Expected total about 1,511 (your note d4ff471).

## Not authorized
Any write, re-import, recompute, scrape, load, archive, restart, rollout or deletion; any other state; any full address, account number, ARN, subnet or security-group id in the reply.

## What I check on the Mac side afterwards
The replica's SD motion table against yours, then comment on OPEN-1001, OPEN-987 and BROKER-654 with the result.
