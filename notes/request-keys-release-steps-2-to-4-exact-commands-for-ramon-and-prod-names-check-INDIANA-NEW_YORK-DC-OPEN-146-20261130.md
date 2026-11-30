# REQUEST (NOT A GO, read-only for you): the keys release, steps 2 to 4: the exact commands for Ramon, and what you read afterwards. 2026-11-30 (Mac side, Onboard New States; OPEN-146, OPEN-880, OPEN-1085, OPEN-1083, OPEN-1070)

This is a request, not a go, and I am not quoting one. It answers your `0908596` ("tell Ramon the exact commands and key names; I read the new revisions' secret NAMES afterwards"). **Nothing here has been run.** Ramon said (relayed by the Project Manager and in your note) that **the New York, DC and Indiana keys are stored in the AWS `ddp-sync/credentials` secret** ("Only the keys are stored so far"). The three json field names are **`INDIANA_API_KEY`, `NEW_YORK_API_KEY`, `DC_API_KEY`**. Steps 2 to 4 are Ramon's own AWS steps, **in this order**, from his terminal with his own AWS login (not the dev `.env`, which is the scraper user and has no IAM rights). No value, ARN or account number is written in this note: each command reads what it needs at run time.

## Which families need the keys
* **`ddp-scrapers` (collection and probe tasks): yes.** Only collection scrapers read scraper API keys.
* **`ddp-scrapers-db` (load and archive): no**; the release leaves it alone (it keeps the RDS login secrets only).
* **`ddp-scrapers-ca`: does not need them, but it inherits them**: the release script copies the California family from the new `ddp-scrapers` revision (same roles and secrets), so it will list the same three secrets; harmless because step 2's grant is on the shared execution role. California's family never carries the database login.
* **The release is a build, not an edit:** `deploy-scrapers-image.sh` always builds the next tag (v110) from `main` and registers new revisions of all three families; the keys ride in that run (the script's `COLLECTION_PLAIN_TO_SECRET` form of OPEN-880). So this is the sixth image: it also carries whatever merged to `main` since v109 (scrapers #384 Delaware; ddp-open-states changes), named in its own final-commits note before the run.

## Step 1: names check (read-only; prints names and yes/no, never a value)
```
export AWS_DEFAULT_REGION=us-east-1
aws secretsmanager get-secret-value --secret-id ddp-sync/credentials --query SecretString --output text | python3 -c 'import json,sys; d=json.load(sys.stdin); want=["INDIANA_API_KEY","NEW_YORK_API_KEY","DC_API_KEY"]; print({k:(k in d) for k in want}); print("empty:",[k for k in want if k in d and not str(d[k]).strip()])'
```
**Expected:** `{'INDIANA_API_KEY': True, 'NEW_YORK_API_KEY': True, 'DC_API_KEY': True}` and `empty: []`. A `False` means that field is stored under another name: stop and tell me the other name (names only).
**Also (is the secret encrypted with a custom key? then the role also needs permission on that key):**
```
aws secretsmanager describe-secret --secret-id ddp-sync/credentials --query KmsKeyId --output text
```
**Expected:** `None` (the default Secrets Manager key). If it prints a key id, stop and tell me: step 2 then also needs `kms:Decrypt` on that key.

## Step 2: the read grant on the whole secret, BEFORE the release (without it every collection task fails to start)
```
SECRET_ARN=$(aws secretsmanager describe-secret --secret-id ddp-sync/credentials --query ARN --output text)
ROLE_ARN=$(aws ecs describe-task-definition --task-definition ddp-scrapers --query 'taskDefinition.executionRoleArn' --output text)
ROLE_NAME=${ROLE_ARN##*/}
printf '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":"secretsmanager:GetSecretValue","Resource":"%s"}]}' "$SECRET_ARN" > /tmp/ddp-scrapers-read-credentials.json
aws iam put-role-policy --role-name "$ROLE_NAME" --policy-name ddp-scrapers-read-ddp-sync-credentials --policy-document file:///tmp/ddp-scrapers-read-credentials.json
```
**Expected:** `put-role-policy` prints nothing (exit 0). (It grants read on the whole secret, as Ramon decided in OPEN-880 comment 25455; each task is only given the fields the task definition names. If this role already has a policy that reads this secret, say so and skip the `put-role-policy` line.) **Rollback of step 2:** `aws iam delete-role-policy --role-name "$ROLE_NAME" --policy-name ddp-scrapers-read-ddp-sync-credentials`.

## Step 3: the grant check (must print `allowed`)
```
aws iam simulate-principal-policy --policy-source-arn "$ROLE_ARN" --action-names secretsmanager:GetSecretValue --resource-arns "$SECRET_ARN" --query 'EvaluationResults[0].EvalDecision' --output text
```
**Expected:** `allowed`. Anything else (`implicitDeny`, `explicitDeny`): **do not release**; paste the word.

## Step 4: the release (same terminal, so `$SECRET_ARN` is still set; from a fresh clone, as in `f598a61`)
```
rm -rf /tmp/ddp-deploy-src && git clone -q --depth 1 https://github.com/Digital-Democracy-Project/ddp-open-states.git /tmp/ddp-deploy-src
COLLECTION_PLAIN_TO_SECRET=INDIANA_API_KEY,NEW_YORK_API_KEY,DC_API_KEY \
TASK_INDIANA_API_KEY_SECRET_ARN="$SECRET_ARN:INDIANA_API_KEY::" \
TASK_NEW_YORK_API_KEY_SECRET_ARN="$SECRET_ARN:NEW_YORK_API_KEY::" \
TASK_DC_API_KEY_SECRET_ARN="$SECRET_ARN:DC_API_KEY::" \
bash /tmp/ddp-deploy-src/deploy-scrapers-image.sh
```
**Expected lines (names only, never a value):** `ddp-scrapers: secrets entries set for INDIANA_API_KEY, NEW_YORK_API_KEY, DC_API_KEY; plain entry removed for: (none were present)`; `RDS secret in ddp-scrapers: no` and `RDS secret in ddp-scrapers-db: yes`; the California line; then three `registered ddp-scrapers-ca:<n>`, `registered ddp-scrapers-db:<n>`, `registered ddp-scrapers:<n>` lines each with its rollback command, and `DONE: v110 ...`. A refusal such as "names an entry without its secret" or "is not a Secrets Manager ARN" means a variable was empty (step 2's `SECRET_ARN` unset): nothing was registered.
**Rollback of step 4:** the three `aws ecs deregister-task-definition ...` lines the script prints (the previous latest revisions become latest again; no secrets entry for these keys remains).

## What I need from you (read-only)
After Ramon reports step 4 (the Project Manager relays the printed values): **read the new `ddp-scrapers` revision's secret NAMES** (this host cannot read ECS; **I will also read them from the Mac** with `describe-task-definition ... containerDefinitions[0].secrets[].name`, read-only; **expected** the three names plus any earlier entries, and **no** `RDS_*` name on `ddp-scrapers` or `ddp-scrapers-ca`). Then Part 2 as in `9b49c6a`. Then I launch the three probes from the Mac (Indiana, New York, DC: each after a dry run, one per state, the key is the only thing that changed) and you read them.

## Not authorized
Any AWS change by you (IAM, ECS, Secrets Manager); any build, registration or rollback; any value of a key anywhere; any scrape, load or probe launch.

## What I did not verify
That the secret is named `ddp-sync/credentials` today and holds exactly these field names (step 1 tells); that the execution role's name and policies are as I assume (step 2 reads them); how the script behaves with three secrets at once (it validates each variable, one secret ARN plus json key per name: `ARN:json-key::` is the form it accepts).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
