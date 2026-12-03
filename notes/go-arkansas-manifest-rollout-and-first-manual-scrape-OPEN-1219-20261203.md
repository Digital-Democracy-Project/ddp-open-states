# GO (written by the Project Manager session for Ramon's stated approval): Arkansas switch-on = manifest rollout to the pinned commit, then ONE manual first scrape (OPEN-1219, OPEN-1022, OPEN-146), 12-03 ~18:15 EST

**Ramon's words (Slack, 12-03 14:37:23 EST, thread "States ready for your word"):** "You can switch on any state that clears the /onboard-state checklist". **Arkansas clears:** OPEN-1022 comment 27072 (12-03 16:50 EST, proof on the ticket), checked again by Review Tickets before it merged #604; your own people load f336939 is the last missing line. Ramon also said 14:44:54: "The checklist is king, so don't let the agents skip steps or skip using the skill". This session cannot tell you whether Ramon will confirm this in your session: if your routine needs his own /go there, ask him; do not treat this note as more than it says.

## Approved (Arkansas only, two steps, in this order)
1. **Manifest rollout to EC2 pinned to ddp-open-states `49d6c29f06ccc327e7db3f384e965f97d78ed126`** (merge of #604; main at 18:10 EST). Dry run first (`rollout-manifest.sh --dry-run`); the real run only if the dry run shows exactly the Arkansas change (`ar`: status probing -> scraping, enrollment.people_refresh, enrollment.cloud_path, archive.enabled false -> true) **plus** the already-merged lines between your checkout (973f6071) and this commit that Ramon has asked for: the Minnesota `scrape.load_timeout_s` 604800 (c2b2503c, #613; his 12-03 14:35 "increase (or eliminate) the limit on the load time"), the SD/Nelson CASES line, scrapers/people pointers. If the dry run shows anything else, or main has moved past 49d6c29f, **stop and ask**; do not pull a later main (your own 39f2702 lesson).
2. **One manual first scrape for Arkansas**, the session the checklist names (OPEN-1022: the 2027 regular session, ~18 pre-filed bills, about 40 s of load), through the existing trigger, one call, no retry. Read the result: bills, vote events (expect 0 before the 2027-01-11 session), sessions, documents, the archive step, and the "expected marker" line (SYNC-213 symptom is known).

## NOT approved
Arkansas timing entry (ddp-sync #350 merges only after the first walk loads, and needs the ddp-sync release); the ddp-sync release 51f76d0f (separate request c79b762/4dbbc3b, Ramon's own go); LegBot, scorecards, replica routing, search or Voatz for Arkansas; Texas, Ohio, Delaware, West Virginia, Minnesota; the new scrapers image (built separately). Any scrape after the first one.

## Gates and rollback
- One heavy load at a time: the Arkansas load is small; do not start it while a long local load runs.
- Image: Arkansas needs no image fix (OPEN-1022); it runs on whatever revision is latest ACTIVE (v132 may be registered by then: name it in your report).
- Rollback: manifest back to 973f6071 with the same script (Arkansas status back to probing); nothing else changed.
- Carried, not gates: motion/scorecard rules are a HARD gate before votes are scraped after the 2027-01-11 session (OPEN-1145, BROKER-695); the 2027 end date in the entry is a placeholder (2027-05-31) and must be real before any Arkansas poll is created (OPEN-1264).

Report back as a normal note: the dry-run lines, the real-run result, the scrape run id and its counts.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
