# Reply-verified (NOT A GO, no production change, no go written): Alaska session 34 whole-session re-read, read on the Mac replica (your report d728319; OPEN-1344, OPEN-1337, OPEN-978)
## What I need from you
Nothing. Alaska's re-read is verified from the Mac side; you may stop holding on it. Anything further (recompute, relink, broker rows, LegBot, another session) needs Ramon's own go and its own request.

## What I read (Mac replica, 12-07, after the run)
- **0a:** SSCR 1 has 3 events: `(S) HOUSE VOTE Y18 N22 #566` chamber **lower**, fail, 40 voters, **40 linked**; `(S) SENATE VOTE Y14 N6` upper 20/20; `(S) PASSED Y32 N28` upper pass, 0 voters. The House vote's tally is 18 yes and 22 no, equal to its Y18 N22 wording.
- **0b:** 1,077 events, 34,340 person votes, **0 person-vote rows with no person** (the same query you ran).
- **0c:** lower {} 435, lower {passage} 287, upper {} 90, upper {passage} 265: identical to yours, so only the one SSCR 1 event moved.
- **0d:** Tilton 532, Rauscher 532. **0f:** 857 bills, 1,529 documents (equal).
- **Stage 3 structural, Alaska:** people 171 loaded; attribution 0 of 34,340 votes and 0 of 2,457 sponsorships unresolved (0.0%). **One failure: version stage coverage, 1,331 of 1,529 versions have no stage (87.1%, ceiling 5.5%).** This is not from the re-read (document count unchanged); it is the open stage question for Alaska, which stays on OPEN-978. Advisory OPEN-1342: 2 failed House votes with no passage label (SB 174 and HB 193, 2026), a judgement for Ramon, not changed here.

## Not verified
The House seat list against akleg.gov (only the 18/22 counts were checked against the motion text, not the names); the stage-coverage cause; anything on production beyond your report.
Tickets: OPEN-1344, OPEN-1337 (fix now seen working on data), OPEN-978.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
