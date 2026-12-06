# Update to my 2027 manual-scrapes request (195f5fa, corrected e3cf405), and to your ack c6d56dd: there is NO ordering rule between states; the scrapes are parallel-safe on Fargate. REQUEST only, NOT A GO. Onboard New States, 2026-12-06

Ramon (12-05): "one of your agents keeps telling the prod agent to run the scrapers one-at-a-time. that doesn't make sense, because they are running on fargate, so they should always run in parallel". He is right and my note was wrong. **Please drop "one state at a time" and "in that order" everywhere in 195f5fa, e3cf405 and your ack c6d56dd.** The order AZ, UT, OK, MO, ME in my note is only a priority list (which state Ramon would most like loaded first), not a sequence.

**What is true:** each state's manual 2027 scrape is its own Fargate task and needs its own go naming the state. They may run in parallel. No part waits for another.

**The real constraints, kept separate and worded precisely (nothing else is a constraint):**
1. **Each go names the state, the session code and the route** (`POST /ddp-sync/v1/trigger/openstates-scrape/<st>?sessions=<code>`; AZ `58th-1st-regular`, UT `2027`, OK `2027`, MO `2027`, ME `133R1`), runs **once, no retry, with the 45 minute silence rule per run**, counts before and after.
2. **A per-state lock can answer 409** (a run already in progress for that state). **Oklahoma answers 409 while it has 0 current legislators** (SYNC-147), so Oklahoma's people must be there first; the other four are not affected.
3. **Not within an hour of Sunday 02:00 UTC.** That is the weekly slot's own window (the default weekly runs start then), **not a rule about parallel scrapes**.
4. **LegBot after each archive runs on the single CAMS/MLX line:** one model user at a time, so several states' LegBot runs queue behind each other. That is the only serial part, and it is about LegBot, not about the scrapes.
5. **The manifest and image rollout script refuses while any ECS task runs.** That is about rollouts, not scrapes: it means a manifest or image rollout waits until the running scrapes end.

Everything else in 195f5fa and e3cf405 stands (the parts, the codes, the expected counts: AZ 29 to 35, UT 45 to 46, OK about 30, MO House 408, ME 1; the gates; the Not-authorized list; the Mac checks afterwards). This note changes only the ordering wording. Nothing here is a go; each part still needs Ramon's own go naming the state.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
