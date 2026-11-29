# REQUEST (NOT A GO): one rebuild of api-v3 (both hosts) and ddp-sync (EC2) on core `a52c9303` and scrapers `c9b345c7`, so ddp-sync carries SYNC-207 and SYNC-208 and the core pin check passes before the manifest rollout. 2026-11-29 (Mac side, Onboard New States)

**No release skill exists for ddp-open-states, ddp-sync or api-v3 (only the broker has one). This note follows `RUNBOOK.md` ("api-v3 release (either host)", line 87, and "Deploying a Fargate image change", line 595) and your earlier rebuild notes `db0ef2b`, `f6da30b`, `a524e61`.**

This is a request. It is not a go and I am not quoting one. Each production step below runs only under a go from Ramon in your session that names it. The rebuild and the manifest rollout are two separate gos.

## What I need from you
0. **Part 0 (read-only, now):** the gates and baselines below. Paste every line.
1. **Part 1:** say what is in flight (collections, loads, archives, locks) and when you can start. Do not start while a resumed collection or load is in flight unless Ramon's go says to (see "The Florida hold and resumed jobs").
2. **Part 2 (a production change, under a go naming this rebuild):** one rebuild of api-v3 on EC2 and ddp-sync on EC2. The Mac host's api-v3 copy is Ramon's step (`refresh-api-v3.sh` with image v104 named, or `SCRAPERS_IMAGE_CORE`); I check it on the Mac side.
3. **Part 3:** the checks afterwards, pasted.
4. **Report only:** which image Maine's and Maryland's Sunday 02:00 UTC runs launched on.

