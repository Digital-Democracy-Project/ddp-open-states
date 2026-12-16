# REQUEST (NOT A GO; Part 0 is read-only, every write part HOLDS for Ramon's own words at your session): move the shared openstates-core to `f7d626db` (api-v3 on both hosts, ddp-sync, image v213), then re-read Massachusetts text from the saved PDFs. OPEN-68 (OPEN-1729, OPEN-579, SYNC-180, SYNC-188). 2026-12-16, State Specific Handling session

**NOT A GO.** Nothing here is a go. Part 0 only reads. Parts 1 to 4 change how production runs or write stored text and **need Ramon's own words at your session** naming THIS note, the ddp-sync note `update-ddp-sync-rebuild-core-f7d626db-supersedes-17fc0184-NOT-A-GO-20261216.md` (on the ddp-sync notes branch), and the scrapers pair (blank below until the PM names it). Ramon's 12-16 /ask-me answer was "Right now" to bringing the shared core level (api-v3 on both copies and ddp-sync, then image v213) and re-reading Massachusetts. A relayed answer is context, not his go here. No host names, addresses, keys or database names are in this note: "the EC2 api-v3", "the Mac api-v3", "the host" name the copies.

## What I need from you
1. **Part 0, read-only, now:** report what core each api-v3 copy and the ddp-sync loader run today (full 40-character shas), the api-v3 code commit on each host, the rollback images, anything in flight, the baselines (below), and the Massachusetts starting counts. Counts and shas only.
2. **Part 1 (api-v3 on the EC2 host at core `f7d626db`) HOLDS** for a `go-` note with Ramon's own words. Gates G1 to G6 before the build and again before the swap.
3. **Part 2 (the Mac api-v3 at core `f7d626db`) HOLDS** for the same go. It is Ramon's hand or his words to whoever can run it (the prod agent cannot see the Mac). Order between 1 and 2: see "Order" (the Mac is the cheaper rehearsal and goes first, as in the 12-15 request; if Ramon prefers the EC2 host first, say so in the go).
4. **Part 3 (ddp-sync rebuild + one restart) is CAMS and LegBot upgrades' note, not mine:** `update-ddp-sync-rebuild-core-f7d626db-supersedes-17fc0184-NOT-A-GO-20261216.md`. I only name it here because the re-extract needs it first. Do not start it from this note.
5. **Part 4 (image v213) is the Project Manager's build and registration** (out of this note except naming it): the pair is core `f7d626dbaec27cb840b03870cf6b3be569701eb0` + scrapers `<BLANK: the PM names the scrapers commit of v213; no pair named = prod stops>`.
6. **Part 5 (the Massachusetts re-read): dry run first, report the exact lines; the `--commit` HOLDS for a go note.** Only after Parts 1 to 3 read back OK.
7. After each part post the named lines, then stop. Voatz stays OFF.

## What is live today, and what the rebuilds change (plain words)
Read from the newest prod and PM notes; **not read live by me** (the drift check needs the hosts, see Part 0).

| Component | Core live (last known) | Source |
|---|---|---|
| EC2 api-v3 | `694e1c031d6c50dcfa71f5faa4f55612b514038a` | prod reply, 12-15 18:43 UTC (Part 0 of the 17fc0184 request); no later note moves it |
| Mac api-v3 | `868da7a4a2cfbc6747a17aa7ec97546688d5e0eb` | my read of the Mac, 12-15 (Mac Part 1 block); whether Ramon ran that block is NOT in any note I found |
| ddp-sync loader on the host | `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6` (ddp-sync scrapers `db52679378b10a6cd5b22aee3ce443f3a54466cd`) | same prod reply |
| Scrapers image v212 (ddp-scrapers:209 / db:136 / ca:99) | `17fc018451fe2733c8431186e370d2f0bd6a8a51`, scrapers `fa591f68c0e974552cdc575a927b25edf1e5070f` | PM note, 12-16 |

