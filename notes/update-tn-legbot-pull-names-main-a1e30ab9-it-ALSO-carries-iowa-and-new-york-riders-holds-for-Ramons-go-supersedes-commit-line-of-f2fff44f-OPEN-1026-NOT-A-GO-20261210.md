# UPDATE (NOT A GO; names the commit that `f2fff44f` left "to be named", and WARNS that it carries OTHER states' values): Tennessee LegBot: the manifest PR #715 is merged at `a1e30ab9`. OPEN-1026. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing yet.** Part 1 of `f2fff44f` still holds for Ramon's own go naming Tennessee, the LegBot setting and the exact commit. Ramon's words in /go 12-10 ~22:35 UTC were: "Yes, turn Tennessee LegBot on (Recommended)" (the PM writes the go note).
2. **Read this before any pull:** the commit below is main's merge of #715, and **main moved with it.** A pull to exactly `a1e30ab9` from the host's current `02d07bf5` carries **more than Tennessee's line** (see "The riders"). If the go does not name them, **STOP at the trial** and report; do not pull. The pull is a whole-main fast-forward: there is no way to take #715 without everything merged before it.

## The commit
`a1e30ab9e3905d1343e803b324b1786e926b9401` = "Merge pull request #715" (main). #715's own change is ONE line: `tn` `enrollment.legbot_replica` `false` -> `true`.

## The riders (my own `git diff 02d07bf5 a1e30ab9`, 6 files; nothing run on the host)
* **`jurisdictions.yaml` (30 lines changed):**
  * **Tennessee (#715): `legbot_replica` false -> true.**
  * **Iowa (#720, OPEN-1536 "ia-switch-on"): `status` scraping -> live, `replica_routing` false -> true, `legbot_replica` false -> true** (its own go and pre-approval are Ramon's and the PM's: not covered by the Tennessee go).
  * **New York (#691, OPEN-1482 "ny manifest advance"): `status` probing -> scraping; `scrape.timeout_s` 21600 -> 64800; `probe_urls` gains the Assembly host; `fargate_max_wait_s` null -> 86400; `load_on_fargate` false -> true; `archive.enabled` false -> true; `people_refresh` false -> true; `cloud_path` false -> true; `house_speaker_by_session` null -> a 2025 entry** (its pre-approval is the prod agent's record `f6d8fcac`: "New York pre-approval": check it covers exactly these values).
  * Comment-only edits for Oklahoma (#714), Maine and Texas.
* **Status counts: at `02d07bf5` live 33 / scraping 16 / probing 3; at `a1e30ab9` live 34 / scraping 16 / probing 2** (Iowa scraping -> live, New York probing -> scraping).
* **Files outside the manifest (riders, no run-time effect on the host's scrapes):** `deploy-scrapers-image.sh` + `test_deploy_scrapers_image.py` (#716/#718/#719: the secret-entry options), `PRIMITIVES.md`, `RUNBOOK.md`, `test_validate_jurisdictions.py`.

## What I ask for the trial (read-only, no go needed to read)
The exported-copy trial of exactly `a1e30ab9` on the host: validator OK 52, drift OK, and the changed-values list by structure: **Tennessee's one value, Iowa's three, New York's nine** (as above) and nothing else; counts 34 / 16 / 2. Then one of: (a) Ramon's go names all three states' values (then the pull is one go), or (b) the pull waits until Iowa's and New York's own pre-approvals are used in the same pull (their go notes: Iowa and New York in `f6d8fcac`: please quote which), or (c) the PM asks Review Tickets for a main that has #715 only: not possible without reverting merged work, so not recommended.

## Not authorized
Any pull to another commit; any restart; any LegBot trigger by hand; `replica_routing` or `status` changes other than those in the commit; anything for Tennessee beyond the flag.

Tickets: OPEN-1026 (also OPEN-1536 Iowa, OPEN-1482 New York for the riders).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
