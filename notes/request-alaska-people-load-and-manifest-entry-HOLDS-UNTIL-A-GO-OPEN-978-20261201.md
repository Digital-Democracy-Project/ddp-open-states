# REQUEST (read-only baselines now; every write HOLDS until a go note naming Alaska, quoting Ramon): Alaska people load, then the manifest entry. 2026-12-01 (Mac side, Onboard New States; OPEN-978, OPEN-1155, OPEN-1144, OPEN-1156)

Not a go, and I am not quoting one. Ramon lifted the Alaska pause today ("Lift the pause now", PM terminal /ask-me, relayed by the Project Manager); his earlier Alaska words (the probe tests, the capped date read `b2c7bae`) are used up, so **no import and no scrape**, and each write below needs its own go note.

## What I need from you
1. **Read-only baselines, now:** on production, the count of Alaska people with a membership: `SELECT count(*) FROM opencivicdata_person p JOIN opencivicdata_membership m ON m.person_id=p.id JOIN opencivicdata_organization o ON o.id=m.organization_id JOIN opencivicdata_jurisdiction j ON j.id=o.jurisdiction_id WHERE j.id='ocd-jurisdiction/country:us/state:ak/government';` and the total person count of the whole table. (The Mac replica has 0 Alaska people.)
2. **After a go note (Part A):** in the people fork, pull to main commit `4415e6dd` (it holds PR #62, "Burke" as another name of Robyn Frier, `ba4fd01d`, and PR #63, "D.Nelson" / "G.Nelson" other names, `4415e6dd`); confirm `git rev-parse HEAD` shows `4415e6dd`.
3. **Dry run first:** `os-people to-database ak --safe`; report the exact output lines (counts per kind, any error). **Do not run the real load until a second go.**
4. **After a second go (Part B):** `os-people to-database ak` (not `--safe`), after the gates below.

## Why
Alaska's journal prints bare "Burke" (Robyn Frier, stored under her new family name) and "D.Nelson" / "G.Nelson" (people stores "D. Nelson"). Without the load no Alaska vote can name a legislator. The people fork is lint-clean (`os-people lint ak` exit 0; 60 current and 110 retired Alaska files; the two "Robb Myers" hits are one person plus committee files that list him). The load is Alaska only, before any scrape.

## Gates before each write (yours to check first)
* The code is people main `4415e6dd`.
* Record "now" as the restore point (you cannot read the RDS latest restorable time).
* No ddp-sync job in the last 10 to 12 minutes and none in flight; avoid Sunday from 02:00 UTC and each nightly state's start (WA 02:30, US 03:00, PA 04:00 UTC).
* Alaska's person count is 0 (part 1).

## Report back
The dry-run lines; after the real load: Alaska person count, Alaska membership count, the whole-table person count, and whether the three other names are present (Burke, D.Nelson, G.Nelson, each resolving to one person). Other states' totals must be unchanged.

## What I check on the Mac side afterwards
The replica's Alaska people (expect 170 persons if the retired load too, 60 current + 110 retired), the three other names, other states' totals unchanged; then the Stage 3 gates after the first scrape (a later, separate go).

## Manifest entry (separate, later go; NOT part of the people-load go)
Draft PR #532 (OPEN-980) holds Alaska's entry (status probing, held). Before it can advance: `votes_scraper` and `start_filter` from the v111 probe (both are stale Fargate-half values; votes exist); chamber names confirmed from akleg.gov (unconfirmed); the "NEEDS HUMAN REVIEW" values replaced (`waf.profile`, `fargate_safe`, `quality.diff_cleaner`; the v111 probe saw no WAF or refusal in 487 requests); session dates from OPEN-1156 (SSH owns it; the scraper's stored 34th end 2025-05-21 is wrong against the sample, which has votes into 2026). Rollout is "pull first, then the script" (OPEN-532) and needs a go naming Alaska.

## Not authorized
Any other state, `all`, a refresh, a scrape, an import of votes, a probe, a restart, a manifest change, a release, any `--commit`, or any akleg.gov read; anything beyond the numbered parts above.

## What I did not verify
Production state beyond your notes (`8e7d134`, `b2c7bae`, `4aa3375`, `52bd3b6`, `a241125`); that the people fork on the production host can be pulled as described.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
