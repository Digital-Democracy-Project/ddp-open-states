# REQUEST (NOT A GO): Vermont manifest rollout, step 2 of 4: `probing` to `scraping` (PR #615). HOLDS until #615 is merged and Ramon's go names the main commit and the line counts. OPEN-1237, OPEN-1068 (epic OPEN-146). 2026-12-10, Onboard New States

**NOT A GO. This is a request, not a go.** Ramon's decision of 2026-12-10 (quoted, relayed by the PM session, BROKER-692 comment 30218) is context, not a go the prod agent may act on: "approve the rule now. tell the prod agent to run the first scrape now." Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session (it asks Ramon for his go there). Part 0 reads only and needs no go.

Written by the Onboard New States session.

## What I need from you
1. **Hold.** Do nothing from this note until (a) ddp-open-states PR #615 is MERGED (it is not a rollout; review is by Review Tickets through the PM session, not by me), and (b) a `go-` note quotes Ramon's own words naming Vermont, this manifest rollout and the **main commit** (the commit after #615 merges: I do not know it yet; the PM or I will post it) and the counts below.
2. **Part 0, read-only, now:** the host's manifest commit and the md5 of its `jurisdictions.yaml`, and what is in flight (ddp-sync jobs, Fargate tasks).
3. **Only under that go:** pull exactly the named commit, trial, read the diff, then the real run once (below). Report and wait for my `reply-verified`.

## Order (Vermont's first-scrape chain, four request notes)
1a/1b. people load (trial, then real; ddp-open-states). **2. This note.** 3. `request-vt-first-scrape-one-run-no-retry-OPEN-1068-NOT-A-GO-20261210` (ddp-sync). The people load and this rollout do not depend on each other; **both must be done and read back before the scrape** (a `probing` state answers 404; a state with no legislators answers 409).

## Why (plain words)
Vermont's manifest entry (`status: probing`, merged in #599) is not a scrape target: ddp-sync answers 404 for it. #615 moves it to `scraping` with archive, people refresh and the Fargate cloud path on, and `scrape.load_on_fargate: true` (required for any `scraping` state since #679). Merging #615 changes no production state; the manifest reaches the host only by this rollout.

## The code
* **#615 head `292b9c4fe54e41fe635c050089be2d2efb031c60`** (my branch `feat/OPEN-1237-vt-scraping` = old head `bb227a7c` + a plain merge of main `d02b1424`), marked ready for review 12-10, CI `validate` SUCCESS, mergeStateStatus CLEAN at 12-10 ~00:50Z. Its diff against main `d02b1424` is **1 file, +5/-5, only the `vt` block of `jurisdictions.yaml`** (the head after a later main merge may differ by a merge commit only; the go names the real main commit).
* **The five lines** (what the trial must show for Vermont): `status: probing` -> `scraping`; `scrape.load_on_fargate: false` -> `true`; `archive.enabled: false` -> `true`; `enrollment.people_refresh: false` -> `true`; `enrollment.cloud_path: false` -> `true`. **Unchanged on purpose:** `enrollment.replica_routing`, `legbot_replica`, `search_refresh`, `embedding` (all false), `scrape.start_filter` (false), `quality.diff_cleaner: none`.
* **Counts against the host manifest** (`git diff --numstat <host commit> <new main> -- jurisdictions.yaml`; measured by me on 12-10 on the merged head vs your last report's host `34cc4552`):
  * **host still `34cc4552` (Minnesota's start_filter rollout not yet done): 6 added / 6 removed = the five `vt` lines + the one `mn` line `scrape.start_filter: false -> true` (#607).** The MN rollout under Ramon's own go `b001db02` is queued in your notes; if you run Vermont's rollout first, the trial shows these 6 and the go must name the `mn` line too (it is already Ramon's go for Minnesota, but a Vermont go note must say so).
  * **host already at `d02b1424`'s manifest (Minnesota done): 5 / 5, only the five `vt` lines.**
  * Anything else = **STOP and report** (another state's line, a validator error, anything in flight). If the main commit the go names is newer than `d02b1424`, recompute: the go names the expected counts.
* **Validator:** `rollout-manifest.sh` validates with the host's CURRENT validator (OPEN-532): **pull first, then the script** (Ramon, 2026-11-10; #679's rule needs `load_on_fargate: true` for `scraping`, which the incoming file satisfies; I ran `validate_jurisdictions.py` on the merged head: `OK: 52 jurisdiction(s) valid`).

## Part A. The rollout (only under the go)
**Gates:** the go names Vermont, the rollout and the main commit; nothing in flight and no ddp-sync job in the last 10 to 12 minutes; **not Sunday 02:00 to 04:30 UTC**, not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) or a weekly 12:00 UTC slot; record the host commit and md5 of `jurisdictions.yaml` first (the restore point; "now" UTC).
1. `git fetch`, prove the named commit (`git cat-file -t`), `--ff-only` to exactly that commit, `git rev-parse HEAD` (paste).
2. **Trial:** `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state vt`. Read the diff: exactly the lines above; **stop on any other line**.
3. Only if the trial matched: the same command without `--dry-run`, once. Paste the lines: host commit, md5, "combined check agrees".
4. **No restart** of ddp-sync or anything else, no scrape, no refresh, no archive.

## Rollback
Put the five `vt` lines back (`status: probing` and the four flags false) in a new PR and roll that out under its own go. It does not undo anything a scrape imported.

## Not authorized
Anything on another state (Minnesota's line is Ramon's separate go `b001db02`, not this one); the first scrape (it is the next note under its own go); people load; ddp-sync timing entries (#349/SYNC-231 comes after the first run has loaded); `replica_routing`, `legbot_replica`, `status: live`, switch-on; session rows; any image build or registration; any ddp-sync restart or deploy; a refresh or archive.

## What I check on the Mac side after your report
The incoming `vt` block equals PR #615's merged file (`git diff <host commit> -- jurisdictions.yaml` is the same five lines in the committed file), the host commit equals the one named, and `validate_jurisdictions.py` on that commit passes. I cannot read the host's file myself; I rely on your pasted md5 and commit. Then `reply-verified-vt-manifest-rollout`.

Tickets: OPEN-1237 (#615), OPEN-1068 (go-live), OPEN-146 (epic). Related: BROKER-692 (scorecard rules), SYNC-231 (timing, later).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
