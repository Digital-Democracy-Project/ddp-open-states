# REQUEST, READ-ONLY, NOT A GO (counts and dates only; nothing run, nothing written): the US territories' delegate roles and the people with no role, in the data service

## What I need from you
Four read-only SELECTs against the production data service database, with the answers copied as text next to the expected values below. Say plainly that you wrote and ran nothing else. No names are asked for: roles, dates and counts only.

1. **The delegates' House posts (the five territories, plus D.C. for comparison): one row per post and term.**
```sql
SELECT po.label, m.start_date, coalesce(nullif(m.end_date,''),'open') AS end_date, count(*) AS holders
FROM opencivicdata_membership m
JOIN opencivicdata_organization o ON o.id = m.organization_id
JOIN opencivicdata_post po ON po.id = m.post_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/government'
  AND o.classification = 'lower'
  AND po.label ~ '^(AS|GU|MP|PR|VI|DC)-'
  AND coalesce(nullif(m.end_date,''),'9999') > '2024-12-31'
GROUP BY 1,2,3 ORDER BY 1,2;
```
2. **Current US House and Senate roles on the day you read** (a person with a start date on or before today and no end date, or an end date after today):
```sql
SELECT o.classification, count(*) AS current_roles
FROM opencivicdata_membership m JOIN opencivicdata_organization o ON o.id = m.organization_id
WHERE o.jurisdiction_id = 'ocd-jurisdiction/country:us/government' AND o.classification IN ('upper','lower')
  AND coalesce(nullif(m.start_date,''),'0000') <= to_char(current_date,'YYYY-MM-DD')
  AND coalesce(nullif(m.end_date,''),'9999') > to_char(current_date,'YYYY-MM-DD')
GROUP BY 1 ORDER BY 1;
```
3. **The territories' own jurisdictions: do they hold any memberships?** (They are expected to hold none: the delegates are House posts of the US jurisdiction.)
```sql
SELECT j.id AS jurisdiction, count(m.id) AS memberships
FROM opencivicdata_jurisdiction j
LEFT JOIN opencivicdata_organization o ON o.jurisdiction_id = j.id
LEFT JOIN opencivicdata_membership m ON m.organization_id = o.id
WHERE j.id ~ 'country:us/territory:' GROUP BY 1 ORDER BY 1;
```
4. **People with no role (the data service's own "role-less"):**
```sql
SELECT 'US people with no upper or lower chamber membership in the US jurisdiction' AS what, count(*)
FROM opencivicdata_person p
WHERE p.current_jurisdiction_id = 'ocd-jurisdiction/country:us/government'
  AND NOT EXISTS (SELECT 1 FROM opencivicdata_membership m JOIN opencivicdata_organization o ON o.id = m.organization_id
                  WHERE m.person_id = p.id AND o.jurisdiction_id = 'ocd-jurisdiction/country:us/government'
                    AND o.classification IN ('upper','lower'))
UNION ALL
SELECT 'people with no membership row at all', count(*)
FROM opencivicdata_person p WHERE NOT EXISTS (SELECT 1 FROM opencivicdata_membership m WHERE m.person_id = p.id);
```

## Expected values (from our read copy, read 2026-12-17 evening; compare yours)
* **Query 1 (the 2025 terms; older terms are listed too if your window shows them):** AS-AL 2025-01-03 to 2027-01-03, 1 holder; GU-AL 2025-01-03 to 2027-01-03, 1; MP-AL 2025-01-03 to **2030-01-01**, 1; PR-AL 2025-01-03 to **2030-01-01**, 1; VI-AL 2025-01-03 to 2027-01-03, 1; DC-AL 2025-01-03 to 2027-01-03, 1. **Please read the two 2030 end dates (MP and PR) as an observation, not a claim:** a Northern Mariana Islands delegate serves two years and Puerto Rico's resident commissioner four, so 2030-01-01 looks one to three years long; the question is only whether production has the same dates.
* **Query 2:** House **438** (432 voting members plus the six non-voting members, the five territories and D.C.; three seats vacant: FL-20, TX-23, CA-34), Senate **100**. The day's number can differ by a retirement or a swearing-in; say the date you read.
* **Query 3:** 0 memberships for each of the five territory jurisdictions (and the rows for any territory jurisdiction that exists).
* **Query 4:** 0 and 0 in our read copy.

## Why
The tracker's US cell waits on a production read-back of the territories' roles and of the role-less count (BROKER-863). This is the data-service side only. **The broker's own "people with no role" figure (33 on 12-15, expected 28 after the territory repair) is a broker table and belongs on the ddp-broker-py branch; it is not asked here.**

## Not authorized
Any write, load, people refresh, re-import, restore, scrape, archive or probe launch; any other state.

Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
