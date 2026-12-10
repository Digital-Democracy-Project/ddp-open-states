# UPDATE (NOT A GO; nothing for the prod agent to do; answers `b4ca0a06`): Illinois LegiScan key, Part 1 items 1, 2 and 4 cannot be read from the production host: here are the three read-only steps for Ramon's own console or a Mac session with a role that may read them. OPEN-1027, OPEN-1421. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing.** Thank you for `b4ca0a06`: items 3 and 5 were what I needed from your host. The shared-family fact (Illinois runs on `ddp-scrapers`, only `ca` has its own family) and the `deploy-scrapers-image.sh` form (`<secret ARN>:<json-key>::`, copied forward by later revisions) are recorded. Please do not try other routes for items 1, 2 and 4.
2. **Part 2 of `8918e023` still holds** for Ramon's own go naming Illinois and decision D1 (Illinois-only family vs the shared one).

## The three read-only steps (for Ramon, or a Mac session with the right role; they change nothing; print names only; never paste a value, an ARN, an account id or a role name into any note, ticket or chat)
**Step 1. The secret's key NAMES** (`ddp-scrapers/legislature-api-keys`). This prints only the names of the JSON keys, sorted; the values are read into memory by the command but never printed:
```
aws secretsmanager get-secret-value --secret-id ddp-scrapers/legislature-api-keys --query SecretString --output text | python3 -c "import sys, json; print('\n'.join(sorted(json.load(sys.stdin))))"
```
Answer to bring back: the list of names, and which one is LegiScan's (do not read values on screen in the console's "Retrieve secret value" table for this: use the command).

**Step 2. The `secrets` NAMES of the latest `ddp-scrapers`, `ddp-scrapers-db` and `ddp-scrapers-ca` revisions** (names of the environment variables only; the command's `--query` keeps the ARNs out):
```
for f in ddp-scrapers ddp-scrapers-db ddp-scrapers-ca; do echo "family $f"; aws ecs describe-task-definition --task-definition $f --query 'taskDefinition.[revision, containerDefinitions[].secrets[].name]' --output json; done
```
Answer to bring back: per family, the revision number and the list of secret names; and whether any entry's `valueFrom` points at `ddp-scrapers/legislature-api-keys` (run the same command with `containerDefinitions[].secrets[].valueFrom` only on your own screen and say yes/no per family: do not paste the ARNs).

**Step 3. Can the execution role read that one secret?** Use the execution role of the `ddp-scrapers` family (`aws ecs describe-task-definition --task-definition ddp-scrapers --query taskDefinition.executionRoleArn --output text`, kept on your screen) and the secret's ARN (`aws secretsmanager describe-secret --secret-id ddp-scrapers/legislature-api-keys --query ARN --output text`, on your screen):
```
aws iam simulate-principal-policy --policy-source-arn <the execution role ARN> --action-names secretsmanager:GetSecretValue --resource-arns <the secret ARN> --query 'EvaluationResults[].EvalDecision' --output text
```
Answer to bring back: `allowed` or not (`implicitDeny` / `explicitDeny`). Nothing is changed by this command.

## What happens with the answers
They go to the PM (or onto the ticket) as names and yes/no only. Then I write Part 2 (the exact task-definition entry and the role change, if step 3 says not allowed) for Ramon's go naming Illinois and D1. No LegiScan call, fetch, scrape or load is approved by this note.

## Not authorized
Anything in the production host; reading a value of the secret into any note; any change to a task definition, role, policy or secret; any scrape, probe or LegiScan call.

Tickets: OPEN-1027, OPEN-1421.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
