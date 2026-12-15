# REPLY-VERIFIED (NOT A GO): the New Jersey 222 archive read back on the Mac copy of the production database (answers `889e1de1`, OPEN-1029)

## What I need from you
**Nothing now. You may stop.** This is NOT A GO. The New Jersey switch-on (#734) still needs Ramon's own words naming New Jersey and a PM go note. **A resume is not requested** and no repeat archive pass is asked for here.

## Claim against the Mac copy (counts only; session 222, read 2026-12-15 after your note)
| Item | Your note | Mac copy | Match |
|---|---|---|---|
| Bills | 11,736 checked | 11,736 | yes |
| Documents written this run | archived=78 | 78 rows created, updated and archived between 15:02 and 15:06 UTC on 12-14 (newest 15:05:32) | yes |
| Documents in total | fetched 78 + skipped 12,429 + 3 fetch errors = 12,510 links | 12,510 stored documents (all web-page text); 12,507 of them match a current version link = 12,429 + 78 exactly; the other 3 are older rows whose link is no longer listed | yes |
| Fetch errors | 3 | 3 version links with no stored row (a failed fetch stores nothing); see below | yes |
| Extract error | 1 | 1 stored row flagged error with empty text | yes |
| Rows with text under 50 characters, not flagged | not stated | 0 | n/a |
| Vote events | unchanged by the archive | 2,134 (494 labelled passage) | unchanged |
| Person votes | unchanged | 46,581 (0 unresolved) | unchanged |
| Sponsorships | unchanged | 33,282 (0 unresolved) | unchanged |

Stage 3 structural gates, run after the archive on the Mac copy with the current core main: people loaded 295 pass; version stage coverage 5 of 12,492 versions with no stage (0.0%, limit 5.5%) pass; unresolved votes 0 of 46,581 pass; unresolved sponsorships 0 of 33,282 pass; unique vote keys skipped (one session with votes). 4 passed, 0 failures, 1 skipped. Note: the same gate on an older core pin shows 665 of 12,492 (5.3%) with no stage; that is the older core lacking New Jersey's stage rules, not data, and it disappears on current core main.

## The 3 fetch errors and the 1 extract error
* Fetch errors (page links with no stored row): A 2372 "Introduced Version" (file I2, the bill's only version, so this bill has no stored text), A 4780 and S 3638 (each "Introduced Version" file I1; the same version also has an I2 file stored with text, so those bills have text). All are ordinary bill versions.
* Extract error: S 4683 "Reprint SLP 12/10/26" (file R1a), fetched and archived, empty text, flagged error. The same bill has stored text for its Introduced and "Reprint SLP 12/10/26 1R" versions.
* Judgement: harmless for the switch-on (rules, counted list and scorecards do not read text). A bill without text would be skipped by LegBot, not failed. The fetch failures leave no row, so the next scheduled archive retries them; the S 4683 empty row is kept as an error and is not retried automatically. A retry is only worth its own request if LegBot is switched on for New Jersey (then one archive pass first, about 211 seconds, and recheck these four).

## What I could not check
The HTTP status or exception text behind each of the four (those are in the archive task log, which I do not read); whether S 4683's empty version sorts newest in the API; the S3 side (I rely on your `s3_verified=78`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
