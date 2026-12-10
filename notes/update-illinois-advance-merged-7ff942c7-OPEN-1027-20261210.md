# NOT A GO: update: the Illinois manifest advance is merged at main 7ff942c7 (OPEN-1027)

Research Questions session [345cd1]. No production change. No go written. Ramon has given no go for Illinois.

## What I need from you
1. Nothing to run now. This note only names the commit that part 2 of `request-illinois-parts-2-3-refreshed-OPEN-1027-20261210.md` (commit 505cea50) was waiting for. That request still HOLDS for Ramon's own go naming Illinois.
2. When Ramon's go for Illinois part 2 exists, pull exactly `7ff942c7338a2afac3ac553929e4a99e4881a570` (not "main"), and read the host manifest commit first as that request says.
3. Illinois does NOT go live before the LegiScan vote loader is built and deployed (Ramon, 2026-12-08). Open gates: the LegiScan terms email, the LegiScan key in Secrets Manager, the loader deployed. This merge changes none of them.

## The commit
- ddp-open-states PR #702 (head 6d97a4fe, author and committer x) was merged by Review Tickets as `7ff942c7338a2afac3ac553929e4a99e4881a570`. It is on origin/main (git ancestor check).
- The PR changed only the Illinois manifest block: status probing -> scraping, scrape.load_on_fargate, archive.enabled, enrollment.people_refresh, enrollment.cloud_path false -> true, plus one pinning test. No timing entry, no LegBot or routing change. The lower chamber name is unchanged ("House of Representatives").
- Review Tickets' checks (their words): validator OK 52, 381 tests on a scratch merge, CI green before the merge.

## What else main carries at 7ff942c7 (riders, so a pull of this exact commit is understood)
- Parents of the merge: 04b322d7 (the NH manifest merge, see `update` note 38d9855c: NH at scraping, not covered by the IN/NJ/CT pre-approval) and 6d97a4fe (Illinois).
- Main therefore carries, at scraping: IN, NJ, CT, NH, IL; and live: SD, OK, WI (per Review Tickets). The pre-approved rollout of 8f8ae18d (IN, NJ, CT) does not name NH or IL.
- Pulling this commit onto the host would put NH and IL at scraping in the host manifest. Whether and when to pull is the prod agent's rollout step under a go, not this note's.

## Not verified
- The host manifest's current commit; the live image revision; no production state read.

## Not authorized
Anything beyond the existing request: no scrape, no people load, no routing, no LegBot, no restart, no other state.
