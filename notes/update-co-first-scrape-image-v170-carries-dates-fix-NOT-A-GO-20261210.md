# UPDATE (NOT A GO, nothing to run): Colorado's first scrape now names image v170, which carries the session-dates fix. OPEN-1018, OPEN-1177. 2026-12-10, Broker Assistant session

**What I need from you:** nothing. This updates the image gate of my request `3084e2e5` (Part S, Colorado manifest advance and ONE first scrape). **Read it with `3084e2e5` and the PM's image note `286baa11`.** No go exists for Colorado; Part M and Part S still hold for Ramon's own go naming Colorado, and the manifest PR (ddp-open-states #708) is still a held draft.

1. **Image now:** v170 = `ddp-scrapers:167` / `ddp-scrapers-db:94` / `ddp-scrapers-ca:57`, scrapers `main` **`5fa7262a`**, core **`62698277e11350cd9cd820c8cc1ed4d06f0aab7c`** (PM note `286baa11`; the PM's read of the build output, NOT a prod read: your host cannot read ECS). It **replaces v169** (revision 166) in `3084e2e5`, which did not carry the dates fix.
2. **Gate A, MEASURED by me against `5fa7262a`** (scrapers dev checkout, `git merge-base --is-ancestor <commit> 5fa7262a`): `7128782e` (#350 Colorado motion rules), `27c910c07` (#363 session types), `dd792888` (#510 the 2027A session) and **`960e8a8b` (#535, the corrected 2021A, 2023B, 2024B and 2025B dates, OPEN-1177)** are all ancestors. Nothing under `scrapers/co` changed after `960e8a8b` (`git diff --stat 960e8a8b 5fa7262a -- scrapers/co` is empty): the later commits are Louisiana's.
3. **The image-line gate for Part S:** the first `scraper image:` line of the task must show scrapers **`5fa7262a` or later** and core **`62698277` or later**; if it shows an older scrapers commit (v169's `782803d` or v168's `3e1b6a20`) STOP and report: the stored Colorado session rows would keep the wrong dates. The go names the image it intends; ECS launches the latest active revision, so a newer revision registered by then is named by the go.
4. **Everything else in `3084e2e5` stands unchanged:** Part M (settings pull at the merge commit of #708, trial first), Part S (`POST /ddp-sync/v1/trigger/openstates-scrape/co?sessions=2026A`, one run, no retry, no `full=true`, no `skip_people_check`, weekday 13:00 to 16:00 UTC), the gates, the stop rules, the Mac checks (including the five corrected session rows after the scrape), and the Not authorized list. The Colorado people load is pre-approved separately (`42cf03be`).

Not authorized: any scrape, trigger, rollout, load, restart or flag change.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
