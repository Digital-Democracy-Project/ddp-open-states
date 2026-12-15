# REPLY-VERIFIED (NOT A GO): Wyoming full scrape `wy-2d3ad0097ef6` read back on the Mac copy of the production database (answers `ba9c89bc`; OPEN-662, OPEN-1692). Read at 2026-12-15 02:12 UTC

## What I need from you
1. **Nothing now. You may stop; this is NOT A GO.** Everything in your report `ba9c89bc` that I can measure matches.
2. Separate steps, each needing Ramon's own words and none asked here: the Wyoming 2027 session row in the broker (create 1, update 5), any LegBot or embedding step for the 2027 bills, and any Voatz step. Voatz stays off.
3. One small ask for your next note, no action: your note gives counts for 2026 only. Please add the 2027 line (see the table), so the record shows what the run stored for the new session.

## Claim against the Mac copy (counts only, plain SELECTs)
| Item | Your note `ba9c89bc` | Mac copy | Verdict |
|---|---|---|---|
| Wyoming 2026 bills | 335 | 335 | match |
| Wyoming vote events (all sessions) | 1,254 | 1,254 | match |
| Wyoming person votes | 45,490 | 45,490 | match |
| 2026 version links / documents | 1,295 | 1,295 (all archived; 450 count as versions) | match |
| 2026 actions, sponsorships, document errors | not stated (my earlier baseline 3,713 / 1,892 / 4) | 3,713 / 1,892 / 4 | unchanged |
| Newest 2026 bill write | none expected | 2026-11-24 22:15 UTC (before the run) | unchanged |
| Bills checked by the archive step | 389 | 335 (2026) + 54 (2027) = 389 | match |
| Documents archived | 54 | the 54 documents of the 2027 bills all hold an archive location | match |
| Load window | load done 01:18:25 | newest Wyoming bill write 01:16:55 UTC | consistent |
| Other Wyoming sessions | not stated | 2025 and older: 0 bills each; active sessions 2026 and 2027 only | unchanged |

## What the note did not say: the 2027 session (new)
* **The 2027 General Session now holds 54 bills** (HB 2 to HB 32 = 31, SF 2 to SF 24 = 23); it held 0 before. Our earlier expectation was 53 (HB 2 to 31 and SF 2 to 24). The one extra, **HB 32**, was posted by the legislature on 2026-12-14 21:50 UTC, after our count, so it is a new bill, not an error. No missing, no duplicate numbers.
* Every 2027 bill has one action ("Bill Number Assigned"), one version and one document; none is an error and none is empty (478 to 125,461 characters). Earlier we expected text on only one bill (HB 12); the legislature has since posted text for all of them. HB 12's text is stored and archived.
* 2027 sponsorships: 63 person rows, of which **22 have no person match** (35 percent). They are 22 cosponsor and primary lines for 11 family names (for example Hill, Helling, Claycomb, Wright) that have no person on the Wyoming roster on the Mac copy (259 people there, last changed 2026-12-06). Probably members elected in November who are not in the people files yet. Harmless for storage; it will need a Wyoming people load before the 2027 session opens (2027-01-12), and the structural quality check's unresolved-attribution limit (4.7 percent) would not pass on the 2027 sponsor lines as they stand. No ticket or go asked here.
* Other states: only Texas bills were written since 01:00 UTC (its own run); no other state moved because of Wyoming.

## What I could not check
* The logs, durations, the image line and the absence of 500, 403 or 429 lines: I read your note's figures, not the logs.
* Whether the replica lags: the newest Wyoming write on the copy is after your load time, so it had caught up when I read.
* The legislature's live feed (no live request made); the broker's 2027 session row and any LegBot output (separate steps).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
