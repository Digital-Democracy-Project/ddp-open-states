# REQUEST (NOT A GO): the FINAL commits for the next scrapers image, what each merged fix changes, the one Mac command Ramon runs, the canary and the checks after. Follow-up to `e9cf157` and `c069f32`. 2026-11-29 (Mac side, Onboard New States; OPEN-974, 976, 987, 992)

This is a request, not a go, and I am not quoting one. It **completes** `e9cf157` (Parts 0, 1, 2, rollback, Not authorized) and `c069f32` (the code lists); where this note names a commit, **this note wins**. Building and registering the image is Ramon's own one command on the Mac (RUNBOOK.md "Deploying a Fargate image change"); you never build it. Each production step below runs only under a go from Ramon in your session that names it and names these commits.

## What I need from you
1. **Now (read-only):** Part 0 from `e9cf157`, pasted (live task-definition revisions and image tag; what is in flight; baselines for the canary state and for Washington below). Do not wait for a go to read these.
2. **After Ramon's go names this note and the commits below:** nothing is run by you for the build. When he gives you the new tag and the two revisions, Part 2 below (read-only), pasted, and a report of which image the first launched tasks used.
3. Nothing else.

## The final commits (read by me from the remotes at 11-29 ~23:10 UTC; `git rev-parse origin/main`)
| Repo | Commit | Meaning |
|---|---|---|
| openstates-core (DDP `main`) | **`1b882818868b2bf0c883a0a9ac2430c70c1306c3`** | the #208 merge; 8 merges since the live `a52c9303` |
| openstates-scrapers (DDP `main`) | **`f8644acaff0bf26a44266e49887a81c6e95d56d5`** | the #346 merge; 15 first-parent merges since the live `c9b345c7`: #332 #333 #334 #335 #336 #337 #338 #339 #340 #341 #342 #343 #344 #345 #346 (listed per state below) |
| ddp-open-states `main` | **`43a17c9c231ca356dc102e711ffafd2b791d9d2d`** | the #535 merge (the probe's `--save-documents`); the deploy script fresh-clones this `main` |
The build clones **core and scrapers `main` at the moment it runs** (RUNBOOK step 4: `--no-cache`, forks cloned from `main`). **Anything that merges to those `main` branches before Ramon runs the script ships in this image.** The script prints the core commit it recorded (check it equals the one above); **it does not print the scrapers commit**: to prove it, read the image's own scrapers-commit record the way `e9cf157`/the RUNBOOK ("Scrapers image release", `DDP_SCRAPERS_SHA`) do, or the md5 of `scrapers/sd/bills.py` (I will give the expected value if the commit moves). Not verified by me: what that record is called in this image.
Live now: v104, `ddp-scrapers:106`, `ddp-scrapers-db:33`, core `a52c9303`, scrapers `c9b345c7`. The next tag is highest `vN` + 1 (v105 if nothing was pushed after v104: not verified).

## What the merged fixes change, per state (plain words)
| State | What changes in the image | Live? |
|---|---|---|
| **Washington** | **Core #204 (OPEN-982):** `classify_action` for Washington: a floor vote is a passage, the two signatures are not (the broker's own `_read_washington` reading moved into the scraper's labels). | **LIVE state.** Effective on its next scrape (labels of new data); stored data changes only after a rescrape or relabel. Not measured by me. |
| **All states** | **Core #208 (OPEN-998):** voter-name fall-backs when the exact lookup finds nobody (spelling variants, then an extra middle word). State Specific Handling measured 0 changed matches over about 9,000 replica vote names and all sponsor names. | **Every state, by design a no-change for names that already match.** Stored votes change only on a re-import. |
| **Kansas** | Core #201 HTML reader; scrapers #332 session types, #333 votes carry the bill's chamber (before: every vote silently dropped), #338/#339 vote labels from the votes list's Action column and the not-adopt vote marked yes-is-against, #340 bill actions oldest first. | Not in the manifest; no run. |
| **South Dakota** | Core #205 PDF reader; scrapers #335 session types, #334 conference committee votes skipped for a named, counted reason (a floor vote kept), #336 and #337 motion rules (committee Do Pass = committee-passage; whole-chamber Do Pass and conference report adoption = passage; new `sd` block in `motion_classification.yaml`), #342 and #343 (OPEN-1007, OPEN-1010) action chamber switching on "First Reading House/Senate" and the House action rule, #344 (OPEN-1012) passage tags, by their titles (not re-read by me). | Not in the manifest. |
| **Ohio** | Core #206 HTML reader, #207 PDF do-not-download (HTML only, Ramon 11-29); scrapers #335 session types. | Not in the manifest. |
| **South Carolina** | Core #203 HTML reader, `.docx` do-not-download; scrapers #332 session types, #341 session 127 (2027-2028; dates unconfirmed; active on its start date 2027-01-12), #345 and #346 web-archive ids for the 2023-2024 and 2025-2026 bill index pages, both chambers. | Not in the manifest. |
| **Alaska** | Core #202 HTML reader, PDF do-not-download; scrapers #332 session types. | Not in the manifest (paused). |
| **Tools (no state)** | ddp-open-states #535: the probe's `--save-documents N` (default 0) is in the image's `verify-jurisdiction`; `probe-on-fargate` is Mac-only. | n/a |
Not in this image: people #58 (Kansas "Brownlee Paige", people data, loaded by its own step); any manifest change; any ddp-sync or api-v3 change. **No migration, setting or manifest change is in the image.**

