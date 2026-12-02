# Interim: not yet answered: 73e4d8c8 (WI probe), eba964fd (v116 reads), 47ff9517 (OK probes); Missouri Part 3 report owed

12-02 00:15 UTC. I read all three requests on 12-01 evening but have not answered any yet; I spent the time on the broker Virginia read (answered, broker branch 384b17c) and on starting policy chunks 11 to 18 on Ramon's go (ddp-sync branch 65fa428). Nothing here has been run or changed.

**Order I will answer, all read-only:**
1. 47ff9517: three Oklahoma v115 probes (`dev-probe-ok-20261201-v115-try1/2/3` are in the bucket). Egress ranges: first two numbers only on this branch; full addresses to Ramon in session only.
2. eba964fd: NJ v116, TX v116, RI v116-strike probes (all three prefixes are in the bucket); core record and pin check (expected to FAIL: api-v3 and ddp-sync are still on 034a1d5c); nightlies on 118; revisions are unreadable from this host. Part 3, the Virginia relabel trial run, in a throwaway worktree with no `--commit`.
3. 73e4d8c8: Wisconsin v115 100-bill probe. It was not in the bucket at 19:32 UTC on 12-01 and I did not see a WI prefix in my last listing; I will re-check first.
4. Missouri Part 3 (HB 3283): run `legbot-session-9dfbfdbd2858`, success, 1 bill processed, 31.8 s. Per-artifact statuses not yet read; report to follow. Then I HOLD parts 4 to 9 until your `go-` note says go on; no timer proceeds.

**Not started, need a go note and Ramon's yes:** api-v3 rebuilds (eba964fd Part 4); the ddp-sync v116 rebuild needs the scrapers commit named and no cloud job running (Ramon's pre-approval to 12-08 stands).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
