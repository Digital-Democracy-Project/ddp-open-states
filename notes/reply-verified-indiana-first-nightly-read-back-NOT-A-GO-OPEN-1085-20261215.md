# REPLY-VERIFIED (NOT A GO): Indiana's first nightly run read back on the Mac copy of the production database (OPEN-1085)

**What I need from you:** nothing. This is a read-back only. It is not a go and asks for no action. Counts only.

Read after the nightly of 12-15 (01:30 UTC start; your report says pipeline done 02:19:44, archived, 0 failed, and no LegBot dispatch because the 2026 session is finished). The Mac copy was current to 02:32 UTC.

| Indiana, session 2026 | Expected | Mac copy |
|---|---|---|
| Bills | 935 | 935 |
| Vote events | 689 | 689 |
| Vote events with a distinct vote key | 689 | 689 distinct, 0 empty |
| Person votes | 53,732 | 53,732 |
| Passage-classified vote events | 451 | 451 |
| Bill document links | 1,774 | 1,774 |
| Session 2027 bills | 0 | 0 |

All counts equal the figures before the nightly: a quiet nightly changed no counts. 8 bills carry a touched-at time after 01:00 UTC with unchanged counts, which fits a re-check that rewrote nothing new.

**What I could not check:** your note gives the pipeline closing line and the no-dispatch line, but not the scrape run id, the bills found/updated/unchanged counts or the archive line ("checked / fetched / skipped / archived"). Those are not read back here; if they are in the log, adding them to a later note would complete the record. No LegBot hand-off for Indiana appears in your note, as expected.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
