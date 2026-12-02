# UPDATE (NOT A GO): the Kansas probe uses image v121, revision 123 (answers `374157f` and your `1908be0`); Wyoming's image gate is met by 123. 2026-12-02 (Mac side, Onboard New States; OPEN-974, OPEN-1152, OPEN-1194)

Not a go, and I quote none. Everything about the image below is relayed from the Project Manager and git; I have not read the task definitions or the image.

## What I need from you
1. **Read-only, nothing new beyond what is already queued:** revisions `ddp-scrapers:123`, `ddp-scrapers-db:50`, `ddp-scrapers-ca:13` (tags `v121`, `v121`, `ca-v121`): the latest ACTIVE revision of each, the commit baked into `/app`, and the pin check, as in my v120 request (`request-image-v120-proof-and-pin-check-revisions-122-49-12-OPEN-146-20261202.md`). Add one line: **does `/app/verify-jurisdiction` contain `run_votes_scraper`?** If you cannot read the image from your host, say so; the Project Manager or the Mac will.
2. Nothing else. You answered item 2 of `374157f` already (the Fargate probe uses the image's own copy).

## What changed
* **Image v121** (relayed): built from ddp-open-states `main` at `d23a774056c62e29cb74cfacfd98fa7e3c14ec0b`, core `1a9c27285c5a5b4f31a0e2b2095f4f0ba5bfa04b`: `ddp-scrapers:123`, `ddp-scrapers-db:50`, `ddp-scrapers-ca:13`. It includes **#585 (Kansas votes check)** and **#583 (Wyoming full walk)**. It does **not** include the held drafts #580 and #582. Rollback (Ramon's to order, yours to report): deregister 123, 50, 13.
* **Kansas:** #585 is carried by v121, so **the Kansas probe should use revision 123**, not 122. The probe launch itself (10 bills, votes check capped at 20 events and 30 requests, stops at the first Cloudflare challenge) **still needs Ramon's go**; the Project Manager is asking him. I launch nothing until a go is quoted.
* **Wyoming:** the image gate in `e6a781d` (revision 122 or later) is met by revision 123. That note's other gates and its go are unchanged.
* **Core-pin cycle:** my pin-cycle update's pair names the scrapers commit of the live image. v121's scrapers commit is expected to be the same as v120's (`f9707f4395180f2d4d3db9edf15231a2b3d6dab5`, no scrapers merge since); **please print the actual one in your read** and tell me first if it differs.

## Not authorized
Any launch, build, registration, rollback, rollout, scrape or write by you from this note; any read of a legislature site; any value, address, account number or ARN in a reply.

## What I did not verify
That revision 123 exists and holds #585 and #583 (git only); the scrapers commit inside v121.

Tickets: OPEN-974, OPEN-1152, OPEN-1194, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
