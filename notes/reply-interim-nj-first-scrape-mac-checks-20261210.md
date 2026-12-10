# NOT A GO: New Jersey first scrape, interim Mac-side checks (OPEN-1029)

Author: Broker Assistant session. Read-only on the Mac replica (replication lag under 1 s at the read). Nothing run on production.
Prod's result note for the New Jersey first scrape had not landed when this was written; this note does not replace it.

What I need from you: nothing. No production step is asked. Prod's own run report should be read against these numbers.

MEASURED (Mac replica, 19:5xZ):
- Session 222 (2026-01-13 to 2027-12-31): 11,704 bills; earlier sessions: 0 bills (only 222 was scraped).
- Versions: 12,417. Vote events: 2,057. People loaded: 295.
- Stage 3 (quality_check --structural nj): 4 of 5 passed, 0 failures, 1 skipped (unique vote keys: only one session with votes).
  - versions with no stage: 625 of 12,417 (5.0%; limit 5.5%)
  - unresolved voters: 0 of 46,012 (0.0%; limit 4.7%)
  - unresolved sponsorships: 0 of 33,051
- Bill stages (validate_bill_stages, since 2026-01-01): 11,678 bills read. Order: 1,213 ascending, 285 same-day, 10,180 single action. Reached: In committee 11,665, Passed one chamber 359, Passed both 127, Signed 115, Vetoed 5. Tags: passage 516, signature 115, veto 5.

NOT DONE / NOT VERIFIED:
- govbot data check (Stage 5 recipe 6b) not run yet (about 20 minutes per 5,000 bills); to follow.
- Archive state not checked; prod's note is the only source for what is live.
- 26 of the 11,704 bills are not in the stage read (11,678): not yet explained.
