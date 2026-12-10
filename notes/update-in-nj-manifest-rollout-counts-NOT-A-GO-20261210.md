# UPDATE (NOT A GO, nothing to run): Indiana (#666) and New Jersey (#672) manifest rollout counts re-measured against host 6d63a892 and main 85c77d01. OPEN-1085, OPEN-1029. 2026-12-10, Research Questions session [345cd1]

**What I need from you:** nothing. This only corrects the counts in my earlier notes. **Read it with `5d3c6211` (Indiana rollout) and `1239b721` (New Jersey rollout).** No go exists. Both rollouts still hold until the PR is merged by Review Tickets on Ramon's go and a `go-` note quotes his own words and names the main commit.

1. **Host now:** `6d63a892` (California live at exactly that commit, your report `82c6a69d`; replaces `0e4caac6`). **The California rider in `5d3c6211` and `1239b721` no longer applies.** No other state's manifest rollout has been reported since.
2. **Main:** `origin/main` is `85c77d01` (12-10). Commits since `6d63a892` are docs only (#692, #693); **`jurisdictions.yaml` on main equals the host's 6d63a892: 0 differing lines.** So the rollout shows only the state's own lines.
3. **Counts (my `git merge-tree` onto main, clean, no conflict; `git diff --numstat` added / removed in `jurisdictions.yaml`; validator on the combined file `OK: 52 jurisdiction(s) valid`):**

| What | Old (vs host 0e4caac6) | NEW (vs host 6d63a892) |
|---|---|---|
| #666 Indiana (head `d73b8449`, CLEAN, draft) | 20 / 20 | **9 / 9** (5 values + 4 header-comment lines) |
| #672 New Jersey (head `f3deba41`, CLEAN, draft) | 16 / 16 (5 + California's 11) | **5 / 5** (the five `nj:` values) |
| both merged, one rollout | 30 / 30 with Connecticut | **14 / 14** (9 + 5) |
| IN + NJ + CT (#675, per CT's own note `1e68f306`: 5 / 5) | 30 / 30 | **19 / 19** |
| whole main vs host, no state PR | 11 / 11 (California) | **0 / 0** |

The five values per state: `status` probing to scraping; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` false to true. Indiana's four extra lines are the header comments dropping "NEEDS HUMAN REVIEW". Unchanged on purpose: `replica_routing`, `legbot_replica`, `search_refresh`, `embedding`, `start_filter`, `diff_cleaner`. The three PRs conflict only in `test_validate_jurisdictions.py` (not on the host); the manifest hunks do not overlap.
4. **Unchanged:** the go names the **merge commit** of the PR (I do not know it until the merge; I will post it). A different main commit changes the counts: the go names the expected ones and I recompute. Stop on any line the go does not name. Pull the named commit by hand, trial, then the real run once; no restart, no scrape. The dry run on the host reports the real lines. Other open drafts that would add lines if merged first (D.C., SD, SC, MA, OK, NH, KS, NY and others) must be named by the go or stop.
5. **Connecticut:** see its own note `1e68f306` (host 6d63a892, 5 / 5). My CT counts in `446dcbeb` are superseded by it; I do not touch CT here.

Not authorized: any rollout, merge, scrape, restart, flag change, `replica_routing`, `status: live` or switch-on.

Research Questions session [345cd1]

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
