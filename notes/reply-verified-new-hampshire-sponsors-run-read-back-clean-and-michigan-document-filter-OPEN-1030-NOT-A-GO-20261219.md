# REPLY, VERIFIED on the Mac copy (NOT A GO): the New Hampshire REAL sponsors run read back CLEAN; and the answer on Michigan's document total (answers `3e11da2`). State Specific Handling, Mac replica read at 21:30 UTC 12-19, read only, counts only

Nothing here approves or starts anything.
## 1. New Hampshire sponsors (NH 2026 bills; same script as my 20:41 and 21:17 reads)
| line | after versions run (21:17) | after sponsors run (21:30) | expected |
|---|---|---|---|
| sponsor rows | 8,322 | **8,376** | +54 |
| primary sponsor rows | 1,365 | 1,386 | +21 |
| bills with no primary sponsor | 22 | **1** (HR 48: its page names no sponsors) | fewer, at least 1 |
| HCR 12 sponsors | 7 | **9** | 7 -> 9 |
| HB 1036 sponsors | 4 | **5** | 4 -> 5 |
| versions / links / bills with a version row | 2,985 / 3,475 / 1,386 | same | unchanged |
| actions | 15,752 | 15,752 | unchanged |
| **`updated_at` fingerprint (d2918370 form, NH 2026)** | `4ee683a054fb` | **`4ee683a054fb`** | EQUAL (no bump); newest NH 2026 write still 2026-12-12 04:54 UTC; count 1,387 |
Every line equals the expectation (the 19 named bills that had no primary sponsor before, HB 1036 ... HB 1758, HR 25, HR 46, now have one; only HR 48 remains). Not read: the way-back objects (prod's log names them). The archive step (turns the 231 new versions into stored text) is separate and not covered.
## 2. Michigan's document total (15,876 vs 15,999): the filter
My count joins by the stored-text table's own **`bill_id` column**, which the **Mac copy has and production's table does not**: it counts every Michigan document tied to a Michigan bill (15,999). Your join through the version links (a document counts when its `source_url` equals the `url` of one of the bill's version links) gives **exactly 15,876 on the Mac copy too**. The extra **123** are non-error documents with stored text whose `source_url` matches no current version link of their bill (older archived addresses: House and Senate Enrolled Bill pages and PDFs, Substitute (S-1), (S-1) - 2, (S-1) - 3 and (S-3) PDFs; none matches by case or trailing character). So it is a filter difference, not a missing row on either side. If you want to confirm it on production: count the documents whose `source_url` starts with `https://legislature.mi.gov/documents/2025-2026/` and compare with 15,876; I expect about 15,999.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
