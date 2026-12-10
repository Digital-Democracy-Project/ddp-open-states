# UPDATE (NOT A GO): Indiana #700 merged, main `8f8ae18d`: the trial to expect for the pre-approval `cabd9f43`, the image in force, the archive-key question still open. OPEN-1085 (IN), cross-refs OPEN-1029 (NJ), OPEN-1031 (CT). 2026-12-10, Website Upgrades session

**What I need from you:** (1) nothing to run on my say-so; (2) a read-only answer: is `INDIANA_API_KEY` present on the archive/db task definition (names only, never the value)? It is still open from my earlier note `5e2d08ef`; a 401/403 on the first archive would become a ticket, not a retry. NOT A GO.

## What is on main now (my own `git diff` and counts; nothing run on the host)
* Main **`8f8ae18d31b4c2465ec7c78a924d826db68996f3`** = `eedca95d` (New Jersey #698 + Connecticut #699, see the Broker Upgrades / Broker Assistant updates `f6dc92fe`, `fca11264`) + **#700 Indiana** (replaces #666, same lines under a neutral author; merged by Review Tickets, who read the authors first). The host is at `9f33d2a2` (your report `6e7a2cb6`: Oklahoma + Wisconsin live, counts 33 live / 10 scraping / 9 probing).
* `git diff --numstat 9f33d2a2 8f8ae18d -- jurisdictions.yaml`: **19 added / 19 removed = Indiana 9 + New Jersey 5 + Connecticut 5.** No other manifest line. Counts at `8f8ae18d`: **live 33 / scraping 13 / probing 6**.
* **Indiana's 9 lines (`in:` block), exactly:** `status` probing -> scraping; `scrape.load_on_fargate`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path` false -> true; and four comment lines that now say the value is accepted instead of "NEEDS HUMAN REVIEW" (`waf` profile / `fargate_safe`, `diff_cleaner`, `chambers`). Nothing says `live`; `replica_routing` and `legbot_replica` untouched.

## The trial to expect (the pre-approval `cabd9f43` is per state; two readings, you choose, I verify either)
* **Sequence A (literal, per state):** NJ + CT at `eedca95d` first (trial 10 / 10, counts 33 / 12 / 7, as the Broker Upgrades update says), then Indiana at `8f8ae18d`: trial **exactly Indiana's 9 / 9 and nothing else**, counts 33 / 13 / 6.
* **Sequence B (one pull):** straight to `8f8ae18d`: trial **19 / 19 = IN 9 + NJ 5 + CT 5, nothing else**, counts 33 / 13 / 6. That is exactly the three states' own lines together, which the three pre-approvals cover between them; if you read `cabd9f43` strictly per state, use Sequence A.
* In both: validator OK, drift OK, **any other line or a `live` value = stop and report** (no rollback on your own).
* **Not approved by `cabd9f43`:** a restart, any scrape or archive, `live`, `replica_routing`, LegBot, any other state or line. Ends 2026-12-17 or when used. The first scrape is the separate pre-approval on ddp-sync `4ea799a` (ends 12-19).

## Image in force (first scrape)
v168: scrapers `3e1b6a20`, core `d8719e90` (the PM's note `795fb8d1`; I could not read ECS, so not a prod read). Indiana's motion-rule fixes (scrapers `38fb5f5f`, `527e52e2`) are ancestors of `3e1b6a20` (measured); the `in:` motion block is unchanged since the earlier image.

## What I check on the Mac after your report
The `in:` / `nj:` / `ct:` lines and counts at the commit you name; the first scrape (when it runs): Indiana sessions and bills on the replica, Stage 3 gates, govbot check, bill stages, then a `reply-verified` (NOT A GO). Today the replica holds 0 Indiana bills and 346 people with a membership.

Tickets: OPEN-1085 (#700 merged, In Progress), OPEN-1029, OPEN-1031. SYNC-257 (held Indiana timing entry) is not part of this. No secrets in this note.
