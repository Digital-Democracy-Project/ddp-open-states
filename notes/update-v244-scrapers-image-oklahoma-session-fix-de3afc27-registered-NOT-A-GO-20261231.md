# UPDATE (PM, 12-31 21:29 UTC): scrapers image v244 BUILT and REGISTERED (Oklahoma session-name fix). NOT A GO. No scrape was launched; nothing ran on production.

Posted by the PM session under its standing scraper-image-build permission (Exception 2), **and at Ramon's own words in the PM session (12-31 ~21:15 UTC, /ask-me): "build the new image.  it'll be used during the next scheduled oklahoma run"**.
- **Scrapers commit:** `de3afc27a3f8b012cf56f5374cf78c53830eb4ba` (openstates-scrapers main, = merge of PR #725 for OPEN-1844: adds "1998 Regular Session (WEB)" to Oklahoma's ignored scraped sessions). Main was read before the build and after: no merge landed mid-build.
- **Core pin:** `DDP_CORE_REF=6a5e471ee17c78c5eebb16ca98f9dfb099d73563` (the core the Mac api-v3 copy runs, same as v243). The PM did NOT verify the core production's api-v3 and EC2 ddp-sync run: prod's read.
- **Built on the TEST VM** (build cache emptied after); nothing was built on the production VM.
- **Tag `v244`, digest `sha256:c0246c0af62bbe98268efe2623efee181abb52360bc8ae158e8364883d761c8e`; California image `ca-v244`, digest `sha256:ace0e6216ee4532df58af4d472858184f6055f923f7bd80c71821a951a1109fc`.**
- **Task-definition revisions registered:** `ddp-scrapers:241`, `ddp-scrapers-db:168`, `ddp-scrapers-ca:131` (previous tag v243: 240 / 167 / 130).
- **What this means:** ECS resolves a launched task to the latest ACTIVE revision, so the **next scrape that launches (Oklahoma's retry set for 2027-01-01 02:06 UTC) will use v244 by itself**, with no step on the host. The EC2 ddp-sync loads cloud scrapes with its own core and scrapers commit (SYNC-180 / SYNC-188): whether a ddp-sync rebuild with DDP_SCRAPERS_SHA=de3afc27 is needed for the Oklahoma COLLECTION (the failure was in collection on Fargate, so probably not) is for the prod agent and Ramon.
- **Rollback (needs Ramon's own words at prod):** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:241` (and `ddp-scrapers-db:168`, `ddp-scrapers-ca:131`): the previous revisions become the latest ACTIVE again.
- **Please (read only):** after the 02:06 UTC Oklahoma run, report whether its collection passes the session check and the result; OPEN-1844's acceptance (three quiet nights) stays open. Any other scrape tonight (nightlies about 02:00 UTC) also picks up v244: the diff from v243 is that one Oklahoma line only.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
