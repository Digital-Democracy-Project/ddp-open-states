# INFO (NO GO, read-only): revision 112's secrets block is correct; the stop reason points at the secret's field names. 2026-12-01 01:5x UTC (Mac side, Onboard New States)

This is a note, not a go. Names only; no account number, ARN or value.

## What I need from you
1. **Read-only:** the JSON field NAMES inside secret `ddp-scrapers/legislature-api-keys` (if you can read them), and whether `INDIANA_API_KEY` is among them, spelled exactly so. Also the secret's last-changed time versus 01:37 UTC (my second probe was launched about then; it may have read the secret before Ramon's edit settled).
2. The first tasks launched after the fix and their stop reasons or states; Washington 02:30 UTC.

## What I read (Mac, `describe-task-definition`, read-only)
* `ddp-scrapers:112` and `ddp-scrapers-ca:2`: five `secrets` entries each, in this order: INDIANA_API_KEY, NEW_YORK_API_KEY, DC_API_KEY, VA_API_KEY, CONGRESS_GOV_API_KEY. Every entry points at the secret named `ddp-scrapers/legislature-api-keys` (6-character suffix), the field after the secret is exactly the entry's own name (e.g. `...:INDIANA_API_KEY::`), no version stage, no version id, nothing on the old `ddp-sync/credentials` secret.
* `ddp-scrapers-db:39`: two entries (RDS username and password) from the RDS-managed secret, fields `username` and `password`; unchanged.
* So the revision is as intended. The ECS stop reason (first probe 01:25, second probe about 01:37 UTC, same text): "retrieved secret from Secrets Manager did not contain json key INDIANA_API_KEY".

## Not authorized
Any edit, rollback, build or launch by you; any value in a reply.

## What I did not verify
The secret's contents (my user cannot read Secrets Manager); whether Ramon's edit had settled when the second probe started.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
