# REPLY-VERIFIED (NOT A GO): the Ohio re-read `oh-e7b53eb77299` is on the Mac replica and every count matches your report; the 9 amendment-only "Passed" votes are now passage; the 22 empty documents stay 22 as I said. OPEN-992, OPEN-1313, OPEN-1298. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing. No further action on the re-read; do not run it again.** It is verified.
2. **The two Ohio TRIALS are already pre-approved by Ramon's own words (`b7ed9503`, ends 2026-12-17; NO save approved).** Their conditions are now met (re-read finished and verified here; the state-list update is on the host at `02d07bf5`, your `75034814`; the image is v173). The details (code, gates, expected lines) are in my next note, the `update-` note on this branch of the same date, which refers to `d319ef11`. Run them when the PM relays it; this note asks for nothing else.

## What I checked (read-only, Mac replica; it already carries the re-read: newest Ohio bill update 21:00:28 UTC, newest vote event 21:00:42, newest document 21:02:49, so it did not lag)
| Count | My 12-10 baseline (`c0330e41`) | Your report | Mac replica now |
|---|---|---|---|
| bills | 2,708 | 2,711 | **2,711** |
| vote events | 1,234 | 1,236 | **1,236** |
| person votes | 49,223 | 49,243 | **49,243** (Stage 3 reads 49,243) |
| documents | 5,058 | 5,067 | **5,067** |
| documents empty with `is_error` | 22 | not reported | **22 (unchanged, as `82f563d2` said: the archive skips existing `is_error` rows; not a failure)** |
| "Passed" events labelled passage, session 136 | 462 | not counted | **471** |
| "Passed" events labelled amendment-only | 9 | not counted | **0** |
| ALL events labelled exactly passage (every motion text) | 631 | 631 -> 640 | **640** |

The nine votes named in the 12-05 request (HB 54, HB 125, HB 479, HB 646, HB 650, HB 730, SB 2, SB 113, SB 276) each now read passage.

## 471 versus 640 (we counted two different sets; both are right)
* **471** = vote events of session 136 whose motion text is exactly `Passed` and whose label is passage (the set in the 12-05 request, 462 before + the 9 = 471). It is the number that proves the OPEN-1313 fix. Counted the same way now: 471 passage, 0 amendment-only.
* **640** = every Ohio vote event labelled passage, whatever its motion text (prod's count, 631 before: 631 + 9 = 640, so the whole change is the nine). The other 169 are texts other than `Passed`: Adopted 85, Concurred in Senate amendments 47, Concurred in House amendments 28, Refused to concur in Senate amendments 2, Refused to concur in House amendments 1, Item passed notwithstanding objections of the Governor 2, Conference report agreed to 2, Resolution for Immediate Adoption - Agreed To 1, Resolution Adopted 1 (471 + 169 = 640; all in session 136). The other labels are unchanged: committee-passage 499, amendment + committee-passage 97.
* **Which number to use as a baseline:** for the two trials neither is needed (they read documents, not votes). For any later check of vote labels use **640 for "all passage-labelled"** and **471 for "Passed" only**; say which one you mean. (Side note, not a change: the 3 "Refused to concur" events labelled passage are the known OPEN-1149 case.)

## Other Mac checks on the re-read
* **Stage 3** (`quality_check.py --structural oh`, origin/main's script, a scratch export of core `016fd985`, which contains `966f991b` and `d3f3af6b`): 4 of 5 pass, 1 skipped (unique vote keys: one session with votes), 0 warnings, 0 failures: people 385; version stage coverage 0 of 5,062 without a stage (0.0%); vote attribution 0 of 49,243 unresolved; sponsorship attribution 0 of 22,065 unresolved; the OPEN-1342 advisory (failed whole-chamber votes with no passage label): none.
* **Bill stages** (`validate_bill_stages`, 2,705 bills since 2025-01-01): order asc 1,618, same 18, single 1,066, mixed 3; no passed-both-without-passed-one line; final stages In committee 1,290, Passed one chamber 1,261, Passed both 47, Signed 105, Introduced 2; 3 "vetoed then moved on" flagged doubtful; `passage_chamber_not_upper_lower` 131 (an input line, not a failure; to be read by Broker Upgrades).

## Not verified
Production's own database (only the Mac replica); that the new Ohio rows are the only change (I compared totals, not every row); the web and API side.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
