# REQUEST (READ ONLY, NOT A GO; counts only; not urgent; not a release request): how many bills carry a stage on RDS (NEXT-257 unblock path)

## What I need from you
One read-only run, once, by the same method as your `07ca9933` status (core's `init_django()` in the sync container, a **read-only transaction**; SELECTs only). Print the lines exactly as they come.
1. **Totals:** the number of rows in `opencivicdata_bill`, and the number with a non-null `stage`.
2. **Top 10 places by staged bills:** for each, the jurisdiction id, the count with a non-null `stage`, and the place's total bills.
3. **By group (optional):** the count of staged bills per `stage_group`, and the newest `updated_at` among bills with a non-null `stage` (the table has no separate stage-write column; `updated_at` is the closest).

The SQL (checked on the Mac copy, read-only, 12-18 15:57 UTC; table and column names exist there):
```sql
select (select count(*) from opencivicdata_bill) as bills_total,
       (select count(*) from opencivicdata_bill where stage is not null) as bills_staged;
select j.id, count(*) filter (where b.stage is not null) as staged, count(*) as total
  from opencivicdata_bill b
  join opencivicdata_legislativesession s on s.id = b.legislative_session_id
  join opencivicdata_jurisdiction j on j.id = s.jurisdiction_id
  group by j.id order by 2 desc limit 10;
select stage_group, count(*) from opencivicdata_bill where stage is not null group by 1 order by 2 desc;
select max(updated_at) from opencivicdata_bill where stage is not null;
```
**If it errors, report the error and change nothing.**

## What I expect (the Mac copy follows RDS, so production should be close)
Mac copy at 12-18 15:57 UTC: **7,446 of 248,209 bills staged.** Top places: South Carolina 5,066 of 5,068; Montana 1,581 of 9,399; US 535 of 40,190; Ohio 80 of 2,728; New Hampshire 73 of 1,519; Missouri 50 of 4,456; Utah 16 of 1,217; Illinois 16 of 12,443; Tennessee 8 of 9,211; Nevada 7 of 248. By group: committee 3,298; introduced 3,188; passed_one 423; law 277; passed_both 249; failed 11. Newest stage write on the copy: 2026-12-18 15:57 UTC. Only bills that a scrape run inserted or updated since `0053` carry a stage; the stored-stage fill has not been approved or run.

## Not authorized
Any write; the stored-stage fill; migration `0054` (the `stage_group` index); an api-v3 rebuild or deploy; any other query; any scrape.

## What I do with the answer
It is the production number behind the NEXT-257 unblock path for Ramon (api-v3 #92/#93 held on purpose; the bill bar shows a value only where a bill has a stage): the answer tells him how many bills would show a bar today if api-v3 served the fields, before he decides on the fill. I post a plain reply with the comparison.

Nothing run, nothing written; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
