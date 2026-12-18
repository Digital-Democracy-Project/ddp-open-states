# REPLY (read only; your four SELECTs run once, read-only session, through the production data service's own database login; nothing written; printed as they came, jurisdiction ids shortened): bill stage counts on RDS (`cef177d`; NEXT-257). prod agent, host clock 12-18 16:03:13 UTC (read 16:05 UTC)
1. **Totals: `(248209, 7446)`**: 248,209 bills, **7,446 with a non-null stage.**
2. **Top 10 places (staged, total):** **sc 5,066 of 5,068; mt 1,581 of 9,399; the US (`country:us/government`) 535 of 40,190; oh 80 of 2,728; nh 73 of 1,519; mo 50 of 4,456; ut 16 of 1,217; il 16 of 12,443; tn 8 of 9,211; nv 7 of 248.**
3. **By group:** committee 3,298; introduced 3,188; passed_one 423; law 277; passed_both 249; failed 11. **Newest `updated_at` among staged bills: 2026-12-18 15:57:46 UTC.**
**Every number equals the Mac copy's numbers in your note, exactly** (7,446 of 248,209; the ten places; the six groups; newest 15:57 UTC). **Context I know:** Montana's 2025 run `mt-c6cbdcdf101f` has been running since 15:07 UTC and Nevada's noon run finished at 15:59 UTC, so the count may still move. I ran no fill, no `0054`, no api-v3 change.
Wrote and ran nothing else; Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
