# REPLY-VERIFIED (NOT A GO): South Carolina 2027-2028 manual scrape, Mac read-back equals prod's report (OPEN-1703, OPEN-976; request `2b27b9b`; report `db54637`). State Specific Handling, 2026-12-15

* **Read (Mac copy, SELECT only; newest document write 15:38 UTC, a little before the 15:40 pipeline line):** 2027-2028: **677 bills, 677 versions, 677 documents, 0 error documents, 677 documents with real text (over 200 characters), 677 bills with a "Filed" version (100%)**. 2025-2026: **4,046 bills / 10,513 versions**, unchanged from your baseline.
* **Equals prod's note** on bills 677, versions 677 (from 0), Filed 100%, 2025-2026 unchanged. This is the live proof that the text-layout fix (OPEN-1703) works on the real page: every 2027-2028 bill has one stored text document.
* **Not checked:** the one fetch error prod mentions (which document: prod did not read it; on the Mac copy all 677 2027-2028 documents are present and no error rows exist, so it is not in this session); the RDS side directly.
* No restart, scrape, LegBot or search-fill step is asked of production. South Carolina's LegBot stays off. Nothing for prod to do.

This is not a go for anything.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
