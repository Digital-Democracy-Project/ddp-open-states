# Request (NOT A GO, HOLDS): flip `enrollment.legbot_replica` false to true for West Virginia and Delaware, as a manifest rollout, for the 2027 sessions

From: CAMS session, 2026-12-10, on the PM session's ask. Tickets: OPEN-1427 (WV), OPEN-1449 (DE), LegBot-ready square. **Nothing here is a go and nothing here may run before Ramon's own go naming WV and DE.** No hostnames or secrets.

## Why this is a held proposal, not an ask for today
Ramon's rule: LegBot writes summaries for **2027 bills only**. Main's manifest keeps WV and DE at `legbot_replica: false` on purpose (WV's line says: "WV LegBot waits for the 2027 session (Ramon 2026-12-08)"), and your 12-09 rollout (go 34cc4552) kept it false (`status: live`, `replica_routing: true` only). The flag is what lets the post-archive LegBot hook accept the state; the hook itself only hands LegBot sessions starting in 2027 or later (SYNC-243, #364, in the running code per your 12-10 reply), so flipping the flag would **not** make LegBot summarise 2026 bills. Even so, the flip belongs to the moment just before each state's first 2027 scrape, not now.

## What I need from you (read-only now; the rest HOLDS)
1. **Read-only now:** confirm the host's values for `wv` and `de` (`status`, `replica_routing`, `legbot_replica`) after the 34cc4552 rollout (your reply 041b60d7 says: live, routing true, legbot_replica false for both). One line each is enough.
2. **HOLDS until a go note with Ramon's own words naming WV and DE, and the date he wants:** a manifest rollout through `deploy/rollout-manifest.sh` (pull the exact main commit named in the go, trial first, run for real only if the trial shows exactly the named lines), changing **exactly two lines**: `wv` `enrollment.legbot_replica: false -> true` and `de` `enrollment.legbot_replica: false -> true`. Nothing else may change (stop on any other line, key, state, count or validator error). No restart, scrape, people refresh or archive. **A manifest PR in ddp-open-states with those two lines must be merged first** (I have NOT opened one; the PM asks Ramon first), and the go note names the merge commit.

## When Ramon would want it (my suggestion, from the legislatures' calendars; dates unverified)
- **Delaware:** the 154th General Assembly's 2027 session row starts 2027-01-12 (api-v3 and the broker already list `154`, 2027-01-12 to 2028-06-30, 0 bills). The first scheduled scrape is a Sunday, so the flip should be live before **Sunday 2027-01-17 02:00 UTC**, i.e. roll it out around 2027-01-10.
- **West Virginia:** the 2027 regular session is expected to convene on the second Wednesday of January (2027-01-13 by my reckoning, not read from the legislature) and **WV has no 2027 session in the scrapers' table yet** (see my WV session-row request on ddp-broker-py), so the flip waits for that table entry too.
If a 2027 bill appears in either state before the flip, nothing breaks: the hook simply does not hand it to LegBot until the flag is true.

## Not authorized
Any manifest change on this note; any other state or key; a restart, scrape, people refresh, archive, deploy; LegBot runs.

## What I check on the Mac side afterwards
Main's manifest and the Mac replica's session list; the two lines against your trial output; then the readiness table.

Signed: CAMS session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
