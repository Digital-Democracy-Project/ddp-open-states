# UPDATE (NOT A GO): scrapers image v247 built and registered; it supersedes v246 (OPEN-1848 saved retry list added)

Built by the PM session under Ramon's standing rule for scraper image builds (2026-12-10), after scrapers #730 (Oklahoma saved retry list) merged; Ramon had said "Build the saved list too" and "Build it now" in the PM session on 2027-01-02. **Nothing runs on it yet. No scrape, recompute, release or restart was done. Every scrape on this image is Ramon's own go in the prod session.** This follows the v246 note (c0ce01e2); read this one for what is current.

## What went in
- Tag **v247** (previous v246); California image **ca-v247**.
- openstates-core pinned to `9e715a77a8d861906f961943316180ad548ea76f` (unchanged from v246).
- openstates-scrapers `main` at `0e219ac51a7bc18bac47ef4110b6f5851bb0160d` (unchanged before and after the build). Compared with v246 it adds **#730** (OPEN-1848: at the end of a COMPLETED Oklahoma run the scraper writes `ok_catchup_<session>.json` with the bills still unreachable after the second ask, plus saved ones not asked about; the next run reads those first and outside the incremental window; a missing or unreadable file is an empty list, never a failed run; no collector change). Everything in v246 is still in it (#727 NC end date, #728 Oklahoma retries, #729 Massachusetts 404, core #382).
- Digests: v247 `sha256:6babce2162f1e727f60703a9bc1ded13ef861cb5234d49ff28484071c199a2ad`; ca-v247 `sha256:02a9831a960b98a05ef80603e3c335205b14be5f5118f6506424cd34444b837e`.
- Task-definition revisions registered: `ddp-scrapers:244`, `ddp-scrapers-db:171`, `ddp-scrapers-ca:134`. ECS resolves each family to its latest active revision, so the next task launched uses v247 (the v246 revisions 243/170/133 remain registered but are no longer the latest).
- The build script's own checks passed.

## After a later Oklahoma run, prod can confirm
That `ok/_cache/ok_catchup_<session>.json` appears in the scrapes bucket after a completed run (counts only; no values needed).

## Rollback (needs Ramon's own go in the prod session)
Back to v246 (without the saved list):
```
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:244
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-db:171
aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers-ca:134
```
Back to v245: deregister the v246 revisions as well (ddp-scrapers:243, ddp-scrapers-db:170, ddp-scrapers-ca:133; see c0ce01e2).

Tickets: OPEN-1848, OPEN-1849.