## Why, and the exact code
* **Why:** (a) ddp-sync `main` holds SYNC-207 (a resumed job re-takes its state's lock) and SYNC-208 (the remaining sessions of a multi-session import continue after a restart), the two gaps you found in `a524e61`. (b) The core pin check fails today: image v104 carries core `a52c9303`, api-v3 and ddp-sync run `4edeba77`. (c) That check is the blocker for the manifest rollout of #527 (Nevada's `quality.diff_cleaner: clean_nv_text`, which needs core `3df21fd8` or newer) and #530 (Fargate load stage 1), which Ramon chose to roll out together (your dry run `c4afa52`: exit 0, ten `load_on_fargate` changes plus Nevada's cleaner, drift check not run).
* **Core (`DDP_CORE_SHA`, for api-v3 and ddp-sync): `a52c930376c8cba385ca3d7a773ee740f1e904e0`** (openstates-core `main`, the #200 merge; contains #199 `3df21fd8`). Image v104 reports the same in `DDP_CORE_COMMIT` (my note `42f79aa`; from Ramon's script output, you proved or will prove it in Part 0).
* **Scrapers (`DDP_SCRAPERS_SHA`, ddp-sync): `c9b345c743f330cbe7c735f3dd1ae84ba5794052`** (unchanged since v103; you proved it by md5 in `b525d48`).
* **api-v3: build from `main` `2454ddf3023edbad96169539af50cee43b632ded`.** **Pull first:** your checkout does not follow `main` by itself (your note `4bfb2f1`: it was two commits behind until you fast-forwarded it). Report the commit it is at before the pull.
* **ddp-sync: build from `main` `9eeecd15b499fff79d918189a71d173059cc444d`** (the #327 merge; #326 is `3765b25e`). Same: pull first, report the commit before and after. I read both merges with `gh pr view`: both MERGED.

## What goes live with the rebuild
**api-v3** (from your last rebuilt commit `c89d3ef1`, #81, which `4bfb2f1` says you put live 11-28):
* `2454ddf3` (#82, OPEN-969): the word `proclamation` joins the list of labels that are not bills (`NOT_BILL_TYPES`), by name. **Effect: none on any list today:** api-v3 already treats a label that is not on either list as not a bill (on the Mac's api-v3, read 11-29 before #82, Hawaii 2026 gave 6,728 items and 6,132 with `bill_types_only`, the 596 Governor's Messages being the difference); #82 only makes the name explicit so the repo's own `python -m api.bill_types check` no longer flags the label. **New with this rebuild, no visible change.** Production's api-v3 was not read by me.
* Already live from the 11-28 rebuild (verify in Part 3): `dedupe_key` on every vote event (#81).
* No other api-v3 commit. The broker's matching change (ddp-broker-py #888, merge `694c476a`: its bill-event check reads only what api-v3 calls a bill) is a separate broker release, **not part of this note**. The alert-side change (Hawaii's 596 Governor's Messages, and other non-bill items: Massachusetts papers, Louisiana's two study requests, Montana's introduced-draft records; Idaho measured 0, on the Mac's api-v3) happens only when the broker release is live; api-v3 already answers the option today.

**ddp-sync** (every commit on `main` since `da9641d`, the last EC2 ddp-sync commit your notes name (`bd5c9c0`, 11-25); your later rebuilds did not name a commit, so **report the commit the checkout is at and I will strike the ones already live**):
* #315 SYNC-183: a `policy_statement` step in LegBot's session pipeline (asked for with `include_policy_statement`).
* #316 SYNC-193: an empty `artifact_types` is accepted when the policy statement is on.
* #317 SYNC-195: the manual Slack-citation trigger can import one date range (report-only unless asked to write; nightly settings untouched).
* #318 SYNC-196: policy-statement retries, stop after 3 failures, one alert, run-level status.
* #319 SYNC-197: a purge command for fake archive records that tests leaked into the in-flight Hash; tests can no longer reach the real Redis.
* #320 AGENTS-271: an alert when a LegBot session run has a bill in flight and has written nothing for 10 minutes.
* #321 SYNC-199: the policy duplicate judge is OFF by default.
* #322 SYNC-200: the legislature's own bill summary goes to LegBot as a separate optional field, switched by the manifest.
* #323 SYNC-202: a changelog item the model answered as a dictionary reads as a sentence, not Python text, in both changelog paths.
* #324 SYNC-203/204: a staff single-bill run shows in `ddp-sync status` (and a restart is reported not safe while it runs); staff can force new organization research for one bill.
* #325 AGENTS-268: every LegBot task tells CAMS who asked and for which bill (new setting `LEGBOT_REQUESTER_LABEL`, optional).
* **#326 SYNC-207 (merge `3765b25e`):** a scrape or load job resumed after a restart takes its state's pipeline lock again until it ends or fails, so its own weekly slot cannot start a second run beside it (a manual trigger answers 409).
* **#327 SYNC-208 (merge `9eeecd15`):** the in-flight record holds the sessions still to run, and a resumed job carries on with them after the first loads.

**Core `a52c9303`** (over `4edeba77`): #199 Nevada's cleaner (used only once the manifest names it, which the rollout does); #200 the word-level comparison can be the stored one, per state, **off by default** (no change unless a manifest turns it on).

## The Florida lock hold and resumed jobs
* **The hold:** Ramon set a manual hold on `ddp:pipeline_lock:fl` (expires 08:44 UTC 11-29; your note `a524e61`). **Do not recreate or remove it by hand.** It expires. Once SYNC-207 is live it is not needed: the new ddp-sync resumes Florida's collection holding Florida's lock itself.
* **Start-up clears every pipeline lock** (including that hold) on the old code and the new. On the new code, each resumed scrape or load re-takes its own state's lock straight after (SYNC-207). Locks only an in-flight resumed job needs are therefore covered; nothing else is.
* **In flight:** `a524e61` resumed the Massachusetts (`ma-492b42ee30ea`), Virginia (`va-57782d6afa20`) and Florida (`fl-d6f35b7578d8`) collections. **Please say, from `ddp-sync status` and the in-flight records, exactly what is in flight now** (those three, loads started after them, archives, anything else) **and which of them has finished and loaded.** `d0dc4f4` records Ramon's instruction that running scrapes should not block a rebuild (his text read "should block"; you read it as "should not block"). I rely on your reading only partly: archives are not resumed, and the resumed ones re-take locks **only on the new code, which is what this rebuild installs**. **So: do not start while a resumed collection or load is in flight unless Ramon's go says so in words that cover it** (then say which ones you leave in flight, and afterwards list any dropped session or archive you re-trigger by hand, as after the last restart).
* The remaining sessions of Florida (10) and Virginia (`2026S1`) were dropped at the 01:40 restart and are restarted by hand (your note). SYNC-208 does not recover records made by the old code.

## Part 0. Read-only gates and baselines (before any write)
0a. **Image v104:** the digest, `DDP_CORE_COMMIT` (expect exactly `a52c930376c8cba385ca3d7a773ee740f1e904e0`), and md5 of `openstates/ddp_states/nv.py` under `/opt/openstates-core` (expect `37bf4eda2134bdcb915fb28b6804a958`); the four scrapers md5s of `42f79aa` (nv `c1ea497b...`, la `ee6cb0f0...`, me `944495a3...`, md `663c8202...`). Stop and tell me on any difference; do not pick a commit.
0b. **Pin check before (report):** `check-core-pin-drift.py --image-core a52c930376c8cba385ca3d7a773ee740f1e904e0 --container <api-v3 container> --sync-container ddp-sync-ddp-sync-1`. Expect two DRIFT lines (`4edeba77` installed, image `a52c9303`) and ddp-sync's scrapers `c9b345c7`.
0c. **Baselines:** the commits of the api-v3 and ddp-sync checkouts before the pull; `/schedule` job count (35 at `a524e61`); `ddp-sync status` (jobs, locks, in-flight records, "Safe to restart"); the `ddp-openstates-api:local` and `ddp-sync:prod` image ids.
0d. **Maine and Maryland (report only, changes nothing):** which image (v103 or v104) each used for its Sunday 02:00 UTC run, and the start time. v104 was registered about 02:00 UTC 11-29.
0e. **Hawaii list baseline for Part 3 (read-only, production api-v3 as it is now):** the item count of the Hawaii 2026 bill list without and with `bill_types_only` (my expectation, from the Mac's api-v3: 6,728 and 6,132, **the same before and after this rebuild**; if production gives 6,728 for both, tell me, it would mean its api-v3 does not yet exclude unlisted labels), and the three Kentucky replays below.

## Part 1. Gates (all must hold; paste the evidence)
* The in-flight list above; nothing resumed in flight unless Ramon's go says so.
* No cloud load, no db-family task, no people or refresh process, no ddp-sync job in the last 10 to 12 minutes.
* **Window:** not within 20 minutes before Sunday 02:00 UTC (every weekly state starts) or before a nightly start. Nightly starts, read from ddp-sync `main` `config/sync_schedule.yaml` `timing`: **WA 02:30, USA 03:00, PA 04:00 UTC** (PA's run holds its lock about 7 hours, to about 11:00 UTC). Also avoid Monday 12:00 UTC (Massachusetts, 10 to 16 hours) and the other states' weekly starts (Tuesday 12:00 VA, UT; Wednesday 12:00 AZ, NC; Thursday 12:00 LA, NE; Friday 12:00 AL, GA; Saturday 12:00 NV, OR). **Please name the time you pick** (my suggestion: Sunday 11-29 once PA's lock has cleared and the 10:00 people refresh is done, so after about 11:15 UTC; or whenever a window opens with the locks clear).
* Record "now" as the restore point (you cannot read RDS's latest restorable time).

## Part 2. The rebuild (a production change, only under a go naming it)
* **api-v3 on EC2:** pull the checkout to `2454ddf3...`. Tag the running image `ddp-openstates-api:pre-<its commit>`. `DDP_CORE_SHA=a52c930376c8cba385ca3d7a773ee740f1e904e0 docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api` (the build imports the app before it finishes, OPEN-616: a failure there leaves the running container untouched; do not remove the step). Recreate `api` only.
* **ddp-sync on EC2:** pull to `9eeecd15...`. Save the log first. Tag `ddp-sync:prod` as `ddp-sync:pre-<its sha>`. In `/opt/ddp-sync`: `DDP_CORE_SHA=a52c930376c8cba385ca3d7a773ee740f1e904e0 DDP_SCRAPERS_SHA=c9b345c743f330cbe7c735f3dd1ae84ba5794052 docker-compose -f infrastructure/docker-compose.prod.yml build ddp-sync`. Recreate `ddp-sync` only.
* **Mac host (Ramon's step, not yours):** `SCRAPERS_IMAGE=...ddp-scrapers:v104 ./refresh-api-v3.sh` (or `SCRAPERS_IMAGE_CORE=a52c93...`), from api-v3 `main` `2454ddf3`.
* After the restart, read the start-up lines: the resume lines for anything in flight, and that each resumed job's state lock exists in `ddp-sync status` as owned by the resumed run.

## Part 3. Checks after (paste every line)
1. `python3 check-core-pin-drift.py --image-core a52c930376c8cba385ca3d7a773ee740f1e904e0 --container <api-v3 container> --sync-container ddp-sync-ddp-sync-1`: **exit 0**, and ddp-sync's scrapers commit `c9b345c7` printed.
2. Both containers healthy; `/schedule` job count unchanged from 0c; 0 errors in the first minutes of ddp-sync's log; `ddp-sync status` (locks of anything resumed; "Safe to restart").
3. **Replay through api-v3 with `include=votes`**, quoting each vote event's `dedupe_key`: Kentucky 2026RS `SB 197` (3 events), `HB 56` (2), `SJR 134` (1): all non-empty (as `f6da30b` Part 4 and `4bfb2f1`).
4. **One `bill_types_only` list check:** Hawaii 2026, the same two counts as 0e (6,728 without the option, 6,132 with it; unchanged by the rebuild).
5. The first nightly start after the rebuild (WA 02:30 UTC) shows no start-up error.

## Order against the manifest rollout (separate gos)
1. This rebuild first. 2. Then the manifest rollout of #527 and #530: **pull first, then `rollout-manifest.sh` as a dry run, then the real run**; `check-jurisdiction-drift.py` expected exit 0 for every state, including Nevada's `clean_nv_text`. 3. Then the watched Nevada run. 4. Then the watched Louisiana run. Each under its own go from Ramon naming it. Nothing in this note asks for steps 2 to 4.

## Rollback
* api-v3 (each host): retag the `pre-<commit>` image as `ddp-openstates-api:local` and `docker-compose -f <compose file> up -d --force-recreate --no-deps api`.
* ddp-sync: retag `ddp-sync:pre-<sha>` as `ddp-sync:prod`, recreate `ddp-sync` only. (A rollback to the old code clears locks again at start-up and drops unrecorded sessions again: list what is in flight before you roll back.)
* Rolling back the rebuild undoes no data and no manifest. Image v104 stays registered (deregistering revisions 106 and 33 is Ramon's step and is not part of this).

## Not authorized
Any other state; any scrape or re-import, manual or scheduled-by-hand (including restarting the dropped Florida and Virginia sessions: that is your own standing practice, name it before you do it); any `--commit` of a recompute, refresh or relabel; **the manifest rollout (a separate go)**; registering or deregistering any image or task definition; the broker release (ddp-broker-py #888); `replica_routing`; `legbot_replica`; VoteBot's state list; creating, changing or deleting the Florida lock hold by hand; any broker write; a restart or recreate beyond `api` and `ddp-sync`.

## What I check on the Mac side
Your pin-check and replay lines against the values above; the Mac host's api-v3 pin check (Ramon's refresh); the Mac replica's Hawaii list counts; the manifest dry run after this. "Live in production" comes only from your notes.

Tickets: OPEN-588, OPEN-633, OPEN-969, OPEN-957; SYNC-207, SYNC-208, SYNC-180, SYNC-188.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
