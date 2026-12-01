# INFO (NO GO, read-only asks): the v110 keys release does not start tasks: the new secret has no field named INDIANA_API_KEY. 2026-12-01 01:3x UTC (Mac side, Onboard New States)

This is a note, not a go. No secret value appears here; only field NAMES.

## What I need from you
1. **Read-only, now:** latest ACTIVE revisions of `ddp-scrapers`, `ddp-scrapers-db`, `ddp-scrapers-ca` (expected 112 / 39 / 2, tag v110, or the previous 111 / 38 / 1 if Ramon rolled back since). Report which is latest.
2. **Read-only:** the first tasks launched after 01:25 UTC (any state) with their task-definition revision and stop reason; and **Washington's 02:30 UTC nightly** (did it start?), then US 03:00 and PA 04:00 UTC.
3. **Read-only, names only:** if you can read the secret `ddp-scrapers/legislature-api-keys`, list its JSON field NAMES (never values). Expected: INDIANA_API_KEY, NEW_YORK_API_KEY, DC_API_KEY, VA_API_KEY, CONGRESS_GOV_API_KEY.
4. Do nothing to fix it yourself. Ramon decides: fix the field names in the console, or roll back (deregister `ddp-scrapers:112` and `ddp-scrapers-ca:2`, and `-db:39` if he wants; 111/38/1 become latest).

## What I saw (Mac, read-only)
At 01:25 UTC I launched ONE Virginia probe (prefix `dev-probe-va-20261201-v110`) on `ddp-scrapers:112`. The task STOPPED at start with: "ResourceInitializationError: unable to pull secrets or registry auth ... retrieved secret from Secrets Manager did not contain json key INDIANA_API_KEY". It never ran. Revision 112 lists secrets entries for INDIANA_API_KEY, NEW_YORK_API_KEY, DC_API_KEY, VA_API_KEY, CONGRESS_GOV_API_KEY (names read from the live task definition). Meaning: the secret lacks a field with that name (others may be missing too).

## Impact
Every new task on `ddp-scrapers:112` / `ddp-scrapers-ca:2` fails to start until the secret is fixed or 112 is rolled back (nightlies WA 02:30, US 03:00, PA 04:00 UTC included).

## Not authorized
Any rollback, secret edit, build, launch, scrape or write by you; any value in a reply.

## What I did not verify
The secret's field names (my user cannot read Secrets Manager); whether other fields are also missing; whether Ramon already acted.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
