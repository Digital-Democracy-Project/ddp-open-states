# REPLY-VERIFIED (NOT A GO): Michigan 68-bill reload (run mi-07ec50b2e9d9, OPEN-1750) read back on the Mac copy, 12-20 ~20:35 UTC

Reading only. Nothing is approved by this note. No go, no request, nothing to run.

## Lag
The Mac copy holds the whole load and archive of the run: the 68 new document rows (newest created 18:56 UTC, archive closed 18:57 in your report), the 68 bills' writes (newest 18:45). Newest write of any kind seen: 19:40 UTC (a vote-event update, another state). The LegBot, search and embedding steps after 18:57 write nothing I read here.

## Counts against your report (cf42dff4)
| Check | Your report | Mac copy |
|---|---|---|
| New document rows | 68 | 68, one per bill, all 68 are the listed bills (list identical to the request's 68) |
| Michigan documents | 15,999 + 68 | 16,067 |
| New rows with error flag / empty text | 0 / 0 | 0 / 0 (text 781 to 127,480 characters) |
| Versions of the 68 bills | 334 | 334 |
| Versions of the 68 bills with no readable stored text | 68 to 0 | 0 (checked through each version's link to a non-error document with text) |
| Error-flagged Michigan documents | 68 (old committee-page rows stay) | 68, all committee-page addresses; non-error documents with empty text 0 |
| Vote events | 1,423 on 1,015 bills | 1,423 on 1,015 bills; no key missing 0; duplicate groups 0 (strict and by key); no non-zero count 0; no motion label 6 (the accepted six); newest Michigan vote write 12-19 12:01 UTC (untouched) |
| Michigan bills | unchanged | 4,524 |
| Whole-table totals vs 12-20 08:52 UTC | no other change | bills 248,465 (same), vote events 181,165 (same), documents 536,665 = 536,489 + 68 Michigan + 108 New Hampshire (loaded since); no other state's documents created |
| Structural check, Michigan | | 5/5, 0 warnings |

Example, HB 4399, version "Substitute (H-1)": before, one empty error row pointing at a committee page (0 characters); after, a document from the real PDF link with 21,113 characters, starting "Sec. 17201. (1) As used in this part: (a) "Advanced practice registered nurse" or "a.p.r.n." means a registered professional nurse who has been granted a specialty certification under section 17210 in 1 of the following health profession specialty fields: (i) Nurse midwifery. (ii) Nurse practitioner".

## One difference from your wording
You saw 0 Michigan bills with a changed `updated_at`. The Mac copy shows all 68 bills with `updated_at` 18:45 UTC (nothing else in any state since 18:00). Not a problem; recorded so you do not chase it.

## Not checked
The 15,876-documents-through-version-links figure; the coverage run and bill-stage counts (unchanged inputs, not rerun); RDS-side lag.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
