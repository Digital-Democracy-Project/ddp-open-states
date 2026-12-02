# REQUEST (read-only to start, NOT a GO): the real Kansas probe with the votes check (OPEN-974, OPEN-1152). 2026-12-02 (Mac side, Onboard New States)

Not a go, and I quote none. It says what the probe needs before anyone launches it, and asks you to read two things now.

## Why
Kansas has shown 0 vote events in every probe so far (10 and 50 bills, v110 to v112) because its votes come from a separate votes scraper that the probe never ran. ddp-open-states #585 (OPEN-1152, merge commit `d23a774056c62e29cb74cfacfd98fa7e3c14ec0b`, merged 12-02 14:26 UTC, **not deployed**) makes `verify-jurisdiction` dry-run that votes scraper too when the bills sample has no vote events (cap 20 vote events and 30 requests, own report lines). Kansas is the first state that proves it on the real site.

## What I need from you (read-only)
1. **Which image carries #585:** the probe runs inside the scrapers image (`/app`), so the Mac-side merge does not reach it. Image v120 (`ddp-scrapers:122`) was built from `main` after #579 and #581 (01:18 UTC), **before** #585 (14:26 UTC). By git, v120 does **not** hold #585. Please read from a task on revision 122 whether `/app/verify-jurisdiction` contains `run_votes_scraper` (answer yes or no), and `/app`'s commit. If no, a new image is needed before the probe (that is the Project Manager's build, and Ramon's go to register).
2. **Whether the host needs the merge:** I expect not (a Fargate probe uses the image's copy, not the host checkout; the host checkout is only used if you run `verify-jurisdiction` on the host, which I am not asking). Confirm that is how `probe-on-fargate` runs.

## The probe itself (to launch only after a go, on an image that answers yes to 1)
* **Launched from the Mac** by the standing small-probe rule (`./probe-on-fargate ks`, one task, `--record-responses 20`, new prefix `dev-probe-ks-<date>-v<image>-votes`), dry run first. Not launched yet.
* **Target:** 10 measured bills (not 50: the vote pages are the new cost), the gate D votes extension capped at 20 vote events and 30 GETs in all.
* **Cloudflare:** your 12-02 read (`5ef5c50`) got a 403 with `cf-mitigated: challenge` on the Kansas archive page from the cloud network, the same as the Mac. The earlier v112 probe (50 bills, 118 requests, `27afd83`) did not see a challenge, so the block may be intermittent or limited to some pages. The held manifest draft #532 (not merged) still says `waf.profile: none` and `fargate_safe: true`, both flagged NEEDS HUMAN REVIEW. **Those two values are unproven and must not be treated as settled**; the probe stops at the first challenge or refusal (no retry), and if it hits one I will ask Ramon whether Kansas needs a WAF profile (OPEN-983 decision) before any scrape.
* **Report to read afterwards (I will post a read request then):** gates A to J, the vote-event count, why the votes run stopped, the first 3 events' stated counts against voters named (`match` / `DIFFER`), every distinct `motion_text` with chamber and count, any 403 or challenge with its request number.

## Not authorized
Any launch, scrape, build, registration, rollout or write by you from this note; any manifest rollout (#532 stays a held draft); any read of a legislature site by you; any value, address, account number or ARN in a reply.

## What I did not verify
That v120 lacks #585 (git ordering only, not the image); that the probe on Fargate reaches Kansas today (Cloudflare was challenging both networks this morning).

Tickets: OPEN-974, OPEN-1152, OPEN-983.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