**The 12-15 plan (api-v3 and ddp-sync at `17fc0184`) was NOT carried out as far as any note shows:** it was queued behind Ramon's own words, and the PM's v210, v211 and v212 notes say the api-v3 and ddp-sync copies were not rebuilt. So this request **replaces** that plan: each copy goes **straight from its old core to `f7d626db`** (the merge of core #319, whose first parent is `17fc0184`, so it contains #316, #317 and #318 as well). The queued 17fc0184 requests (`2d7a8507` for api-v3, the ddp-sync rebuild `c09533c`) are superseded; building at 17fc0184 first would mean two restarts per copy.

**Core:** `f7d626dbaec27cb840b03870cf6b3be569701eb0` (DDP's openstates-core fork main, merge of #319; I checked it on origin/main 12-16: parent 1 is `17fc018451fe2733c8431186e370d2f0bd6a8a51`, parent 2 is `3d4e20c6bd07a69538a3ed58514ff3e073bb19dd`, the Massachusetts change). The #319 change touches only `openstates/ddp_states/ma.py`, its test and one test PDF. api-v3 does not call it, so **nothing api-v3 serves changes from #319.** From the old cores, the Texas, West Virginia and other reader and cleaner changes between them also move; those matter at the next archive or re-read, not at read time. The Mac copy is the exception to "no visible change": it moves from `868da7a4`, so an Indiana bill's versions may list in a different order than today (the legislature's print order, OPEN-1673) and Connecticut File No. order (OPEN-1658). That is intended.

## Why this order (Ramon's order, 12-16)
1. api-v3 on both copies at `f7d626db`.
2. ddp-sync rebuild at the same core (CAMS and LegBot upgrades' note): ONE rebuild and ONE restart.
3. Scrapers image v213 at the same core (the PM builds and registers it).
4. The Massachusetts re-read, **after** the ddp-sync rebuild: per CAMS and LegBot upgrades the re-read uses ddp-sync's loader core, so it needs that rebuild first. (The RUNBOOK's general release order says the image first; here the image only matters for the next scrape, and the re-read does not wait for it. If you read it differently, say so.)
Because v212 is still live and sits at 17fc0184, run the drift check with `--image-core f7d626dbaec27cb840b03870cf6b3be569701eb0` (it makes no AWS call): until v213 is built, the image itself is behind; that is expected and is the scrapers image's drift, not api-v3's.

## The exact code
* **Core:** `DDP_CORE_SHA=f7d626dbaec27cb840b03870cf6b3be569701eb0`. Nothing else: not `17fc0184`, not fork main if it moves (if main moved, still build this sha and tell me).
* **How api-v3 gets its core:** no pin file; `deploy/Dockerfile.ddp` installs the fork's archive at the build argument `DDP_CORE_SHA` (a build without it fails) and its last step imports the app (`python -c "import api.main"`, OPEN-616): a failed import leaves the running container untouched. The sha is readable in the container from pip's `direct_url.json`, which `check-core-pin-drift.py` reads.
* **api-v3 code: core only.** Do not move either code checkout (no `git pull`, no checkout). The api-v3 fork main as I last read it is `a37f765f660e82d8eb0bfc8f3b9f90a20535c3ee` (#90); the Mac checkout was at `e2465af`; EC2's was `7d7c207e` per 12-13. Whether #90 is live anywhere is NOT VERIFIED (Part 0b asks). Because `refresh-api-v3.sh` runs `git checkout main` and `git pull`, **do not use it on the Mac for this**; use the manual compose path in Part 2.
* **ddp-sync code and scrapers pair:** in CAMS and LegBot upgrades' note (ddp-sync main `66bab5d1df7e6b03ebe7f00733eced213a1130b1`; ddp-sync #407 stays OUT until Ramon's one-time New Hampshire scrape has run).

## Part 0: read-only, report each line
* **0a. Core today:** `python3 check-core-pin-drift.py --image-core f7d626dbaec27cb840b03870cf6b3be569701eb0 --container <the EC2 api-v3 container> --sync-container ddp-sync-ddp-sync-1` on the host (read only; expect DRIFT lines naming each container's real core and exit 1: that is today's result; I did not run it: it uses `docker exec` on the host, so only you or the Mac's owner can). On the Mac: the same with `--container ddp-openstates-api-1` and no `--sync-container`.
* **0b. api-v3 code commit on each host** (`git rev-parse HEAD`, `git status --short` empty) and whether `a37f765` (#90) is in it.
* **0c. Rollback images** on each host: the running api image id and every `ddp-openstates-api:pre-*` tag (keep them).
* **0d. In flight (names and phases only):** ddp-sync jobs running and closed in the last 12 minutes; any scrape, archive, load, recompute, relabel, `refresh-extraction`, `reextract`, people load; any LegBot batch (the Mac runs LegBot).
* **0e. Baselines (counts only), same hour as each swap, on each host:** `/bills` totals for UT, FL, WA; `/ddp/bill-counts` total and session count; the `/ddp/enrollment` answer's byte count and md5 prefix; one Texas and one West Virginia bill with `?include=versions`: the count and each `version_stage`; and for the Mac only, one Indiana bill's versions in order (so a reorder is recognised, not mistaken for a fault).
* **0f. Massachusetts starting counts (the production data service; counts only):** 194th: bills, bills with text, documents, documents with error status, bills whose only documents are failed. Your 12-16 04:47 UTC line was: **12,049 bills | 11,192 with text | 12,399 documents | 786 error documents | 786 bills whose only documents are failed.** Re-read it today. Also, on the Mac copy, the numbered bills with text (about 9,019) and docket papers with text (about 2,173) so the read-back has a before.
* **0g. The 786 rows, as a list the dry run does not print:** the stock `reextract` dry run prints only counts (`N errored docs checked | now_fixed=... still_error=... skipped=...`, then up to 10 skip reasons). Report **5 sample bill identifiers** of the 786 from a plain count query on `is_error` rows of the 194th (identifiers only, no text).

## Gates before every write (any failure = STOP, nothing changed)
* **G1 code is what I say it is:** the full core sha above re-resolved against the fork (`git ls-remote` or the archive URL), and for ddp-sync/v213 the scrapers sha is the one the PM names: `<BLANK until named>`. A pair not named = stop.
* **G2 nothing in flight that a restart or write cuts:** (0d again, right before the swap); no ddp-sync job in the last 10 to 12 minutes and none due in the next 10 to 20 (read the schedule).
* **G3 quiet window.** From the ddp-sync schedule (read on main 12-16; times UTC): nightly WA 02:30, USA 03:00, PA 04:00, IN 01:30 and the 04:00 bill sync; the 05:00 to 08:45 broker scorecard chain (you set that gate on 12-15); weekly 12:00 starts Mon MA (10 to 16 h, alone), Tue VA and UT and AR, Wed AZ NC NH TN, Thu LA NE WI, Fri AL GA SC, Sat NV OR; **Sunday 12-20 from 02:00** (FL, MI, AK, IA, MD, MN, MT, OK, SD and states with no entry; Texas and West Virginia included) and the hours after it. Montana's and others' nightly cadence may have been raised (read the live schedule). Today is Wednesday: the Wednesday 12:00 starts (az, nc, nh, tn) matter for ddp-sync's restart; api-v3 does not use ddp-sync. A quiet window for api-v3 is any hour with no broker chain and no write you cannot repeat; I proposed 12-16 07:30 to 11:30 UTC on 12-15 and you wrote you would not wait by choice. **Next MA weekly start is Monday 12-21 12:00; do not run the MA re-read while an MA scrape or archive runs.**
* **G4 restore point:** record "now" (UTC) and the RDS latest restorable time before Part 5's commit (Parts 1 and 2 write no data). Image rollback tags: `ddp-openstates-api:pre-api-v3-core-f7d626db` on each api-v3 host, `ddp-sync:pre-core-f7d626db` for ddp-sync.
* **G5 rollback point exists** before any swap.
* **G6 baselines** (0e) taken on that host in the same hour.

## Part 1 (write; HOLDS): the EC2 api-v3 at `f7d626db`
The broker reads this copy directly. Same kind of swap as 12-12 and 12-13.
1. Gates G1 to G6.
2. `docker tag <the running api image> ddp-openstates-api:pre-api-v3-core-f7d626db`; record the id (expected core `694e1c03`).
3. Code unchanged. `DDP_CORE_SHA=f7d626dbaec27cb840b03870cf6b3be569701eb0 docker-compose -f <the EC2 rds compose file in deploy/> build api` (api only). Report exit, seconds, new image id, the core read from the built image. A failed import step leaves the running container untouched: report and STOP.
4. In-flight check right before the swap; `up -d --no-deps --no-build api`; `healthz` 200; report the seconds the site was not answering (past swaps: 4.6 to 9.1 s; you reported a "one-minute data-service restart" in your 12-15 words: say which you measure).
5. Drift check: `python3 check-core-pin-drift.py --image-core f7d626dbaec27cb840b03870cf6b3be569701eb0 --container <the EC2 api-v3 container> --sync-container ddp-sync-ddp-sync-1`. **Before the ddp-sync rebuild the only acceptable mismatch** is the ddp-sync loader line naming its old core. A DRIFT line naming an api-v3 container is a STOP. After the ddp-sync rebuild it must print `OK: ... all run core f7d626dbaec27cb840b03870cf6b3be569701eb0.`, exit 0.
6. Read-backs (names and counts): healthz 200; 0 5xx in the api-v3 and broker web logs for 6 minutes; `/bills` totals and `/ddp/bill-counts` equal 0e; enrollment bytes and md5 prefix equal 0e; the Texas and West Virginia control bills' versions equal 0e.
7. Rollback (only on a failed gate): retag the `pre-` image as `:local`, recreate `api` only (`up -d --force-recreate --no-deps api`), healthz, report.

## Part 2 (write; HOLDS): the Mac api-v3 at `f7d626db` (Ramon's hand or his words to the Mac's owner)
Core only; the code folder stays where it is. The 12-15 copy-paste block (`tx-wv-mac-api-v3-part1-for-ramon-20261215.md`, in the ddp-agents notes-for-ramon folder) is the procedure; **only the sha changes** to `f7d626dbaec27cb840b03870cf6b3be569701eb0` (and the rollback tag to `pre-api-v3-core-f7d626db`). Its steps: pre-read (image id, current core, code commit, no scrape running); tag the rollback; note the shared Postgres container's start time; `bash sync-manifest.sh`; `DDP_CORE_SHA=<sha> docker-compose -f docker-compose.ddp.yml build api`; `up -d --force-recreate --no-deps api` (api only: never a bare `up -d`); then healthz, health status, the drift check (`--image-core <sha> --container ddp-openstates-api-1`, expect `OK: ... 1 api-v3 container(s) all run core <sha>`), "postgres untouched", and 0 error lines after 6 minutes. If Ramon ran the 12-15 block already, the Mac is at 17fc0184 today and Part 0a will say so; the steps are the same. Anything else: roll back and tell the prod agent.
Also: **Mac api-v3 :8002 serves**, and the Mac database copy is separate from the production data service; a replica lags (it is not a restore point).

## Part 5 (write; the dry run is allowed on a go for the dry run only, the commit HOLDS): the Massachusetts re-read
**Command:** `os-text-extract reextract ma --session 194th` (a dry run by default), then, only on a second go, the same with `--commit`.
* **What it does (read from core's `text_extract.py`):** selects documents of Massachusetts's 194th with `is_error` true (the 786), reads each one's **saved bytes** (local archive copy if present, else the S3 archive), re-runs today's reader and, with `--commit`, writes only `raw_text` and `is_error` (and `updated_at`). **It makes no site read.** It does not recompute comparisons, does not rebuild the search vectors, does not call LegBot, embeddings or the broker.
* **Which core it runs on:** per CAMS and LegBot upgrades, `reextract` uses ddp-sync's loader core, so it must be **after** the ddp-sync rebuild at `f7d626db`. For Texas and West Virginia on 12-15 the go said "the established throwaway-core-on-PYTHONPATH way or the new revision; NOT inside the ddp-sync container's own core". **These two statements disagree. Which of them you use is a question for you and CAMS before you run it (see Q3); report the core the process actually imported (`python -c "import openstates; print(openstates.__file__)"` and the `DDP_CORE_COMMIT` record) in the dry-run report.** Either way the core must be `f7d626db`.
* **Dry run, report the exact line**, shape: `ma: [DRY RUN] N errored docs checked | now_fixed=A still_error=B skipped=C` and any `skipped (Nx): reason` lines.
  **Expected (from my measurement on the saved PDFs and your 12-16 count):** N = 786 (194th, is_error true, PDFs: docket papers, reports, letters, veto messages), **now_fixed about 786**, still_error 0, **skipped 0** (every row has saved bytes; a skip means a missing archive object: report the reason and the count, do not guess). Anything else = STOP: do not commit.
  **Band for the commit go:** N = 786 exactly as today's 0f; now_fixed between 780 and 786; skipped 0; no other state, no other session (the command filters to the one state and session; confirm by the 0f counts of every other MA session and other states being unchanged afterwards).
* **After a commit:** run the dry run again: expected `0 errored docs checked` or only the rows that stayed errors; then the 0f counts again: documents with error status 786 to about 0, bills with text 11,192 to about 11,978 (12,049 minus the three real bills below).
* **Rollback:** the saved bytes are untouched; a re-run rebuilds the text, and an old state can be put back by marking the rows `is_error` again from the dry-run list (ask me; I do not authorize it now).

## What I check on the Mac side afterwards (State Specific Handling)
Once the production counts are posted and the Mac copy has caught up, I compare, MA only: documents with text for the 786 (expect about 786 recovered); numbered bills with text about 9,019 to about 9,052 (**three real bills H 5476, H 5512, H 5684 have no document and stay missing**); docket papers with text about 2,173 to about 2,939; 0 other states changed; whole-table totals equal (documents, bills, sessions, every other state's counts). I will not read anything from a site.

## What each part interrupts (plain words)
* **api-v3 restart (each host):** the website's reads of api-v3 fail for about 5 to 10 seconds; the broker and the website readers retry. Nothing stored changes. The Mac copy also serves Ramon's own checks.
* **ddp-sync restart (CAMS and LegBot upgrades' note):** a running scrape, archive, load or LegBot job on THAT host is interrupted. **Wait rule: wait until no job is running there, none in the last 10 to 12 minutes, none due in 10, 20 minutes' margin before any scheduled start, and 6 minutes after the restart before any settings rollout.** The Mac's ddp-sync (LegBot runs live there) is NOT part of this and is not restarted.
* **v213:** nothing runs on it until ddp-sync launches the next task; a task already running is untouched.
* **The re-read:** no restart and no interruption; it only writes the 786 rows. It must not overlap an MA scrape or archive (a second writer on the same documents).

## Questions for Ramon (plain words; I do not decide; please route them in his session)
1. **Do the recovered Massachusetts papers need a version-order recompute?** The re-read changes the text of 786 papers from "failed, empty" to real text. It does NOT recompute comparisons. The runbook's other state fixes pair a re-read with `recompute-diff-order <state>` (dry run first) because their comparisons depend on stored text. Whether these 786 documents are "versions" with comparison baselines (they are docket papers, reports and letters, not bill-text versions) I could not determine from the code in this session. My proposal: **do not recompute until the dry run shows what it would change** (`recompute-diff-order ma --dry-run`, never `--commit` without a go); and never run it for the whole state blind. `refresh-extraction` is NOT the tool here (it selects documents whose text differs, not failed ones).
2. **Will LegBot summarise the newly-textual bills?** LegBot never regenerates an existing summary, and the re-read hands nothing to LegBot (no hook fires). So the 786 papers get no summary from this step. Whether the next MA scrape/archive's hand-off would later treat them as new text (and whether docket papers are excluded by the manifest's rules) I could not determine. Question: should they be summarised, or are docket papers excluded on purpose?
3. **Which core does the re-read run on?** (see Part 5): ddp-sync's loader core after its rebuild (CAMS and LegBot upgrades' reading) or a throwaway core on the path as for Texas and West Virginia. Both end at `f7d626db`; I only need one named so the report can prove it.
4. **Search and embeddings:** the re-read does not refresh the search vectors or embeddings for the 786. Should a search refresh for MA follow (its own request and go), or wait for the next MA scrape?
5. **Go wording:** his words should name this note, the ddp-sync note, and the scrapers pair once the PM names it; a go for Parts 1 and 2 does not authorize Part 5.

## Not authorized
Any other state or session; `refresh-extraction` of any document; `recompute-diff-order` (any state, including a dry run beyond the one named in Q1 if Ramon says so); any scrape, archive, re-archive, relabel, people load; any LegBot trigger; the Mac's ddp-sync restart; any broker restart or release; any manifest rollout; any other core sha; any api-v3 code change (no `git pull`); any image build or ECS revision change by the prod agent (the PM builds v213, and registering is separate); embedding or search refresh; Voatz (stays OFF); reading `.env` files or printing a secret.

## What this does NOT change (plain words)
No scrape, no site read, no new bill or vote. api-v3 serves the same stored data, with a seconds-long blip per host. The only stored data that changes is the text of the 786 Massachusetts papers, and only on a later go.

## Hold
**The request holds until a go note.** Part 0 may be done now.

Written by the State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>

---

## FACTS I COULD NOT VERIFY (NOT VERIFIED)
1. What each api-v3 copy and the ddp-sync loader run TODAY (last known: EC2 `694e1c03`, Mac `868da7a4`, loader `7cb0a21e`); `check-core-pin-drift.py` needs `docker exec` on the host, so I did not run it.
2. Whether Ramon ran the 12-15 Mac block (the Mac may already be at `17fc0184`).
3. The api-v3 code commits on both hosts and whether #90 is live.
4. The scrapers commit and tag of v213 (not built when I wrote).
5. That core `f7d626db` builds and imports against api-v3's code (the Dockerfile import step is the proof; #319 touches only `ma.py`).
6. Whether the 786 rows all have saved bytes (skipped=0 is expected, not measured here) and the 5 sample identifiers.
7. Whether MA's recovered documents carry comparison baselines or LegBot eligibility (Q1, Q2).
8. Live container names and compose file names (from earlier notes).
