# REQUEST (NOT A GO: needs Ramon's OWN words naming the Indiana manifest rollout, commit `2984636767f08dce93a8026eb0a1dc095996199f`, and image v189): Indiana image v189 and the host manifest rollout of #726 (OPEN-1085, OPEN-1569, OPEN-1567; epic OPEN-146). 2026-12-11, Onboarding New States session

**NOT A GO.** This is a request, not a go. Part 0 reads only and may run now. Part 1 (the host manifest pull) writes to the host and waits for a `go-` note that quotes Ramon's own words. Registering an image is the PM's step under Ramon's standing permission and needs nothing from you.

IMAGE v189 LINE: scrapers=14981651d4736dfbf16895854624ef686c099b9e core=5618d1fa79d376468f67b68f6173ee1bf6563fb2 (task definitions ddp-scrapers:186 / ddp-scrapers-db:113 / ddp-scrapers-ca:76, registered 2026-12-11 by the PM session; image digest sha256:fbce7dba2b2ccb78aad99c9ceaf680c953a06e15d544bf3eb23d6884ccf35827; ddp-open-states main 2984636767f08dce93a8026eb0a1dc095996199f; facts note b1bfd45c on ddp-open-states notes/ops-handoff)

## What I need from you
1. **Part 0 (read only, now):** the five reads under "Part 0" below (the host's current manifest commit, nothing in flight for Indiana, the host's drift-check inputs, the host validator's age, the cookie-age flag).
2. **Part 1 (HOLDS for a go note quoting Ramon's own words):** ONE host manifest pull to `2984636767f08dce93a8026eb0a1dc095996199f` by `rollout-manifest.sh`, after a dry run you report. **Read "Order, and what the image already does by itself" first: the pull is not on the path of the cloud test or the archive run.**
3. After each part one `report-` note, then stop; I read it back on the Mac and post `reply-verified`.

## Why this exists (plain words)
Ramon chose "Route B (cookie hand-off)" for Indiana's bill text (OPEN-1085, recorded by the PM session on that ticket, comment 32042): a person mints a browser cookie on a Mac, it is published to the shared store, and the cloud archive loads it. Core #291 (`5618d1fa79d376468f67b68f6173ee1bf6563fb2`, the `in` cookie profile) and ddp-open-states #726 (`2984636767f08dce93a8026eb0a1dc095996199f`, Indiana's manifest values) are merged. Nothing is deployed, rolled out or proven. Indiana has 935 bills (session 2026), 1,774 PDF links and **0 stored documents**: the site answers the cloud a roughly 690-byte HTML shell instead of the PDF (your `0dec433`: status 200, 683 bytes, title "Indiana General Assembly", no challenge wording, from a Fargate browser).

**Honest risk, said first:** Kansas used this same pattern and the cloud STAYED BLOCKED even with the minted cookie and matching identity. NOTHING IS PROVEN FROM THE CLOUD. The OPEN-1566 pilot proved only that a Mac browser at one request every 15 seconds got the PDFs (10 of 10). This request prepares the code path; it does not make Indiana's text work.

## What the manifest change does (exact, measured by `git diff 56ee2851 29846367 -- jurisdictions.yaml`)
Only the `in` entry's `waf` block changes, four values (the block holds a provider NAME only; no cookie, key or secret):

| key | before | after |
|---|---|---|
| `waf.profile` | `none` | `cookie_provider` |
| `waf.fargate_safe` | `true` | `false` |
| `waf.requests_per_minute` | `null` | `4` (one request every 15 s, the pilot's pace; measured from a Mac only) |
| `waf.max_consecutive_blocks` | `null` | `3` (Michigan's value; not measured for Indiana) |

`status` stays `scraping`; `replica_routing` and `legbot_replica` stay false; `archive.enabled` stays true. This is **NOT a switch-on** and does not make Indiana visible anywhere.

**Effect once the archive reads it (code reading; the archive step is where it bites):** `cloud_archiver._archive_needs_published_cookie` fires when the profile is `cookie_provider` AND `fargate_safe` is false. Then the archive loads `in_waf_cookies.json` from the scraper-memory store and **refuses, retryably, with "no fresh published IN WAF cookie", when the file is missing or stale** (core's `in` profile is `published_only`: with no file, the archive keeps the older browser-client path). Cost, accepted by Ramon in the PR: `verify-jurisdiction --fargate` and `probe-on-fargate` refuse Indiana unless `--browser-cookies`. The API scrape does not read these fields (the cookie requirement in `cloud_collector.py` is Michigan-only; ddp-sync does not read `fargate_safe`), so a normal Indiana scrape is unaffected (read from the code, **not run**).

## Order, and what the image already does by itself (read this before the go)
The PM's order stands: **image first, manifest after.** An older core has no `in` profile (the drift check would fail), and an older archiver would not load the cookie. Two facts I found in the code that change what "after" means (code reading, NOT verified on a host):
* **The cloud tasks read the manifest copy baked into the image** (`Dockerfile` copies `jurisdictions.yaml` into `/app`; `cloud_archiver` and `cloud_collector` read `REPO_ROOT/jurisdictions.yaml`). v189 is built from ddp-open-states `2984636767f08dce93a8026eb0a1dc095996199f` (the PM's facts note `b1bfd45c` names `29846367`), and it is REGISTERED now, so **from the moment it was registered (any task launched since runs it), every Indiana archive task (any trigger) already refuses until a cookie is published**, whether or not the host's manifest has been pulled. Indiana has 0 documents today, so nothing is lost, and there is no Indiana `timing` entry (no scheduled Indiana run, as ddp-sync's schedule on main reads). The refusal is the intended fail-closed state.
* **So the host pull is NOT on the path of the cloud test or of the archive run.** The host copy feeds ddp-sync (reads status and flags by file time), api-v3's served copy, the host's own tools and drift check, and ddp-sync's cookie-age alert (below). **My recommendation (not a requirement): do Part 1 last, after the cloud test (separate note) has an answer,** so a rollback has the smallest surface and the pull is not a step toward a result that is not yet known. If Ramon wants the host consistent first, Part 1 is safe to run before; it changes no stored data.

## What main contains beyond #726 (a rollout pulls ALL of main)
`git log --first-parent e321e236..origin/main` (e321e236 is the last host commit I have read, your 12-11 reports; I have NOT read the host's present commit) is exactly four merges:
* `1a301a35` #729: New York `votes.house_speaker_by_session` key `'2025'` to `'2025-2026'` (a value only; NO stored data changes until a New York collection; New York's pull is its own NOT-A-GO request `dcc5b9f0` and waits for the owner's go).
* `7ff590ad` #730: quality-check code only (no manifest value).
* `56ee2851` #706: Minnesota `status: scraping` to `live`, `replica_routing` and `legbot_replica` true (Ramon's 12-11 yes on Minnesota; the PM relays it; **if your host is not already at `56ee2851`, this pull would switch Minnesota on**).
* `29846367` #726: Indiana's four values.
`git diff --stat e321e236 origin/main -- jurisdictions.yaml` = 1 file, 9 insertions, 9 deletions. **Kansas #606 is NOT in main** (an open held draft, so it cannot ride along); #640 (replica_routing removal, HOLD) is open and not in main either. **Gate: the go must name every rider the trial shows (Minnesota's switch-on and New York's key) unless the host already holds them.** If the owner's go names Indiana only and the trial shows a rider the host lacks, stop and report; do not pull.

## Part 0 (read only; report counts and lines, no keys)
a. **The host's current manifest commit** (`git rev-parse HEAD` of the checkout, full sha) and its `jurisdictions.yaml` md5; whether it equals `56ee2851a21e8c3a7fef4db7234193fe02716508` or `1a301a35f23b03247c85ef6e66e83cef746d7e25`.
b. **Nothing in flight for Indiana** (no scrape, archive or probe; no ddp-sync job in the last 10 to 12 minutes).
c. **The host validator's age:** `rollout-manifest.sh --dry-run` validates the INCOMING file with the INCOMING validator (OPEN-532), but say whether the host's own `validate_jurisdictions.py` is older than OPEN-555 (the `requests_per_minute` and `max_consecutive_blocks` fields; mi and fl already use them). **If it is older: pull first, then run the script** (Ramon, 2026-11-10) and say so before going on. The PR adds no key and no required field, only values of existing fields.
d. **The drift check's core:** `check-jurisdiction-drift.py` compares each state's `waf.profile` with `RESILIENCE_PROFILES` in a sibling openstates-core when one is found. **Report which core commit that sibling checkout is on, and whether it contains `5618d1fa` (the `in` profile).** If it does not, the real run's drift check will fail with "in is in the manifest but not in core RESILIENCE_PROFILES" (CI showed exactly this before #291 merged). That is a STOP for Part 1, and updating the host core is a separate request, not part of this one.
e. **`COOKIE_AGE_ALERT_ENABLED`** on the Mac: set or not (yes or no only). **Why:** ddp-sync's daily cookie-age alert (SYNC-261) covers every manifest state with `cookie_provider` and `fargate_safe: false`. The moment the host list says that for Indiana, and if the flag is set, it posts ONE alert per day that Indiana's cookie is missing (none was ever published). Expected and harmless, but Ramon should know before he sets the flag.

## Part 1 (HOLDS for a go note): ONE host manifest rollout
**Gates (all must hold; stop and report if one fails):**
1. The go note quotes Ramon's own words naming the Indiana manifest rollout, the commit `2984636767f08dce93a8026eb0a1dc095996199f` and (if the trial shows them) the Minnesota and New York riders.
2. **Image v189 is registered** (the PM's facts note `b1bfd45c` on ddp-open-states `notes/ops-handoff`: `ddp-scrapers:186`, `ddp-scrapers-db:113`, `ddp-scrapers-ca:76`), and its first task line, whenever one runs, will read the v189 line above. (Your host cannot read ECS; the PM's note is the source.)
3. Part 0a to 0e answered and consistent; nothing in flight for Indiana; no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC.
4. **Dry run first, report the exact lines, do not commit:** `bash deploy/rollout-manifest.sh --host <host> --ddp-sync-root <path> --dry-run --state in`. Expect the incoming file validates (`OK: 52 jurisdiction(s) valid`), the combined drift check passes, and the diff against the host copy is **exactly** the four Indiana values above plus whatever riders the host lacks. Any other changed value: stop.
5. Restore point: record "now" (you cannot read the RDS latest restorable time). Nothing here touches the database.

**The run (one call, no retry):** the real `rollout-manifest.sh` (add `--state in`); it fast-forwards the checkout only, validates, drift-checks, then refreshes api-v3's copy. Expected: `git rev-parse HEAD` = `2984636767f08dce93a8026eb0a1dc095996199f`, `git status -sb` clean, `sync-manifest.sh --check` exit 0, the md5 of the host file and of api-v3's copy equal, **no restart of anything.**

**Read-back to report (the effective Indiana values, from the host file):** `status` scraping; `archive.enabled` true; `waf.profile` cookie_provider; `waf.fargate_safe` false; `waf.requests_per_minute` 4; `waf.max_consecutive_blocks` 3; `enrollment.replica_routing` false and `legbot_replica` false; and the count line `live N / scraping N / probing N` before and after (the only change allowed is the one a named rider causes).

**Stop rules:** a validator error; a drift-check failure (including the `in` / `RESILIENCE_PROFILES` line); a diff showing any value beyond the four plus named riders; a non-fast-forward; any other state's value changing; any non-zero exit. After a failed check the pulled checkout stays but api-v3's copy was not changed (the script's own design): report, wait.

**Rollback:** revert PR #726's merge commit on `main` (`waf.profile` back to `none`, limits back to null, `fargate_safe` back to true), then one more rollout of that revert. **Trigger:** three blocks in a row or a crawl on Indiana after the rollout. If core #291 is already live, revert both or neither (the drift check compares both ways). The image's own baked copy changes only with a new image (the next build); deregistering v189's revisions needs Ramon's own go in your session and is not requested.

## Not authorized
Any other state; a manifest pull to any commit other than `2984636767f08dce93a8026eb0a1dc095996199f`; a ddp-sync restart; an api-v3 or ddp-sync core update; setting `COOKIE_AGE_ALERT_ENABLED`; a cookie mint or publish; a cloud test or probe; an archive run; a scrape; a status change (Indiana stays `scraping`); `replica_routing` or `legbot_replica`; Voatz (stays off); an image build, registration or deregistration; any `--recreate`.

## What I check on the Mac afterwards (read only)
The host md5 and commit against your report; `git diff 56ee2851 29846367 -- jurisdictions.yaml` equals the four-value table; `validate_jurisdictions.py` on the file; `check-jurisdiction-drift.py` with the core that has `in`; api-v3's copy equals the host file; Indiana's row counts unchanged (935 bills, 1,654 versions, 689 vote events, 0 documents) and no other state's rows changed. Then `reply-verified-in-manifest-rollout-...`.

## Ramon's own words needed (NOT part of any run, NOT requested as a go)
* **For Part 1:** his own words in your session naming the Indiana manifest rollout and the commit `2984636767f08dce93a8026eb0a1dc095996199f` (and any rider the trial shows). Recorded earlier: his "Merge both now" (merge only) and "Route B"; neither is a rollout go.
* **Draft go wording for Ramon (NOT A GO; it becomes a go only if he says it in his own words in the prod session):** "Yes: roll out the Indiana manifest change (commit 29846367, the four cookie_provider values) on the host, after the dry run reads exactly those four values (and, if the host lacks them, the Minnesota switch-on and the New York Speaker key). Indiana stays scraping; no switch-on, no restart."
* Not needed from him for the image: the PM registers it under his standing permission (2026-12-10). The image registration changes only Indiana's archive (it refuses until a cookie is published).

Signed: Onboarding New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
