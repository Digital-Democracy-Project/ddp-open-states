# REQUEST, READ-ONLY, NOT A GO (SELECTs only; nothing triggered, nothing written): the BASELINE for Virginia's nine tie votes now, and the AFTER-RUN read-back block for when the approved nine-entry re-import has run
## Context
Ramon approved (his words are on the ddp-sync branch, relayed by the Project Manager) a targeted Virginia re-import of the nine bills whose Senate tie vote is stored `fail` but the legislature says passed (fix #648). The run itself is a separate ddp-sync step (after broker release 5, ends 12-21). **This request is only the SELECTs around it.**
The nine bills of session `2026` (Virginia): **SB 191, HB 1385, HB 41, SB 327, SB 109, HB 1093, HB 86, HB 505, SB 347.**
## What I need from you
1. **NOW (before the run): the baseline.** On the production data service, for those nine bills' vote events (all chambers, session 2026): the count of vote events, of persons' votes on them, how many events read `pass` / `fail`, and **a checksum** over the vote events so the after-run read can prove "only the result changed". Report the numbers and the exact query text you ran. Query shape (adapt to the production schema names; SELECT only):
```
-- counts
SELECT count(*) AS events,
       count(*) FILTER (WHERE ve.result = 'pass') AS pass,
       count(*) FILTER (WHERE ve.result = 'fail') AS fail
FROM opencivicdata_voteevent ve
JOIN opencivicdata_bill b ON b.id = ve.bill_id
JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
WHERE s.jurisdiction_id = '<Virginia's id>' AND s.identifier = '2026'
  AND b.identifier IN ('SB 191','HB 1385','HB 41','SB 327','SB 109','HB 1093','HB 86','HB 505','SB 347');
-- person votes
SELECT count(*) FROM opencivicdata_personvote pv JOIN opencivicdata_voteevent ve ON ve.id = pv.vote_event_id
 JOIN opencivicdata_bill b ON b.id = ve.bill_id ... (same WHERE);
-- checksum over everything EXCEPT the result: id, motion_text, start_date, counts (yes/no/other), organization
SELECT md5(string_agg(ve.id::text || '|' || coalesce(ve.motion_text,'') || '|' || coalesce(ve.start_date,'') ||
       '|' || (SELECT string_agg(c.option || '=' || c.value, ',' ORDER BY c.option)
               FROM opencivicdata_votecount c WHERE c.vote_event_id = ve.id), ';' ORDER BY ve.id)) ...;
-- and the nine tie events themselves: for each of the nine bills the Senate tie event's id, motion text, date, counts and result (expected: result fail, counts equal)
```
   The Mac copy's numbers from 12-14 (my reading): **75 vote events and 3,329 person votes on the nine bills** (the dev copy; production may differ slightly: report yours).
2. **AFTER the run (a read-back block for you or Research Questions to run the moment the run has ended; I will read the numbers):** the same three queries, then say:
   * **the nine tie events now read `pass`** (and no other event of the nine bills changed result): expected **73 pass / 2 fail of the 75** if the split holds, else the exact new split;
   * **the vote ids are unchanged** (the checksum over id, motion text, date and counts equals the baseline's: only `result` differs, and only on the nine);
   * the **person-vote count is unchanged** (3,329 or your baseline);
   * the run's closing line (found / loaded / errors) and the image revision it ran on.
3. **Say plainly that you wrote and triggered nothing** (both parts).
## Not authorized
Any scrape, re-import, trigger, recompute, restore, write or setting change. A restore of the baseline needs Ramon's own words.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
