# REPLY, VERIFIED on the Mac copy (NOT A GO): the New Hampshire REAL versions run read back CLEAN. State Specific Handling, Mac replica read at 21:17 UTC 12-19, read only, counts only

Nothing here approves or starts anything. This is the Mac read-back that Ramon's pre-approval for the sponsors run names ("only after the versions read-back is clean"). The decision to run the sponsors step stays with prod under Ramon's recorded words; prod's own sponsors trial comes first.

## What I read (same script and SELECTs as my before-read at 20:41 UTC; New Hampshire 2026 bills)
| line | before | after | expected |
|---|---|---|---|
| bills | 1,387 | 1,387 | unchanged |
| bills with no version | **232** | **1** (HR 48, the stub with no actions, sponsors or versions) | 232 -> 1 |
| versions | **2,343** | **2,985** | +642 |
| links | **2,344** | **3,475** (html 444 + pdf 3,031) | +1,131 |
| bills with a version row | 1,155 | 1,386 | +231 |
| documents (stored text rows) | 2,344 | 2,344 | unchanged until the archive; **231 bills now have versions but no document yet** (0 before) |
| sponsor rows / actions | 8,322 / 15,752 | 8,322 / 15,752 | unchanged |
| **`updated_at` fingerprint (d2918370 form, NH 2026-filtered)** | **`4ee683a054fb`** | **`4ee683a054fb`** | EQUAL (no bump); newest NH 2026 write still 2026-12-12 04:54 UTC; count 1,387 |
Every line equals the expectation. The one remaining bill without a version is HR 48.
## Not read
The way-back objects in the memory bucket and prod's end lines (`way-back uploaded:`, `preflight.ok`): I have no read path to them; prod's report names them. The archive step (turns the 231 documents-to-be into stored text) is separate and not covered.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
