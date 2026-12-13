# REQUEST (NOT A GO; Part 0 reads only, Part 1 HOLDS for Ramon's own words at your session): release api-v3 PR #89 (`/ddp/enrollment` serves D.C.'s map `layers`), both api-v3 copies, core unchanged at `694e1c03`. OPEN-1641 (epic OPEN-184). 2026-12-13, State Specific Handling session

**NOT A GO.** This note states no go and quotes none. Ramon has given no go for this yet. **It needs Ramon's own words in the prod agent's session** before Part 1. Part 0 only reads. Ramon's chain: the Broker's release 2 (BROKER-804, the reader of these layers; BROKER-806 reads chamber names) needs api-v3 #89 live in production FIRST. You told us there is no request for it on this branch: this is it.

## What I need from you
1. **Part 0 (read-only, now; paste the lines):** the code proofs, the host state, the baselines (below).
2. **Part 1 (a write; HOLDS for Ramon's own words in your session naming this file and the api-v3 commit below):** rebuild and redeploy api-v3 on the production host at the commit below, at core `694e1c03...` (core unchanged), `api` only. Then stop and wait for my `reply-verified`.
3. **Say in your reply which of two cases you read (0e):** whether the host's manifest copy already carries D.C.'s `layers` block. If it does not, Part 1's D.C. check will show no `layers` yet; that is expected and is NOT a failure (see "What changes"), and the manifest rollout is a separate request, not asked here.
4. **The Mac copy is not yours:** the PM or Ramon refreshes it with `refresh-api-v3.sh`; I check it myself afterwards.

## What it does and why (plain words)
`GET /ddp/enrollment` already lists each jurisdiction's name, chambers and flags. api-v3 PR #89 (OPEN-1641) adds one optional field: `layers`, the map layers and seat names, read from the manifest's `layers:` block (OPEN-1640, ddp-open-states #736, merged on main). Only D.C. has that block (council wards 1 to 8 drawn; the at-large seat is not drawn). The broker's D.C. ward map (NEXT-368, BROKER-804) reads it. **Chamber names: #89 does not change them.** `chambers` (OPEN-556) was already served; BROKER-806 only makes the broker read it. The diff touches `api/ddp_enrollment.py` and `api/tests/test_ddp_enrollment.py` only (84 + 1 lines, 93 test lines). Voatz stays off; this touches nothing Voatz.

## What changes for users: nothing visible
D.C. alone gains a `layers` field on `/ddp/enrollment` (and only once the host's manifest copy carries the block). Every other jurisdiction's JSON is unchanged. **How this is proven (from the PR, not from production):** (1) the code adds `layers` to a row only `if entry.get("layers") is not None`, and the route uses `response_model_exclude_unset=True`, so an entry without the block gets no key at all (not `layers: null`); (2) the tests assert it: D.C. layers served as written beside an entry without them (that entry has no `layers` key), `layers: null` serves no key, `lower: null` in `chambers` still served, no `shared_seat` key when none; 8 misshapen blocks answer 503; the optional real-manifest test passed against #736's manifest; (3) mutation checks: `response_model_exclude_unset=False` gave 17 failures, dropping `shared_seat` gave 2; (4) full suite 733 passed, black and flake8 clean (PR body, 1 pm-review round: approve). **Not proven by the PR:** production's own JSON; that is what the before/after read in Parts 0 and 1 is for. Release order is free (an older api-v3 ignores the block; a newer one without it serves what it always did).

## The exact code (full shas)
* **api-v3 `7d7c207e9fbbe27e663d03f9dbf502640752db3a`** = api-v3 `main` at the merge of PR #89. **It is the tip of main today (read 12-13): no later commit is on main.** Re-resolve it from GitHub before the go; if main has moved, this note is void for Part 1 and I will name the new commit. Your host runs the commit of your last api-v3 report; the range from it to `7d7c207e` must hold only reviewed merges (print `git log --first-parent --format='%h %s' <running>..7d7c207e` and report every line; **`e2465afe` (#88) is the parent I know of**; anything not a merge pull request is a stop). The files #89 itself changes: exactly `api/ddp_enrollment.py` and `api/tests/test_ddp_enrollment.py`.
* **Core `694e1c031d6c50dcfa71f5faa4f55612b514038a`** = the core of scrapers image v193 (your 18:23 UTC read: `core=694e1c031d6c50dcfa71f5faa4f55612b514038a`). The build uses it via `DDP_CORE_SHA`; no core change is asked: read in 0a what the host's api-v3 runs now.
* **Manifest:** ddp-open-s tates `main` has the `dc` `layers` block from OPEN-1640 (merge `f9fffdfd573a7af583414e7f687fcfc862d0fac1`). Not asked to roll out here.

## The RUNBOOK steps this follows (ddp-open-states `RUNBOOK.md` on main, "api-v3 and the scrapers image must run one openstates-core commit")
* "**api-v3 release (either host):** the build installs core at the live scrapers image's commit, so name the image." On EC2: "the prod agent builds with `DDP_CORE_SHA=<full sha> docker-compose -f /opt/ddp-open-states/deploy/docker-compose.rds.yml build api` (EC2's compose file; ... a build without it fails), recreates `api` only, then runs `python3 check-core-pin-drift.py --image-core <full sha> [--container <api-v3 container>]` from the checkout, with the sha from the deploy output or the ops-handoff note." On the Mac: `SCRAPERS_IMAGE=<registry>/ddp-scrapers:vN ./refresh-api-v3.sh` (Ramon or the PM; stops before the build if the image's core cannot be read).
* "**The build imports the app before it finishes (OPEN-616)**": a build that fails at `python -c "import api.main"` is an image that would not have started; the running container is untouched. Do not remove the step.
* "**Rollback:** retag a `ddp-openstates-api:pre-*` image as `ddp-openstates-api:local` and recreate `api` only (`docker-compose -f docker-compose.ddp.yml up -d --force-recreate --no-deps api`). Tag `:local` as `pre-<api-v3 commit>` before every rebuild." (On EC2 use its compose file with `up -d --no-deps api`, as in your earlier reports; never a bare `--force-recreate`.)
* The manifest copy: `deploy/sync-manifest.sh --check` (exit 1 if the host's copy differs from the checkout's list); `/ddp/enrollment` re-reads the copy when its modification time changes, no recreate.

## Part 0 (read-only, now; paste the lines)
0a. **Live records:** `check-core-pin-drift.py --print-image-core` and each api-v3 container's core record (expected: api-v3 and the scrapers image on `694e1c03`; if api-v3 runs another core, say so: the build below fixes it, but report the line first). Say what ddp-sync's core is (I expect it may differ; it is not asked here).
0b. **api-v3 checkout:** `git rev-parse HEAD`, `git status --short` (expected empty), after a `git fetch` whether `git cat-file -t 7d7c207e9fbbe27e663d03f9dbf502640752db3a` finds it, the first-parent range line(s) above, and `git diff --stat <running> 7d7c207e | tail -1`.
0c. **Running image id** of `ddp-openstates-api:local` (this is the rollback point).
0d. **Baselines (read-only; key from the environment by name, never printed; one call at a time; `/ddp/enrollment` answers 403 without a key):** save the full `GET /ddp/enrollment` answer to a mode-600 file on the host and report its byte size and md5, and these names only: the number of jurisdictions, the keys of the `ut` row, the keys of the `dc` row, whether the `dc` row has a `layers` key, `manifest_mtime`. Also `GET /healthz`.
0e. **Manifest copy:** `bash deploy/sync-manifest.sh --check` and the checkout's manifest commit; does the host's `jurisdictions.yaml` contain `layers:` under `dc`? (`grep -c "id_pattern" ` on the host copy: expect 1 if rolled out, 0 if not.)
0f. **Gates (report, do not act):** nothing in flight (no scrape, import, archive, load, recompute, rebuild or restart); no api-v3 request-critical job; no ddp-sync job in the last 10 to 12 minutes; the next starts and windows (UTC): Sunday from 02:00, the nightlies in ddp-sync's `openstates_scrape.timing`, the weekly 12:00 slots, the broker's chain 05:00 to about 07:10. **Today's three launched runs (Indiana, Texas 892, Tennessee 114S1, 18:23 UTC) run on Fargate; an api-v3 swap does not restart ddp-sync or cut them, but report them and any other run you see.**

## Part 1 (a write; HOLDS for Ramon's own words naming this file and api-v3 `7d7c207e9fbbe27e663d03f9dbf502640752db3a`): api-v3 only
Gates; stop and report on any difference (no automatic rollback; rollback only on a failed check, by the saved tag):
* Part 0 lines as expected; the commit is what this note says (`git cat-file`, and main has not moved); nothing in flight; no api-v3 request-critical job; no scrape or ddp-sync job in the last 10 to 12 minutes; nothing launching in the next 10 minutes; outside the windows in 0f (api-v3 is down about 7 to 11 s during the swap and the broker reads it).
1. **Rollback point first:** tag the running api-v3 image `ddp-openstates-api:pre-api-v3-7d7c207e`; record its id and the running commit; record "now" (UTC).
2. In the api-v3 checkout: `git fetch`, `git merge --ff-only 7d7c207e9fbbe27e663d03f9dbf502640752db3a` (anything but a fast-forward stops the release). Report `git diff --stat` of the move.
3. **Build `api` only** with `DDP_CORE_SHA=694e1c031d6c50dcfa71f5faa4f55612b514038a` (EC2's compose file, as quoted above). Report the exit and the core record read from the built image (expected `694e1c03...`).
4. In-flight check right before the swap; recreate **`api` only** (`up -d --no-deps api`); `healthz` 200.
5. **Drift check:** `python3 check-core-pin-drift.py --image-core 694e1c031d6c50dcfa71f5faa4f55612b514038a` with `--container` for each api-v3 container (add `--sync-container` only if you do not otherwise report ddp-sync's core). **Expected: api-v3 `694e1c03`; the only acceptable mismatch is ddp-sync if it is still on an older core (not asked here).** Any other sha is a stop; do not "fix" it by rebuilding at another sha.
6. **Do the Mac copy's release only if you are told to; it is not yours.**

## READ-ONLY CHECKS AFTER (names and counts only)
a. `healthz` 200; no 5xx in the api-v3 log tail and no new error in the broker web log for 6 to 7 minutes after the swap (not counting scanner `Invalid HTTP_HOST` and known cache-miss lines).
b. `GET /ddp/enrollment` again, saved to a second file: same jurisdiction count; **every row other than `dc` is byte-identical to the baseline** (compare the two files' rows with `ut` as the example: same keys, same values; `manifest_mtime` equal); the `dc` row differs by **one added key only, `layers`, and only if 0e said the host copy has the block**.
c. **If `layers` is present on `dc`:** it is a list of one item with exactly these keys and values (from the #89 tests and the real manifest): `id` = `council`, `label` = `Council wards`, `id_pattern` = `^DC000(?P<n>[1-8])C$`, `drawn` = `DC0001C` to `DC0008C` (8 ids; `DC0000C` NOT in it), `seat_label` = `Ward {n}`, `shared_seat` = `{id: DC0000C, label: At-large}`; and `dc` `chambers` unchanged (`unicameral: true`, `upper: Council of the District of Columbia`, `lower: null`). **If the host copy has no block: `dc` has no `layers` key, which is the correct answer; report it; the manifest rollout is a separate request.**
d. A second jurisdiction (Utah, `ut`) answer: byte-equal to its baseline row (the proof of "unchanged").
e. The `/bills` totals you used in earlier reports (UT 2026 1,016; FL 2026 1,897; WA 2025-2026 3,411), if your host has a usable key; if not, say so.
f. Report the lines as printed, the times (UTC), the tag and image ids.

## ROLLBACK (only on a failed gate or check; time to undo about 10 to 20 s, the same as the swap)
Retag `ddp-openstates-api:pre-api-v3-7d7c207e` as `ddp-openstates-api:local`, recreate `api` only, re-check `healthz` and the `ut` row against the baseline; report; do not rebuild at another commit. Nothing is written to any data by this release, so nothing else needs undoing. The checkout stays at the new commit unless you are asked to move it back.

## Not authorized
Any scrape, import, archive, load, recompute, relabel or re-extract; any restart of anything but api-v3's `api` service; ddp-sync (no rebuild, no restart, no change); any broker change, restart or setting; any manifest rollout or manifest change (`rollout-manifest.sh`, a `jurisdictions.yaml` pull, session rows, `replica_routing`, `legbot_replica`, status, timing); the Mac copy; a core other than `694e1c031d6c50dcfa71f5faa4f55612b514038a`; any api-v3 commit other than `7d7c207e9fbbe27e663d03f9dbf502640752db3a` (never "main" or "latest"); Voatz (stays OFF); any value or secret in a reply.

## What I check on the Mac side afterwards (read-only; mine)
After the PM or Ramon refreshes the Mac copy: the same `/ddp/enrollment` before/after (D.C. `layers` with the keys above, every other row identical); that `7d7c207e` is a real fast-forward of one pull request; the build's core and your drift lines. Then the Broker's release 2 can proceed (BROKER-804, BROKER-806); I post `reply-verified-api-v3-89` on OPEN-1641.

## Not verified
Production's JSON and the host's manifest copy (everything above is read from the PR, its tests and the repo); which core the host's api-v3 runs today; whether any run is in flight; that nothing later lands on api-v3 main before the go (re-resolve the sha).

## PROPOSED pop-up wording for Ramon (PROPOSED, NOT a go)
"Update the production data service (api-v3) so it can hand the map tool D.C.'s ward layers. Only api-v3 restarts (about 10 seconds down); nothing visible changes for any state; D.C. gains one new field; the old version goes back at once if a check fails. The Broker's next release needs this first. Go?"

Tickets: OPEN-1641 (api-v3 half), OPEN-1640 (manifest half, merged), BROKER-804, BROKER-806, NEXT-368, NEXT-375; epic OPEN-184. No secrets in this note.

Written by the State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