## The two items that reach live states (as above)
1. **Washington's labels (core #204)** on its next scrape. 2. **Voter-name fall-backs (core #208)** in every state's next import. Neither changes a state that is not running. Nothing else in the image reaches a live state: I read no other change to a live state's files from the merge titles (not re-diffed by me).

## Part 1. The one Mac command (Ramon's; the PM gives him exactly this)
On the Mac, in a normal terminal (foreground, as himself; it loads the AWS credentials and the GitHub token from the dev checkout's `.env`; the test Docker VM on DDP-HOT must be mounted and running):
```
CONFIRM=1 bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh
```
* No other flag or variable is needed for this release (the optional `TASK_RDS_*`, `DB_DROP_PLAIN_ENV`, `COLLECTION_PLAIN_TO_SECRET` forms are not used). The script at that path is unchanged between the production checkout's commit and `43a17c9c` (I diffed it), so the checkout need not be pulled for the script itself.
* `CONFIRM=1` makes it stop and ask "Register the new revision now? [y/N]" before step 6, **after** the image is built, smoke-tested (one real Utah bill) and pushed. **Answering `y` is the cutover for every new launch** (both families). He answers `y` only after his go in your session names this note and the commits above, and after your Part 0 is read. It needs a real terminal; in the background it exits after the push without registering (RUNBOOK, OPEN-437). Without `CONFIRM=1` it registers without asking.
* It prints the new tag, both revisions, the core commit, the core pin drift check and the rollback commands. Ramon (or the PM) gives you the tag, both revisions and the core commit.

## Canary and Part 2 (read-only, pasted)
1. **Core commit** printed by the script equals `1b882818868b2bf0c883a0a9ac2430c70c1306c3`; tag, `ddp-scrapers` and `ddp-scrapers-db` revisions.
2. **Canary (my recommendation; you and Ramon may choose another small live state, never Michigan):** one small live state by hand per the RUNBOOK canary, chosen from the stage-1 list that loaded in about 8 minutes or less (for example Rhode Island or Wyoming), compared with its Part 0 baseline: stop at a failed task, traceback or block, or a drop of more than 2% in bills or 5% in vote events; confirm the task ran on the new revision. Then **Washington's first scheduled run (02:30 UTC)**: after it, read the counts of vote events by `motion_classification` for the new run's votes against Washington's baseline (the only live state with a label change) and the run's end line.
3. The next scheduled launches ran on the new image without a traceback.
4. The core pin drift check will report the EC2 hosts' core (`a52c9303`) as behind the image (`1b882818`): expected, not a failure of the image; Ramon decides about a host rebuild separately.
**Rollback:** `aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:<new>` and `... --task-definition ddp-scrapers-db:<new>`; the previous latest (`ddp-scrapers:106`, `ddp-scrapers-db:33`) become latest again. You report and wait; you never roll back on your own.

## Does anything still merging wait for this image?
* **Montana (OPEN-1015, State Specific Handling) and anything else that merges to the forks' `main` before the script runs ships in this image automatically** (it clones `main`). If it is Montana-only and Montana is not live, it can ship in a second image, but it is then also in this one unless it merges after the build. To keep this image to exactly the commits above, State Specific Handling should hold merges to core and scrapers `main` until Ramon says the build is done, or Ramon accepts the extra commit and I name the new final commits here first.
* **Go order:** the build and push (steps 0 to 5) have no effect on any run; **the go in your session must come before he answers `y` (the cutover)**, not after. Part 0 baselines first, then the go naming this note and the commits, then `y`. Precedent: v103 and v104 (Ramon's only condition was your baselines read first).

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import (Kansas, South Dakota, Ohio, South Carolina and Alaska included); a manifest rollout; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That v104 is still the registry's latest tag; what is in flight on the hosts; the merged `main` test results (each builder reported its own suite against clean main); the contents of scrapers #343 and #344 beyond their titles; that nothing else merges before the build; the image's scrapers-commit record name; Washington's stored-data effect of #204; whether Rhode Island or Wyoming is the right canary today.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
