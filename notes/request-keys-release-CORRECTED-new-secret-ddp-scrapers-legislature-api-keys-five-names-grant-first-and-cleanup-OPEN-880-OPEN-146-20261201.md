# REQUEST (NOT A GO, read-only for you): the keys release, CORRECTED: a NEW secret just for the state legislature API keys, the grant on THAT secret, the release with five names, what breaks without the grant, and the cleanup. Replaces steps 1 to 4 of `9ca0312` and the order in `c64c23d`. 2026-12-01 (Mac side, Onboard New States; OPEN-880, OPEN-146)

This is a request, not a go, and I am not quoting one. **Ramon's plan change (relayed by the Project Manager, his words): "it looks like the Congress and Virginia API keys are still in the task definition and we never gave the ddp-scraper-execution-access role the ability to read the secret ... please help me set up a new secret just for the state legislature API keys and provide access to this role."** The Project Manager walks him through the AWS Console. **Nothing has been run by me.** No value, ARN, account number or role name is written here; every command reads what it needs at run time.

## The new shape
* **New secret `ddp-scrapers/legislature-api-keys`**, json fields (the exact names): `INDIANA_API_KEY`, `NEW_YORK_API_KEY`, `DC_API_KEY`, `VA_API_KEY`, `CONGRESS_GOV_API_KEY`. (Ramon creates it and copies the five values himself; the Indiana, New York and DC values come from `ddp-sync/credentials`, the Virginia and Congress values from the current plain settings; never pasted anywhere.)
* **An inline read-only policy for the scraper execution role on THAT secret only** (not on `ddp-sync/credentials`, whose other fields ddp-sync's own services use).
* **The release** (`deploy-scrapers-image.sh`, OPEN-880's mechanism) moves all five names on `ddp-scrapers` from plain to secrets; `ddp-scrapers-ca` copies the new revision, so it carries them too.

## What I confirmed in the script (`deploy-scrapers-image.sh` on `main`, lines 226 to 262)
* **Exact form:** `COLLECTION_PLAIN_TO_SECRET=INDIANA_API_KEY,NEW_YORK_API_KEY,DC_API_KEY,VA_API_KEY,CONGRESS_GOV_API_KEY` and, **for each name**, `TASK_<NAME>_SECRET_ARN="<secret ARN>:<NAME>::"` (the value must be a Secrets Manager ARN, or `ARN:json-key::` with a non-empty key; the script refuses anything else, and refuses a name without its variable). For each name it adds a `secrets` entry and **removes the plain entry**; it refuses a result that would hold a plain value and a secret for the same name. The printed line is `ddp-scrapers: secrets entries set for <the five names>; plain entry removed for: CONGRESS_GOV_API_KEY, VA_API_KEY` (**the other three were not present**).
* **`ddp-scrapers-db` (load and archive) still holds plain `VA_API_KEY` and `CONGRESS_GOV_API_KEY`** (read from the live revision 38). **The script's own design says those tasks never read scraper API keys** (OPEN-880: "the load and archive tasks never read the scraper API keys", so the optional `DB_DROP_PLAIN_ENV=VA_API_KEY,CONGRESS_GOV_API_KEY` removes them from the DB family only and refuses if the name remains). **It looks safe to drop there, but it is a separate decision and a separate, later run:** first prove the collection family on the new secret (below); then run once more with `DB_DROP_PLAIN_ENV` and watch one Virginia and one US load and archive finish. Dropping them in the same run as the move would put two changes in one release.

## What breaks if the role cannot read the new secret (why the grant is checked BEFORE the build)
ECS reads every `secrets` entry when it starts a task; **if the execution role cannot read the secret, the task does not start** ("unable to pull secrets"). After the release **every new `ddp-scrapers` task fails to start: all collection scrapes, the probes, and the California family, including the LIVE Virginia and US collection runs and every nightly (Washington 02:30, US 03:00, Pennsylvania 04:00)**; loads and archives are unaffected (the DB family has its own role and secrets). **Recovery is quick but visible:** deregister the new `ddp-scrapers` revision (the previous one with the plain keys becomes latest again). **So the grant check must print `allowed` before the build, and the release should run when no collection task is starting soon** (not within 20 minutes of 02:30, 03:00 or 04:00 UTC or Sunday 02:00).

## The steps (Ramon's own, in this order; commands from his terminal with his own AWS login; Console is equivalent)
**Step 1, names check on the NEW secret (read-only; prints yes/no, never a value). Expect five `True` and `empty: []`:**
```
export AWS_DEFAULT_REGION=us-east-1
aws secretsmanager get-secret-value --secret-id ddp-scrapers/legislature-api-keys --query SecretString --output text | python3 -c 'import json,sys; d=json.load(sys.stdin); want=["INDIANA_API_KEY","NEW_YORK_API_KEY","DC_API_KEY","VA_API_KEY","CONGRESS_GOV_API_KEY"]; print({k:(k in d) for k in want}); print("empty:",[k for k in want if k in d and not str(d[k]).strip()])'
aws secretsmanager describe-secret --secret-id ddp-scrapers/legislature-api-keys --query KmsKeyId --output text
```
Expect the last line `None` (the default key); a key id means the role also needs `kms:Decrypt` on it.
**Step 2, the read grant on THAT secret only, BEFORE the release:**
```
SECRET_ARN=$(aws secretsmanager describe-secret --secret-id ddp-scrapers/legislature-api-keys --query ARN --output text)
ROLE_ARN=$(aws ecs describe-task-definition --task-definition ddp-scrapers --query 'taskDefinition.executionRoleArn' --output text)
ROLE_NAME=${ROLE_ARN##*/}
printf '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"secretsmanager:GetSecretValue","Resource":"%s"}]}' "$SECRET_ARN" > /tmp/ddp-scrapers-read-legislature-keys.json
aws iam put-role-policy --role-name "$ROLE_NAME" --policy-name ddp-scrapers-read-legislature-api-keys --policy-document file:///tmp/ddp-scrapers-read-legislature-keys.json
```
(`ddp-scrapers` and `ddp-scrapers-ca` use this same execution role, read from the live revisions; the DB family has another.) Expect no output. **Rollback of step 2:** `aws iam delete-role-policy --role-name "$ROLE_NAME" --policy-name ddp-scrapers-read-legislature-api-keys`.
**Step 3, the grant check: must print `allowed` (do not go on otherwise):**
```
aws iam simulate-principal-policy --policy-source-arn "$ROLE_ARN" --action-names secretsmanager:GetSecretValue --resource-arns "$SECRET_ARN" --query 'EvaluationResults[0].EvalDecision' --output text
```
**Step 4, the release (same terminal; a fresh clone; a quiet window):**
```
rm -rf /tmp/ddp-deploy-src && git clone -q --depth 1 https://github.com/Digital-Democracy-Project/ddp-open-states.git /tmp/ddp-deploy-src
COLLECTION_PLAIN_TO_SECRET=INDIANA_API_KEY,NEW_YORK_API_KEY,DC_API_KEY,VA_API_KEY,CONGRESS_GOV_API_KEY \
TASK_INDIANA_API_KEY_SECRET_ARN="$SECRET_ARN:INDIANA_API_KEY::" TASK_NEW_YORK_API_KEY_SECRET_ARN="$SECRET_ARN:NEW_YORK_API_KEY::" \
TASK_DC_API_KEY_SECRET_ARN="$SECRET_ARN:DC_API_KEY::" TASK_VA_API_KEY_SECRET_ARN="$SECRET_ARN:VA_API_KEY::" \
TASK_CONGRESS_GOV_API_KEY_SECRET_ARN="$SECRET_ARN:CONGRESS_GOV_API_KEY::" \
bash /tmp/ddp-deploy-src/deploy-scrapers-image.sh
```
**Expected:** the `secrets entries set for ...; plain entry removed for: CONGRESS_GOV_API_KEY, VA_API_KEY` line, `RDS secret in ddp-scrapers: no`, `RDS secret in ddp-scrapers-db: yes`, three `registered ...` lines with rollbacks, `DONE`. It is also the next image (v110): what it carries is named in `e3ea593`'s follow-up. **Rollback:** the three deregister lines the script prints (the previous revisions, with the plain keys, become latest again) plus the step-2 line.
**Step 5, prove it before the next nightly (the Mac launches; you read):** I launch **one small Virginia probe** (the Virginia key is a secret now: if the task starts and gate A passes, the injection works) and, once the Indiana, New York and DC keys are there, those three probes; you read them. If the Virginia probe's task does not start ("unable to pull secrets"), the grant is wrong: stop, report, and Ramon deregisters the new revision.

## The cleanup, LATER (not in this release; its own go)
After the release is proven (the Virginia probe, then one live Virginia nightly and the US run on the new revisions): (1) **remove the `INDIANA_API_KEY`, `NEW_YORK_API_KEY` and `DC_API_KEY` fields from `ddp-sync/credentials`** (they were stored there first; ddp-sync's own fields stay); (2) the separate `DB_DROP_PLAIN_ENV` run above; (3) **rotate the Virginia and Congress keys** if Ramon wants (they were plain text in three task definitions for a long time).

## What I need from you (read-only)
After Ramon reports step 4: **read the new `ddp-scrapers` revision's secret NAMES (the five; I read them from the Mac too) and that `VA_API_KEY` and `CONGRESS_GOV_API_KEY` are no longer plain settings on it**, and Part 2 as in `9b49c6a`; read the Virginia probe's report.

## Not authorized
Any AWS change by you (IAM, ECS, Secrets Manager); any build, registration or rollback; any key value anywhere; any scrape, load or probe launch.

## What I did not verify
That the new secret exists and holds the five fields (step 1 tells); the execution role's current policies (the Mac cannot read IAM); how the script behaves with five names at once (the logic is per name; I have not run it).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
