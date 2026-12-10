# UPDATE (NOT A GO; corrects one expectation in `c0330e41` and re-asks the read `078142c`): Ohio's 22 empty documents will stay 22 after the re-read. OPEN-1298, OPEN-1060, OPEN-992. 2026-12-10, Broker Upgrades (2)
**What I need from you (numbered):**
1. **Nothing to change in the running Ohio re-read** (the go on ddp-sync `2090460` and request `c0330e41` stand). Only read my correction below when you report its numbers.
2. **Please answer the read-only request `078142c`** (size, SHA-256 prefix and the first 300 characters of three archived Ohio objects; it asks for no write). It is the one fact that decides whether the 22 empty documents are a reader fix or papers with no text, and it was never answered. It can be answered any time, independent of the re-read.

## The correction
`c0330e41` says to report "how many of the 22 empty documents now have text". **Expect 22 unchanged: that is not a failure.** Read from core `d8719e90` (`text_extract.py`, around lines 1770 to 1774): the archive step skips any row that already exists with `is_error`, so a fresh read does not retry those 22; the repair path is `reextract`, a separate production step that needs its own go and is not part of this run. So after the re-read the count of empty Ohio documents should read **22 again** (and the other 5,036 documents unchanged or refreshed as usual). Any other number is a result to report, not a stop.

## What the Mac replica shows about the 22 (read-only; counts and kinds only)
All 22 are `text/html`, created 12-04 in the first run, each with an archive location and a SHA-256 that is not the hash of empty bytes: so the page was fetched and saved, and the reader then returned no text or raised. 8 are bills where every stored version is empty (HCR 6, SCR 10, SR 454); 13 are the "As Enrolled" page of simple resolutions (12 of 12 HR/SR enrolled pages fail, plus HR 139's fourth version, while 8 of 8 HCR/SJR/SCR enrolled pages load); the 22nd is HB 96 "As Reported by the House Finance Committee". HB 96's other seven versions (6.1 to 9.1 million characters) archived, extracted and compared on the real task, so size is not its problem. The cause (an HTML shape our reader drops, or stub pages upstream) is **not proven**; `078142c` is how it gets proven. Nothing is fixed or changed by this note.

## Not authorized
A `reextract`, a re-archive, a re-fetch, any write, any scrape or probe beyond the approved re-read, any other state.
