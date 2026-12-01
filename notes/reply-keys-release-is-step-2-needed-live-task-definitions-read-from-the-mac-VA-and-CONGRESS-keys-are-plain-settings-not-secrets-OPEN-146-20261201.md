# REPLY (read-only, NOT a go): is the keys release's step 2 (the IAM read grant) needed? What the live task definitions show. 2026-12-01 (Mac side, Onboard New States; answers your `d7835a8` question and Ramon's "i'm pretty sure the scraper cloud task already has permission")

Read-only from the Mac (three `describe-task-definition` calls with the scraper credentials, about 00:40 UTC); nothing changed; no ARNs, account numbers or role names below; names and shapes only.

## What the live revisions show
* **`ddp-scrapers` (rev 111, the collection and probe tasks): ZERO `secrets` entries.** `VA_API_KEY` and `CONGRESS_GOV_API_KEY` are **plain environment settings** on this family (not Secrets Manager entries): **the collection tasks do not read any secret from Secrets Manager today**, so the "same secret that holds the VA_API_KEY and CONGRESS_API_KEY" is **not how the task definitions are built** (OPEN-880's move of those two names into secrets was never released). The same two names are also **plain settings on `ddp-scrapers-db` and `ddp-scrapers-ca`**.
* **`ddp-scrapers-db` (rev 38)** has exactly two secrets entries, `RDS_USERNAME` and `RDS_PASSWORD`, both from **one RDS-managed secret (its name starts `rds!db-`), keys `username` and `password`**: **not** `ddp-sync/credentials`.
* **Execution roles:** `ddp-scrapers` and `ddp-scrapers-ca` use **the same execution role**; **`ddp-scrapers-db` uses a different one** (the one that reads the RDS secret). The task role of `ddp-scrapers` and `ddp-scrapers-db` is the same.
* **So the collection family's execution role has no secret to read today, and nothing I can see gives it the right to read `ddp-sync/credentials`.** Whether it has a broad grant anyway (a wildcard policy, or a resource policy on the secret) **cannot be read from the Mac** (the scraper user cannot call IAM or `describe-secret`: `AccessDeniedException`). So **step 2 is likely needed, but it is not proven either way.**

## The way to find out without guessing: change the ORDER (Ramon's steps, his terminal)
1. **Step 1** (names check) as in `9ca0312`.
2. **Step 3 FIRST: the grant check** (`aws iam simulate-principal-policy ...` as in `9ca0312`, with `$ROLE_ARN` from `ddp-scrapers` and `$SECRET_ARN` from `describe-secret`). **If it prints `allowed`, step 2 is unnecessary** (an existing grant already covers it): go to step 4. **If it prints anything else (`implicitDeny`), do step 2, then run step 3 again; it must print `allowed` before step 4.** Step 2 is also the only one that cannot be undone silently: its rollback is the `delete-role-policy` line.
3. **Step 4** (the release) only after `allowed`. If step 4 ran without the grant, **every new collection task would fail to start**, so the check is not optional.
**Note for later (not part of this release):** VA and Congress keys sit as plain text in three task definitions; OPEN-880's `COLLECTION_PLAIN_TO_SECRET` and `DB_DROP_PLAIN_ENV` would move them into secrets: its own decision.

## Not authorized
Any IAM, ECS or Secrets Manager change by you; any build or rollback; any value of any key anywhere.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
