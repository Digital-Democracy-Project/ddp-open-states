# REQUEST (NOT A GO): the FINAL commits for the SECOND scrapers image (Montana, Maryland, Colorado, Arkansas, Delaware, Texas, Wisconsin), the ddp-sync rebuild it goes with, the rollback and what Washington's 02:30 UTC run must show first. Follow-up to `20cb1b2`, `fb7f80a` and `72307b8`. 2026-11-30 (Mac side, Onboard New States)

This is a request, not a go, and I am not quoting one. Where this note names a commit, **this note wins** over `20cb1b2`. Building and registering the image is Ramon's own one command on the Mac (same as v105, `a9f2eed` Part 1: `CONFIRM=1 bash ~/Developer/repos/ddp-open-states/deploy-scrapers-image.sh`); you never build it. Each production step below runs only under a go from Ramon in your session that names it and names these commits.

## What I need from you
**Nothing now.** Keep this with `a9f2eed` (Part 0 before, Part 2 after, the rollback, "Not authorized") and `72307b8`. When Ramon's go names this note, the asks are those of `a9f2eed` with the commits below: Part 0 read-only baselines first, then (after he tells you the new tag and the two revisions) Part 2 read-only, and say which image the first launched tasks used.

## The FINAL commits (read by me from the remotes just now, `git rev-parse origin/main`)
| Repo | Commit (40 chars) | Meaning |
|---|---|---|
| openstates-core (DDP `main`) | **`3e0057a7499cfad0ff2780206a935dd990378a41`** | the #210 merge; 2 merges since the v105 core `1b882818868b2bf0c883a0a9ac2430c70c1306c3`: #209 (`60c1851f3687f2385690028baad92e9ea2f2febc`) and #210 |
| openstates-scrapers (DDP `main`) | **`867e266994ad1ab7b0885d626a454a6aebfbb27b`** | the #354 merge; 8 merges since the v105 scrapers `90c75965e2e044b9e63fea41cf1c04c9e7036537`: #347 #349 #350 #351 #352 #353 #355 #354 |
| ddp-open-states `main` | **`a61951b67540bd9d49fc78a2203b0bd26131b123`** | the #538 merge; the deploy script fresh-clones this `main` (v105 had `43a17c9c231ca356dc102e711ffafd2b791d9d2d`) |
| api-v3 `main` | **`66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6`** | unchanged since `20cb1b2` (#83 merged) |
| ddp-sync `main` | **`3b9c57f48bbdc81166f0b03f302c491f2abf30ae`** | the #338 merge (see the ddp-sync section) |
The build clones **core and scrapers `main` at the moment it runs**: anything that merges before Ramon runs the script ships in it. **Core #211 (OPEN-1045, Oregon bold markers) is deliberately NOT merged and NOT in this image**: it ships after its consumers (SYNC-214, NEXT-325) are live. If any commit above moves before the build, I will name the new final commits here first. The script prints the core commit it recorded (check it equals `3e0057a7…`); it does not print the scrapers commit: prove it as for v105 (`b3794c0` Part 2, the RUNBOOK method: compare the image's `/opt/openstates-scrapers` with `git archive 867e266994ad1ab7b0885d626a454a6aebfbb27b`).

## What is inside (merge commits, plain words; read from the merge titles and the PRs' tickets, not re-diffed by me)
| State | PR and merge commit | What changes | Live state? |
|---|---|---|---|
| **Montana** | scrapers #347 `fefd7f507e94361ac1bd14fb85fe947d8383f253` (OPEN-1015) and core #209 `60c1851f3687f2385690028baad92e9ea2f2febc` ("draft request" is a bill label, Montana legislative draft requests); api-v3 #83 `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` is NOT in the image (api-v3 rebuild, below) | Montana draft-request bills | Montana is **live**: affects its next scrape |
| **Maryland** | scrapers #349 `1155576ac9131b0ff0c8b53b99a41db8cf9c88f9` (OPEN-1014) | action order | Maryland is **live**: affects its next scrape |
| **Colorado** | scrapers #350 `7128782e69f2fb0829618938fd48088051f3049f` (OPEN-1019 motion rules) and core #210 `3e0057a7499cfad0ff2780206a935dd990378a41` (OPEN-1020 committee-report HTML, do-not-download) | Colorado vote labels and a gate C fix | Not in the manifest; no run |
| **Arkansas** | scrapers #351 `10074a8a2052b724878f251c1faf8e6acb310d36` (OPEN-1032 2027 session) | session table | Not in the manifest |
| **Delaware** | scrapers #352 `8bfbadee250c9bb160396f6314f454d3bde284a7` (OPEN-1033 GA 154 session) | session table | Not in the manifest |
| **Texas** | scrapers #353 `f10cad5beb0622720913d784216b1aed015074d1` (OPEN-1034 session 90R) and #355 `fc97face43271bcf2794068cba018be22f33b9a1` (OPEN-1042 session classification) | session table | Not in the manifest |
| **Wisconsin** | scrapers #354 `867e266994ad1ab7b0885d626a454a6aebfbb27b` (OPEN-1035 request pacing) | slower requests to docs.legis.wisconsin.gov (the 429, `71af2cc`) | Not in the manifest |
| **Tools (no state)** | ddp-open-states #537 `f5bea07b6c65c369a1046a03498e8409cf408b3d` (OPEN-1021: the probe's `--save-pages`) | probe tool in the image's `verify-jurisdiction` | n/a |
Also on ddp-open-states `main` since v105 (no effect on the scrapers image): #536 `4a254bf` (OPEN-1017 California trial image: **new files only, the shared `Dockerfile` unchanged**; nothing is built or pushed by it) and #538 `a61951b67540bd9d49fc78a2203b0bd26131b123` (OPEN-1053: see the manifest section). **Not in the image: core #211 (Oregon markers) and OPEN-1047, any migration or setting.** The only two merged changes that reach a **live** state are Montana's and Maryland's (above); neither touches Washington, Florida or any other live state's files (read from the merge titles: not re-diffed by me).

## ddp-sync rebuild (addendum `72307b8` updated)
Rebuild ddp-sync on EC2 with `DDP_CORE_SHA=3e0057a7499cfad0ff2780206a935dd990378a41` and `DDP_SCRAPERS_SHA=867e266994ad1ab7b0885d626a454a6aebfbb27b` **in one rebuild** (supersedes the commits in `c430b2c` and `72307b8`; needed before the first load of any state that imports in ddp-sync's own container, e.g. Kansas, South Dakota, Ohio, South Carolina). It will carry **ddp-sync `main` `3b9c57f48bbdc81166f0b03f302c491f2abf30ae`**, not the older live commit `57f1dd3f` named in `c430b2c`. **Not verified by me:** which commit ddp-sync actually runs now (read `ddp-sync status` / your notes; say it), and what `main` adds beyond it. From the first-parent log of main, since the `c9a59006` I saw earlier: #331 (SYNC-206 pinned artifact writes), #332 (SYNC-209), #333 (SYNC-211), #334 (SYNC-212 pause LegBot runs), #335 (OPEN-1049 docs), **#336 `3fb2d446` (SYNC-213 Fargate filing figures)**, **#337 `92eb3ae38f2e0849486f5c096da22b906099e4d4` (SYNC-215 removes SYNC-200's inert sender)**, **#338 `3b9c57f4` (SYNC-214 strips `**` new-law markers before embedding)**. All merged, **none verified live**; the rebuild carries them. **SYNC-214 must be live before the Oregon core reader (OPEN-1045, core #211) is released.** No release note may include SYNC-200 (removed by SYNC-215). Ramon's go still comes in your session, naming the ddp-sync commit.
**api-v3** (unchanged ask from `20cb1b2`): rebuild on EC2 at the live image's core after this image; the Mac's is Ramon's (`SCRAPERS_IMAGE_CORE=<sha> ./refresh-api-v3.sh`; it pulls api-v3 `main` `66bde0cc…`).

## Manifest rollout: pull first, then the script
ddp-open-states `main` now has **#538 (OPEN-1053): the manifest no longer has `enrollment.legbot_send_abstract` and the validator REJECTS a manifest that still carries it** (Oregon was the only `true`). The host's current validator treats the key as optional, so the new manifest passes it: the order is **"pull first, then `rollout-manifest.sh`"** (OPEN-532: the script validates the incoming manifest with the host's current validator). Do not roll back to an older manifest revision while the new validator is installed (the key would fail validation). This is a separate production step on Ramon's go, not part of the image.

## Rollback
`aws ecs deregister-task-definition --region us-east-1 --task-definition ddp-scrapers:<new>` and `... --task-definition ddp-scrapers-db:<new>`: the previous latest (the v105 revisions, which Ramon or the PM gives you as the "before" numbers) become latest again. **You report and wait; you never roll back on your own.** The ddp-sync rebuild's own rollback is its previous commit and image (yours, as in `c430b2c`).

## Canary and what Washington's 02:30 UTC run must show FIRST
1. **Core commit** printed by the script equals `3e0057a7499cfad0ff2780206a935dd990378a41`; tag and the two revisions (Part 2, `a9f2eed`).
2. **Canary:** one small live state by hand (Wyoming again, as in `4db5fec`, or another you and Ramon choose, never Michigan), compared with its Part 0 baseline: stop at a failed task, traceback or block, or a drop of more than 2% in bills or 5% in vote events; confirm the task ran on the new revision.
3. **Washington's first scheduled run (02:30 UTC)** after the image is registered, read BEFORE anything else is released: it must show **no change from the last Washington run on the earlier image**: bills, vote events and versions within 2% / 5% / 2% of the baselines of `bfa29aa` (3,411 bills; 2,302 vote events; 171,556 person votes; 5,701 versions), and the counts of vote events by `motion_classification` for the new run's votes the same shape as the baseline (`passage` 2,048; empty 254 there): **this image carries no Washington change** (Washington's labels, core #204, were in v105); the check proves the second image did not move it. **Not verified:** whether the first Washington run **after v105** was already read; if it was not, the same read also settles #204's label effect (say which run it is).
4. The next scheduled launches ran on the new image without a traceback.
5. The core pin drift check will report the EC2 hosts' core as behind the image: expected, not a failure; the ddp-sync rebuild closes it.

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import (Colorado, Arkansas, Delaware, Texas, Wisconsin included: none is in the manifest); a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That nothing else merges to the forks' `main` before the build; the merged `main` test results (each PR's builder reported its own suite; I did not run `main`); the contents of each PR beyond its title and ticket; what ddp-sync runs live today; whether the first post-v105 Washington run was read.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
