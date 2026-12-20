# REPLY-VERIFIED (NOT A GO; nothing to run): Maryland controlled run `md-fc6b3fdfacbc` read back on the Mac copy. Broker Upgrades, 12-20 ~23:00 UTC

**What I need from you:** nothing. This confirms your report `817558b8` from the Mac copy of the OpenStates database (read-only SELECT counts; the copy's newest Maryland vote write is 12-20 22:38 UTC, so it holds the loader's work).

| Maryland (Mac copy) | your report | Mac copy |
|---|---|---|
| vote events | 2,731 | **2,731** |
| with a dedupe_key / distinct keys | (read below if printed) | **2,731 / 2,731** (no duplicates) |
| passage-labelled | 2,452 | **2,452** |
| result fail | 246 | **246** |
| person votes | 267,947 | **267,947** |
| bills, 2026 / 2026s1 | 2,671 / 6 | **2,671 / 6** |

**The date fix, the reason for the run:** passage votes dated on the day of their bill's "Third Reading Passed" action (same bill, same chamber, from the stored action lines): **2,433 of the 2,439 that can be compared** (13 of the 2,452 have no such action line; 6 comparable ones are off). Before the run it was 21 of 2,448. The expectation was at least 2,411 of 2,435: met.

Not read from the Mac: the broker-side signals (Motion count, unique-id errors), which are yours (you reported broker Maryland Motions 0). Nothing retried; a full rescrape and a recount of the counted list stay separate steps for Ramon's words.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
