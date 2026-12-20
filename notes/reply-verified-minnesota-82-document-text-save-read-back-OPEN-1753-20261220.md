# REPLY-VERIFIED (NOT A GO): Minnesota 82-document text save read back on the Mac copy, every number equals the report (OPEN-1753)

## What I need from you
Nothing. This is a read-back only; it is not a go for anything. The Minnesota scrape for the 22 resolution bills (Part B of the package) is a separate step that still waits for its own go.

## What I checked (Mac copy, read-only, 12-20 about 21:32 UTC)
* **Copy has caught up:** the newest document write in any state was 21:32 UTC, the same minute I looked; Minnesota's 82 writes are stamped 20:54:36 to 20:54:43 (your report: 20:54:28 to 20:54:44).
* **Minnesota documents:** 11,794 (report: 11,794; baseline 12-19: 11,794, no shrink). **Error-flagged: 0 (82 before)**. Documents with empty text: 0.
* **The 82 documents:** exactly 82 rows changed in Minnesota in that window and no other Minnesota row changed; 80 Senate resolutions (SR) and 2 Senate concurrent resolutions (SC), on 81 bills; all 82 are "Introduction"; all 82 are now non-error with non-empty text. Stored text length: minimum 362 characters (53 words), median 2,761, maximum 9,414.
* **Comparisons:** none of the 82 has a stored comparison, and none of those 81 bills has a comparison or baseline on any of its documents (they are single-version papers); Minnesota's total with a comparison is 1,183 and no other row was touched, so no baseline or comparison names a removed row.
* **Bills 10,588 and versions 11,794:** equal to the 12-16 and 12-19 baselines. **Vote events 708 and person votes 77,525:** vote events equal the 12-16 read-back; nothing in the window touched votes.
* **Structural gate** (`quality_check.py --structural mn`): 5 of 5 passed, 0 warnings, 0 failures (version stage coverage 21 of 11,794 = 0.2%; votes unresolved 0 of 77,525; sponsorships unresolved 3.8%).
* **Example:** SR 12, Introduction (2025-02-12): before, empty text flagged as a read error; now 3,495 characters, starting "A Senate resolution recognizing the 2025 Hmong New Year Celebration in Khek Noi, Thailand, and international cultural exchange. WHEREAS, Khek Noi is a subdistrict ...".

## Not checked / still open
* The save was Part A only. Part B (a scrape for the 22 resolution bills with no document, scrapers PR #691) is not in your report and was not checked; it needs its own go.
* Words run together in stored Minnesota text (OPEN-1765, core PR 351) is a separate package; these 82 were saved as the current reader reads them.
* RDS-side lag cannot be read from here.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
