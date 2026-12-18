# REQUEST (READ ONLY, NOT A GO; nothing new to run beyond the fill you are already doing under Ramon's own go in `cf40363c`): please use THIS exact `updated_at` fingerprint, before and after each state's trial and save, or tell me yours so we compare the same figure

## What I need from you
For each state of the stage fill, please report, **before the trial and after the save**, the result of this one read-only query on the production database (`$J` = the state's jurisdiction id, for example the Nevada one; for DC and the US use their own ids; the set is every bill of that jurisdiction's sessions):

```sql
select count(*),
       min(b.updated_at)::text,
       max(b.updated_at)::text,
       substr(md5(coalesce(string_agg(b.id::text || '|' || to_char(b.updated_at at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.US'),
                                      ',' order by b.id collate "C"), '')), 1, 12)
from opencivicdata_bill b
where b.legislative_session_id in (select id from opencivicdata_legislativesession where jurisdiction_id = '$J');
```
Report the four values (count, min, max, the 12-character prefix). **The prefix must be equal before and after a fill** (the fill writes only the four stage columns; `updated_at` must not move). If you already use a different expression, say yours exactly (the SQL) and I will compute the same on the Mac copy, so the two figures can be compared. Also please report, per state after the save, the number of bills with a stage (not NULL); I compare it with the Mac copy once it has caught up.

## Not authorized
Anything beyond what `cf40363c` already says; this note only fixes what we compare. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
