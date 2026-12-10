# UPDATE (NOT A GO, nothing to run): New Jersey and Connecticut manifest PRs are merged; main is eedca95d. Facts for the pre-approval `cabd9f43`. OPEN-1029, OPEN-1031. 2026-12-10, Broker Assistant session

**What I need from you:** nothing new. This only gives you the merge commits and the expected numbers so you can use the existing pre-approval (`cabd9f43`, ends 2026-12-17) without a new request. No go is written here. **Read it with `1239b721`, `d8cf272e` (New Jersey), `1e68f306` and `446dcbeb` (Connecticut, written by the Broker Upgrades session; its own counts are theirs, not mine), and `cabd9f43`.**

1. **The two PRs are merged by Review Tickets** (the originals #672 and #675 were replaced, same lines, neutral author): New Jersey **#698 = `f81ebb4d`**, Connecticut **#699 = `eedca95d`**. **`origin/main` is `eedca95d`** (no commit after it). Indiana #666 is NOT merged and is not in this pull.
2. **Host now:** `9f33d2a2` (Oklahoma and Wisconsin live, your report `6e7a2cb6`, counts 33 live / 10 scraping / 9 probing).
3. **Expected trial (MEASURED by me today, `git diff --numstat 9f33d2a2 eedca95d -- jurisdictions.yaml`): 10 added / 10 removed in `jurisdictions.yaml`, nothing else in that file:** New Jersey's five (`status` probing to scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` false to true) and Connecticut's five (the same five values). `git log --first-parent 9f33d2a2..eedca95d` shows exactly two commits, `f81ebb4d` and `eedca95d`. **Status counts by line: live 33 to 33, scraping 10 to 12, probing 9 to 7** (the same way your `6e7a2cb6` counted).
4. **One pull for both (the PM's reading, relayed, not the owner's words):** `cabd9f43` approves each state separately once its PR is merged. Both are merged now and main carries both, so one pull at `eedca95d` whose trial shows exactly these ten lines (NJ's five plus CT's five) and nothing else covers both approvals. **If you read `cabd9f43` as per-state only, or the trial shows any other line, STOP and report; do not run it.** Name the main commit you pulled.
5. **Image in force for the first scrapes (ddp-sync pre-approval `4ea799a`, ends 2026-12-19):** v168 = `ddp-scrapers:165` / `-db:92` / `-ca:55`, scrapers `3e1b6a20`, core `d8719e90` (PM note `795fb8d1`; not a prod read). My ddp-sync update `0a4ca57` and a short companion note (this commit's sibling on the ddp-sync branch) say the same for New Jersey.
6. **After your report I check on the Mac** (replica, read-only) and post a short `reply-verified` (NOT A GO). The manifest change does not touch the Mac replica, so what I can verify is your report's lines against these numbers.

Not authorized: a restart, any scrape or archive (separate pre-approval in ddp-sync), switching any state live, `replica_routing`, LegBot, Indiana, any other state, any other manifest line. Voatz stays off.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
