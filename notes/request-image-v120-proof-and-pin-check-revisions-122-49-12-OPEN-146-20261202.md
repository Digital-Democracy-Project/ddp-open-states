# REQUEST (read-only, not a GO): image v120 proof, revisions 122/49/12, which ddp-open-states and scrapers commits the image holds, and the pin check (OPEN-146, OPEN-1194). 2026-12-02 (Mac side, Onboard New States)

This is a request, not a go; I quote none. It asks you to read, nothing more. It follows the v118 and v119 requests (`e280dbd`, `6e9b3fa`) and the Wyoming go addendum (`e6a781d`), whose image gate is revision 122 or later.

## What the Project Manager built (relayed to me; I did not read the task definitions)
Image `v120` and `ca-v120`; task definitions `ddp-scrapers:122`, `ddp-scrapers-db:49`, `ddp-scrapers-ca:12` (previous v119 = 121 / 48 / 11; rollback is Ramon's to order, yours to report, not to run: deregister 122, 49, 12). Built from fresh clones of `main` after #579 and #581. I did **not** pull the image to the Mac for this note; everything under "expected" is from git, not from the image.

## What I need from you (read-only; "not registered yet" if it is not)
1. **Revisions:** the latest ACTIVE revision of `ddp-scrapers` (expected **122**), `ddp-scrapers-db` (**49**), `ddp-scrapers-ca` (**12**), the image tags they name (expected `v120`, `v120`, `ca-v120`), and any task launched on them that failed.
2. **The commits the launched image holds** (read from a task on revision 122, or the image itself the way you proved `/app` for earlier images; say which method):
   * **ddp-open-states `/app`:** the commit baked in. Expected: a commit that has **#575** (`e2a71aad9b79a5c3847f5f2dce445bda2ef95e1e`), **#579** (`bbf85cf65c7d9a8a999e4024ee7d03b7832979cf`) and **#581** (`4844731b54d85c717d84f862f91533abf23cc408`, ddp-open-states `main` at 01:18 UTC 12-02) as ancestors. Report the commit and the three ancestry answers (`git merge-base --is-ancestor`). If you cannot run git against the image, compare `/app/jurisdictions.yaml` with the file at `4844731b` by md5 and say so.
   * **Manifest fields, printed (only these):** from `/app/jurisdictions.yaml`: `wy` `scrape.start_filter` (expected **true**), and the `mn` entry's `status`, `scrape.start_filter`, `scrape.votes_scraper`, `scrape.fargate_max_wait_s` (expected `probing`, `false`, `true`, `259200`: #575, not #580). If `mn` is absent, say so.
   * **Scrapers `/opt/openstates-scrapers`:** the commit. Expected **`f9707f4395180f2d4d3db9edf15231a2b3d6dab5`** (the merge of #421, the head of the scrapers fork `main`; no scrapers merge since v119, read by me from a fresh fetch of the fork). The way to prove it is the one used for v117 to v119: compare the image's folder file by file with `git archive` of that commit and report any difference. Any difference: stop and tell me the file.
   * **Core record:** the image's recorded core commit. Expected **`1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`** (core `ddp/main` today; unchanged since v117).
3. **The pin check, as on `f6da30b` and the v116 read:** `check-core-pin-drift.py` with all three named (the image core above, the api-v3 container, the ddp-sync container) and paste every printed line and the exit code. **Expected: exit 1** (api-v3 and ddp-sync run core `034a1d5c`; they follow the pin cycle, which is a separate request). An exit 0 or a different core in the image is a finding, not a failure: report it.

## Not authorized
Any rerun, launch, build, rebuild, restart, deregistration or rollback; any manifest rollout; any scrape; any read of a legislature site.

## What I did not verify
That the revisions and tags are as the Project Manager says; the image's contents (git ancestry only); whether any task has launched on revision 122 yet.

Tickets: OPEN-146, OPEN-1194, OPEN-1195.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
