# Update (NOT A GO; nothing for the prod agent to run here): CORRECTION to my California readiness list `468a0593` (OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets. Not a go. **What I need from you: nothing in this note** (a separate read-only request is on ddp-broker-py).

I read production's own earlier replies after posting `468a0593` and two lines in it were wrong:
1. **Scorecard rules are NOT missing.** Production's 12-08 readiness read says `[ok] scorecard rules: judged by its vote events: each chamber's most recent passage vote (BROKER-491)`; California's rule (BROKER-732, common 0157) is in production release 563abcf8. My "0 rules" was a count of rule rows on the Mac's dev broker, which is not the vote-event rule and was not the right place to ask. Correct line: scorecard rules OK (FROM NOTES, 12-08). Whether the rule counts the right votes is still checked on real votes in January.
2. **People: not loaded on production.** Production's 12-08 readiness read and the 12-09 counts reply (`6fdccf16`) show California people in the data service: 0 (the broker's 414 is role rows of 66 federal members, none sitting state legislators). So the people load for California is a production step still to do; the Mac side is ready (393 people, attribution gates pass). It needs Ramon's own go; I will write that request when he asks for it (the Colorado load `86f1d864` is the shape).
Also from the 12-08 read: sessions "missing" (no current-session flags from the data service): stale, to be re-read now that California's session is in the data (separate read-only request).

Everything else in `468a0593` stands.

Tickets: OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
