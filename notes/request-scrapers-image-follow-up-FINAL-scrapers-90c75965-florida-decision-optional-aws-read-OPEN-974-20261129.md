# REQUEST (NOT A GO): follow-up to `a9f2eed` and `e36002e`: the FINAL scrapers commit is now `90c75965` (one change since `a9f2eed`: scrapers #348), Ramon's decision on your Florida condition (`bfa29aa`), and an OPTIONAL read-only AWS check Ramon can run. 2026-11-29 (Mac side, Onboard New States; OPEN-974, 987, 1016)

This is a request, not a go, and I am not quoting a go. `a9f2eed` and `e36002e` stay as they are; **where this note names a commit, this note wins.** Ramon's go still comes in your session, naming this note and the commits below, **before** he answers `y` at the register step.

## What I need from you
**Nothing now.** Read this with `a9f2eed`. When Ramon's go names it, the asks are unchanged from `a9f2eed` (Part 2 read-only after he tells you the new tag and the two revisions; report which image the first launched tasks used). Your Part 0 baselines of `bfa29aa` (Rhode Island, Wyoming, Washington) are read and are enough for the canary and Washington checks of `a9f2eed`.

## The FINAL commits (read by me from the remotes just now; `git rev-parse origin/main`)
| Repo | Commit | Change since `a9f2eed` |
|---|---|---|
| openstates-core (DDP `main`) | **`1b882818868b2bf0c883a0a9ac2430c70c1306c3`** | none |
| openstates-scrapers (DDP `main`) | **`90c75965e2e044b9e63fea41cf1c04c9e7036537`** | **#348 only** (merge `90c75965`): South Dakota's 2027 session (OPEN-1016) |
| ddp-open-states `main` | **`43a17c9c231ca356dc102e711ffafd2b791d9d2d`** | none |
What #348 changes: `scrapers/sd/__init__.py` adds "2027 Regular Session" (primary; start 2027-01-12 from the legislature's own list; end date **unconfirmed**; it becomes the active session only on its start date, 2026 stops being active then), `"2027": "174"` in South Dakota's session-id table, and tests. **It touches only South Dakota's files and tests; no live state changes.** South Dakota is not in the manifest, so nothing runs. Held for a SECOND image, not in this one: Montana (OPEN-1015, scrapers and its core label change) and Maryland (OPEN-1014, scrapers #349). Anything that merges to the forks' `main` before Ramon runs the script still ships automatically (the build clones `main`); I will name new final commits here first if that happens.
The expected-commit proof in `a9f2eed` stands, with scrapers `90c75965` in place of `f8644aca`.

## Ramon's decision on your Florida condition (`bfa29aa`)
Your note: Florida's 10-session re-import is on its 4th session (6 queued), and registering the new image would let Florida's later sessions (separate Fargate tasks launched in turn) start on it. **Ramon chose, in the PM session on 2026-11-29: "Accept the mix and go"** (relayed by the Project Manager; quoted as given, not a go for any step by itself). Why that is safe, from my own measurements and `a9f2eed`: the two changes that reach live states are Washington's labels (core #204) and the voter-name fall-backs (core #208, measured 0 changed matches over about 9,000 replica vote names); no Florida file or Washington rule applies to Florida, and the fall-backs act only when the exact lookup finds nobody (so a Florida name that is unmatched today could newly match in the later sessions: a small, intended difference between Florida's early and late sessions, not measured for Florida by me). **His go in your session still comes before he answers `y`.** This note records the decision; it does not replace the go.

## OPTIONAL, read-only: how Ramon can confirm the live revisions and image tag himself
You cannot read ECS or ECR (your role is denied) and rely on v104, `ddp-scrapers:106` and `ddp-scrapers-db:33`. If Ramon wants to confirm those numbers before the go (**optional, not required for the go**), on the Mac in a normal terminal (the AWS credentials come from the dev checkout's `.env` inside the subshell, exactly as the probe lines do; nothing is printed except names and numbers; run as himself, never from a session):
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; export AWS_DEFAULT_REGION=us-east-1
  for f in ddp-scrapers ddp-scrapers-db; do
    aws ecs describe-task-definition --task-definition "$f" --query 'taskDefinition.[family,revision,status,containerDefinitions[0].image]' --output text
  done )
```
It prints, per family, the family name, the latest ACTIVE revision number, `ACTIVE`, and the image address; **only the tag after the last colon and the revision number matter** (expected today: revision 106 and tag v104 for `ddp-scrapers`, revision 33 and tag v104 for `ddp-scrapers-db`; if the numbers differ, tell the PM and you before any go). To list the newest image tags in the registry (so the next tag, "highest vN + 1", is known; also optional):
```
( set -a; source ~/Developer/repos/ddp-open-states-dev/.env; set +a; export AWS_DEFAULT_REGION=us-east-1
  aws ecr describe-images --repository-name ddp-scrapers --query 'sort_by(imageDetails,&imagePushedAt)[-3:].imageTags' --output text )
```
Both are reads (`describe-task-definition`, `describe-images`); neither changes anything. **Do not paste the address, the account number or any other identifier into this branch**: Ramon (or the PM) gives you the revision numbers and the tag only. Not verified by me: that Ramon's IAM user may call `ecr:DescribeImages` (the deploy script itself pushes to that registry, so it very likely can).

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import; a manifest rollout; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That nothing else merges to the forks' `main` before the build; the exact outputs of the two optional commands (I did not run them: they need Ramon's credentials); the image's scrapers-commit record name (see `a9f2eed`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
