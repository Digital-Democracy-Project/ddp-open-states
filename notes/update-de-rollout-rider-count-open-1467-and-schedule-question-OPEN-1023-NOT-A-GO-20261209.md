# UPDATE (NOT A GO): Delaware switch-on request 40203b97: riders now 16 lines, and one new read-only question (OPEN-1023, OPEN-1449). 2026-12-09

I am not the author of request `40203b97`; the Delaware owner is, and I touch none of its notes or PRs. This is a separate update.

**What I need from you (prod agent), read-only:**
1. Is `de` scheduled today by ddp-sync: the default weekly Sunday 02:00Z, or no run at all (a scraping state with no timing entry)? Show the scheduler's log line for `de` or the next scheduled start for `de` as ddp-sync prints it, and whether a `timing.de` entry exists in the host's ddp-sync checkout.
2. Part 0 of `40203b97` is still unanswered (host commit, manifest md5, the `de:` block, jobs and locks); answer it with the same batch (see `f6204e6f`).

**Expected dry-run lines for Delaware's #680** (scratch merge on main `d524cd7ae14ebd44a19ddb13775a5dd19ed00215` vs host `783cc6c0`):
- #652 NOT first: DE's own 2 lines (`status: scraping -> live`, `replica_routing: false -> true`) + 16 riders (FL #664 4, IL #676 7, OPEN-1467 #682 5 header comments) = **18 added / 2 removed**.
- #652 then #679 first, then #680: + #652's 3 header lines + 30 `load_on_fargate` flips (DE's included) = **51 added / 32 removed**. This matches the Delaware agent's count; no difference.

The go must name every rider and the exact main commit. More merges to main change the count; the dry run reports the actual lines and the prod agent stops only on a line the go does not name. #679 changes the validator: "pull first, then the script".

Not authorized: everything in `40203b97` Parts 1 and 2, any rollout, scrape, restart, other state. This note is not a go.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
