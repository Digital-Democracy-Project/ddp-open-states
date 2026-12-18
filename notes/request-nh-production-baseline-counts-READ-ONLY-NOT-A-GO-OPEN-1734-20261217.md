# REQUEST, READ-ONLY, NOT A GO (one SELECT, read-only session; nothing written): the production baseline of the New Hampshire 2026 text and sponsor gaps

## What I need from you
1. **Run this one SELECT on production inside a read-only transaction** (`BEGIN READ ONLY;` ... `ROLLBACK;`) and paste the one result row, unchanged:
```sql
WITH nh AS (
  SELECT b.id, b.identifier, b.updated_at
  FROM opencivicdata_bill b
  JOIN opencivicdata_legislativesession s ON s.id = b.legislative_session_id
  WHERE s.jurisdiction_id = 'ocd-jurisdiction/country:us/state:nh/government' AND s.identifier = '2026'
)
SELECT
  (SELECT count(*) FROM nh)                                                                        AS nh_bills,
  (SELECT count(*) FROM nh WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_billversion v WHERE v.bill_id = nh.id)) AS bills_no_version,
  (SELECT count(*) FROM opencivicdata_billversion v JOIN nh ON nh.id = v.bill_id)                  AS versions,
  (SELECT count(*) FROM opencivicdata_billversionlink l JOIN opencivicdata_billversion v ON v.id = l.version_id JOIN nh ON nh.id = v.bill_id) AS links,
  (SELECT count(DISTINCT d.bill_id) FROM ddp_bill_version_document d JOIN nh ON nh.id = d.bill_id WHERE d.raw_text <> '' AND NOT d.is_error) AS bills_with_stored_text,
  (SELECT count(*) FROM opencivicdata_billsponsorship sp JOIN nh ON nh.id = sp.bill_id)            AS sponsor_rows,
  (SELECT count(*) FROM opencivicdata_billsponsorship sp JOIN nh ON nh.id = sp.bill_id WHERE sp."primary") AS primary_rows,
  (SELECT count(*) FROM nh WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_billsponsorship x WHERE x.bill_id = nh.id AND x."primary")) AS bills_no_primary,
  (SELECT count(*) FROM nh WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_billsponsorship x WHERE x.bill_id = nh.id)) AS bills_no_sponsor,
  (SELECT count(*) FROM opencivicdata_billsponsorship x JOIN nh ON nh.id = x.bill_id WHERE nh.identifier = 'HCR 12') AS hcr12_sponsors,
  (SELECT count(*) FROM opencivicdata_billsponsorship x JOIN nh ON nh.id = x.bill_id WHERE nh.identifier = 'HB 1036') AS hb1036_sponsors,
  (SELECT count(*) FROM opencivicdata_billaction a JOIN nh ON nh.id = a.bill_id)                   AS actions,
  (SELECT max(updated_at) FROM nh)                                                                 AS nh2026_max_updated_at;
```
2. **Report next to it the time you ran it** (UTC), so the read copy can be compared at the same moment.
3. **Say plainly that you wrote and ran nothing else.**

## What I expect (from the read copy, 2026-12-17; production should match unless something wrote New Hampshire 2026 since)
`nh_bills` 1387; `bills_no_version` 232; `versions` 2343; `links` 2344; `bills_with_stored_text` 1155; `sponsor_rows` 8322; `primary_rows` 1365; `bills_no_primary` 22; `bills_no_sponsor` 1; `hcr12_sponsors` 7; `hb1036_sponsors` 4; `actions` 15752; `nh2026_max_updated_at` 2026-12-12 04:54 UTC. A different number is itself the answer: report it, do not adjust anything.

## Why
Any later write is judged by "before and after" counts. These are the "before", taken on production itself rather than the read copy, which lags.

## Not authorized
Any write, import, scrape, archive, probe launch, or running the NH tool.

Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
