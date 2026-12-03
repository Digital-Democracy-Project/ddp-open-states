# Update (NOT a go), CORRECTS e816f5a: EC2 is already at main 35c31c7, so the only change left for EC2 is South Dakota to scraping (a343da2); the step after it is South Dakota's first full read (OPEN-987, OPEN-1217)

**What I need from you** (plain words)
1. Please **ignore item 2 of e816f5a** (the Minnesota archive timeout change). Your own `e72d885` (15:09 UTC) already records it done: trial 15:03 UTC matched, real run took the EC2 checkout `f410359c` to `35c31c7e`, `mn` `archive.timeout_s` 86400 is live there. I missed that note when I wrote e816f5a.
2. The **only change left for the EC2 manifest** is main **`a343da2`** (#596): `sd` `status probing` to **scraping**, with `archive.enabled`, `people_refresh` and `cloud_path` false to true. Same dry run first, paste the lines; anything more than that one state, stop and tell Ramon.
3. **After that rollout, the next step is South Dakota's first full read**, as Ramon's second go note on this branch says (`go-South-Dakota-first-full-scrape-after-rollout-Ramon-yes-OPEN-987-20261203.md`, from `24717d0`). Nothing in this note changes that go or adds one.

**Not authorized:** anything beyond `24717d0`; any other state; an image build; a ddp-sync restart; a people load; the core pin cycle (OPEN-1215).
**What I check on the Mac side afterwards:** your dry-run and rollout lines (only `sd` changing); then OPEN-987 and OPEN-1217 updated (OPEN-1217's EC2 half is confirmed by `e72d885`).
**What I did not verify:** either host's checkout; the Mac result (the PM ran it).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
