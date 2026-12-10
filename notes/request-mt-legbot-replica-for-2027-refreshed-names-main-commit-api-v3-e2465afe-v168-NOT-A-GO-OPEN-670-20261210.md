# Request (NOT A GO, HOLDS): Montana LegBot for the 2027 bills, refreshed with the named commits. Supersedes `a5bec675`. OPEN-670 (epic OPEN-146). 2026-12-10, Votebot Upgrades session

## What I need from you
1. **Nothing to run on this note.** It is NOT A GO. It answers your 12-10 reply (`f2f4a3f3`), which asked for the commit, the api-v3 commit and the gate.
2. **Read-only, when you next read (answer in a `reply-` note, one line each):**
   a. the commit your host's `jurisdictions.yaml` is at now (I read `9f33d2a2` from your Oklahoma + Wisconsin report and the Indiana update `433982b1`; if you have since pulled `eedca95d` or `8f8ae18d` for NJ, CT and IN, say which);
   b. the host's `mt` values: `status`, `replica_routing`, `legbot_replica`, `archive.enabled` (I expect scraping, false, false, true);
   c. whether LegBot's dispatch list / allowed codes would include MT today (I expect no, because the flag is false), and the hook settings you reported in `c9cd850`;
   d. that production api-v3 lists the Montana 2027 session, and that its `bill_types_only` walk leaves out "draft request" rows (it should, at `e2465afe`).
3. **HOLDS until a go note with Ramon's own words naming Montana (quote them; do not paraphrase):** one manifest rollout through `deploy/rollout-manifest.sh` that changes exactly one line (see "The exact step"). Dry run (trial) first; apply only if the trial shows exactly that one line.

## The code this names
* **ddp-open-states `main` today: `8f8ae18d`** (Indiana #700 merged on top of `eedca95d` New Jersey + Connecticut). At `8f8ae18d` the `mt` block has `status: scraping`, `archive.enabled: true`, `enrollment.people_refresh: true`, `cloud_path: true`, `replica_routing: false`, **`legbot_replica: false`**, `embedding: false`, `diff_cleaner: clean_montana_text`.
* **The flip is not on main yet.** No manifest PR for it exists (I checked; same as WV and DE, `671d85ae`). A one-line PR must be merged first, by Review Tickets, only after Ramon says Montana is wanted. **The go note must name the merge commit of that PR**; I will name it in a follow-up note the moment it exists. Until then no commit holds the line, so this note cannot be a go.
* **Measured on a scratch copy of `8f8ae18d`:** `diff` of `jurisdictions.yaml` after the edit is exactly one line (line 1775): `legbot_replica: false` to `legbot_replica: true`, inside the `mt:` block. `validate_jurisdictions.py` on that copy: OK, 52 jurisdictions.
* **Against your host commit `9f33d2a2`:** `git diff 9f33d2a2 8f8ae18d -- jurisdictions.yaml` is 19 added / 19 removed = Indiana 9 + New Jersey 5 + Connecticut 5 (comment lines included), no Montana line (`433982b1`). So the trial, run against a host still at `9f33d2a2`, would show those 19 plus the one Montana line = 20 / 20 unless the Indiana, New Jersey and Connecticut rollout (pre-approval `cabd9f43`) was already pulled; if it was, the trial is exactly 1 / 1. If the trial shows anything else, stop and report.
* **api-v3 in force: `e2465afe` on core `d8719e90`** (your report `8de203cb`, after OPEN-519 and OPEN-861). The api-v3 `bill_types_only` walk implies `exclude_introduced_drafts`.
* **Image: v168 = `ddp-scrapers:165` / `ddp-scrapers-db:92` / `ddp-scrapers-ca:55`, scrapers `3e1b6a20`, core `d8719e90`** (PM note `795fb8d1`; not a production read, your host cannot read ECS). No Montana change in that image is needed for this step (the flag only lets the post-archive hook accept the state).

## Montana facts (Mac replica and notes, read-only)
* 2027 holds 3,116 bills: **133 numbered bills** and 2,983 "LC" draft requests; 0 vote events (the session opens **2027-01-04**, pre-filing; scrapers main end date 2027-05-03, OPEN-1266; the broker's 2027 row ends 2027-04-30, unsourced: your readiness read `b2e5562b`). The broker has the 2027 session row (created 12-01).
* LegBot's walk would list the 133 numbered bills (and the 3 joint resolutions counted among them) and none of the draft requests (CAMS code read; not run). Ramon decides whether draft requests should ever get LegBot work; this note does not assume it.
* The whole-session scrape `mt-a55f6209ed5f` (12-08) verified on the replica: sponsors 0 of 133 unresolved.

## The gate (all must hold before a go)
* **Ramon's own 30-bill LegBot sample for Montana, run and read: NOT DONE.** No log folder exists and no ticket comment holds a PASS. What exists: a script and README written 12-08 and never run; a partial hand read on the shared test LegBot on 11-28 (caveat: invented background on a tiny draft), which OPEN-670 itself says does not close the line. I will post the verdict on OPEN-670 when it is run; it is not yours to check.
* **Ramon's own go note naming Montana**, with his words and the date he wants it.
* **Read-only gates you can check (item 2 above):** your host commit and `mt` values; dispatch list; api-v3 session list; broker 2027 row.
* No ddp-sync job in the last 10 to 12 minutes; no Montana run in flight; not across Sunday 02:00 UTC (the weekly Montana scrape, next 12-13) or a nightly state's start.

## The exact step (when a go exists)
`rollout-manifest.sh`: pull the named merge commit, trial, report the lines, apply only if exactly: `mt` `enrollment.legbot_replica: false -> true`. No restart, no scrape, no archive, no people refresh.

## Stop rules
Any other line, key, state or count in the trial; a validator error; a drift check that is not OK; the host not at the commit the go names. Stop and report; do not roll back on your own.

## Rollback
Flip the same line back to `false` the same way (one line, one more rollout). Nothing is written to Montana's data by the flag itself; any LegBot artifacts written afterwards stay stored.

## Not authorized
Any other state, `all`, a scrape, an archive, a people refresh, a restart, a release or image, `replica_routing`, the broker's state list, `status: live`, a scorecard backfill, LegBot runs for 2026 or for draft requests. This note is not a go for anything.

## What I check on the Mac side afterwards
The `mt` line and the counts at the commit you name (1 line changed, validator OK); the Montana session and bill counts on the replica unchanged; that no other state's flag moved; then, at the next Montana scrape, that LegBot artifacts exist only for numbered 2027 bills and none for draft requests, and a `reply-verified` note.

Tickets: OPEN-670, OPEN-146. No secrets in this note.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
