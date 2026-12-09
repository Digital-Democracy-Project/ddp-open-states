# GO (Ramon's own approval, written by the Project Manager session): manifest rollout at `34cc455233c1e0d8306b5b0caae36dca791b9f69` that switches West Virginia AND Delaware to `live` (OPEN-1427, OPEN-1449). 2026-12-09

Written by the **Project Manager session** under Ramon's standing permission (2026-11-30) to write a go note on `notes/ops-handoff` for a step he approved himself. **One go, two states: West Virginia and Delaware, nothing else.** It answers two held requests whose rules apply **unchanged** except where this note says otherwise: West Virginia `cc6fb15` (`request-wv-manifest-rollout-switch-on-held-OPEN-1427-OPEN-990-NOT-A-GO-20261208.md`) and Delaware `40203b97` (`request-de-manifest-rollout-switch-on-held-OPEN-1449-OPEN-1023-NOT-A-GO-20261209.md`): their Part 0 reads, gates, stop rules, rollback and not-authorized lists.

## Ramon's own words (pop-ups in the PM session, 2026-12-09, /ask-me "West Virginia, Delaware go-live (Merge #652, #679, #678; rollout go)")
1. Merge: "Which should Review Tickets merge now, in that order?" His answer: **"All four: #652, #679, #678, #680 (Recommended)"**. Done: merged by Review Tickets, not deployed (below).
2. Rollout: "After the four merges, going live needs a 'rollout' go for the prod agent that names the exact main version and every changed line (the prod agent pulls that exact version, trial-runs it, then runs it). Do you want me to write that go note for West Virginia and Delaware from your answer here, or will you give it yourself in the prod session?" His answer: **"You write the go note for both states"**.
His earlier standing words that this relies on: the soak is waived (12-04; and for West Virginia again 12-09, note `bec6ea3`); the Arizona gate for #652 is met (12-09, OPEN-1250 comment 30126); West Virginia's and Delaware's counted-vote lists are approved; Delaware's Tier 2 waiver was accepted 12-09.

## What this go approves
The `rollout-manifest.sh` run, **once**, at **exactly ddp-open-states `main` = `34cc455233c1e0d8306b5b0caae36dca791b9f69`**, carrying exactly the lines named below. Part 1 (dry run) first; Part 2 (the real run) **only if the dry run shows exactly the named lines and nothing else, and the gates hold**; otherwise STOP and report (a stop is not a failure).

## The exact main commit and merges (Review Tickets, via /review-ticket, `--match-head-commit`)
`#652` (OPEN-1250) = `5dcd32286e1610c682a31067dfc0a718cabf1fd8`; `#679` (OPEN-1441) = `6fd3950ac43710da589021838a5270543faff738`; `#678` (OPEN-1427, West Virginia) = `596b023ff1b1a892f03c310810fe0e672f061ac7`; `#680` (OPEN-1449, Delaware) = `34cc455233c1e0d8306b5b0caae36dca791b9f69` (= main). Earlier today also merged (no manifest lines): #686 `52508585`, #689 `bcd42983`. Review Tickets' result at that commit: validator OK (52), drift check OK (52) with core main and ddp-sync main, manifest suites 617 passed 2 skipped.

## EVERY manifest line this rollout carries (against the host's `783cc6c0`: +54 / -35 in `jurisdictions.yaml`; whole repo 29 files +2,524 / -167)
The host's commit is **assumed to be `783cc6c0`** (the newest read): **confirm the real host sha in Part 0; if it moved, the lists below are shorter: stop on any line not named.**
1. **Florida `fl`, #664 (OPEN-1405): 4 lines:** `quality.accepted_unmatched_voters` (three names).
2. **Illinois `il`, #676 (OPEN-1421): 7 lines:** `votes.named_votes_source: legiscan` plus a 6-line header comment block. (Needs a LegiScan key on the collection task for a scrape: a separate step, NOT part of this go; no scrape is authorized.)
3. **#682: 5 lines** (the shared lookback margin default) and **#683: the West Virginia diff-cleaner pair** (`quality.diff_cleaner: clean_wv_text`, +1/-1). Those first four items = main's own 17 added / 1 removed over the host.
4. **#652 (OPEN-1250): 30 `scrape.load_on_fargate` flips false -> true on the scraping/live states + 3 header lines (33 added / 30 removed), so after it 50 / 31.** After the final tree **all 41 scraping/live states have `load_on_fargate: true`, the 11 probing ones false.**
5. **#679 (OPEN-1441): no manifest line** (the validator now refuses `scraping`/`live` with the flag false; `advance-jurisdiction` sets it).
6. **West Virginia `wv`, #678: 2 lines:** `status: scraping -> live`, `enrollment.replica_routing: false -> true`; **`legbot_replica` stays false** (LegBot waits for the 2027 session; STOP if the dry run shows it changing). (`diff_cleaner: clean_wv_text` already counted in 3.)
7. **Delaware `de`, #680: 2 lines:** `status: scraping -> live`, `enrollment.replica_routing: false -> true`; **`legbot_replica` stays false** (STOP if it changes); `de`'s `load_on_fargate` flip is part of 4.
Counts check: 50/31 after #652 and #679; +#678 = 52/33; +#680 = **54/35**. **If the dry run shows any other state, any other key, `replica_routing` on any state not named (WV, DE), `legbot_replica` changing anywhere, `archive.enabled` changing, or a count other than 54/35 against the host commit you confirm, STOP and report; do not run Part 2.**
The other merged code in the range (whole repo: scrapers/ddp-sync-side files, #686 pre-flight runner, #689 image logging) is **not executed by this rollout**: no image is built and nothing is restarted; say so if the script does anything with a file other than `jurisdictions.yaml`.

## Order of operations (the trap that bit the Delaware pass)
**The host validator at `783cc6c0` REFUSES the newer manifest (`il.votes.named_votes_source` unknown field).** So: (1) Part 0 reads; (2) **pull exactly `34cc455233c1e0d8306b5b0caae36dca791b9f69` first** (fast-forward only; check `git rev-parse` equals it), THEN run `rollout-manifest.sh --dry-run` (it validates with the incoming validator); (3) Part 1: paste the exact diff; (4) read it against the lines above; (5) Part 2 once.

## Gates (stop on any miss; say which)
G1 the host sha and the manifest md5 recorded; G2 nothing in flight (0 Fargate/ECS scrape tasks, no ddp-sync job in the last 10 to 12 minutes, locks); G3 not within 10 minutes of Sunday 02:00 UTC or any nightly start (WA 02:30, USA 03:00, PA 04:00) and not in the Sunday 02:00 to 04:30 window; G4 WV: scorecard rules 0155 live (prod 2aa142dd chain), counted list approved, core pin live, recompute committed 21:21Z (fa098842); DE: 0153 live, counted list approved, refresh committed; G5 restore marker (host commit, md5, "now").

## Part 2 (after a clean Part 1)
Real run once. Paste `revision: <old> -> <new>`, md5 before and after, the `wv` and `de` blocks read back, the manifest valid count. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload job: one log line; the 60-second reload also re-syncs state jobs from the manifest, code-read, not observed: say what you see: do not trigger anything). **No scrape, no people refresh, no archive.** Then stop and wait for `reply-verified-wv-de-manifest-rollout`.

## Rollback
Per the two requests: set the changed `status`/`replica_routing` lines back and roll the manifest out again, **dry run first, by a new request with its own go**; already-written data is not removed. A rollback of `load_on_fargate` is a separate go.

## NOT approved (each its own request and Ramon's own go)
Any other state (the held drafts #684 OK, #674 CA, #687 SC, #688 SD, #607 MN, #615 VT, #666 IN, #672 NJ, #675 CT, #663 NH, #685 MA, #606 KS, #640 are NOT merged and not part of this); `legbot_replica` for anyone; session rows; any scrape, archive, people refresh or load; ddp-sync timing entries (#351 WV, #353 DE) or ANY ddp-sync config change, restart or pull; broker, api-v3 or image restart, rebuild or deploy; a recompute; the Illinois LegiScan key. Voatz stays off.

Tickets: OPEN-1427, OPEN-1449, OPEN-1250, OPEN-1441, OPEN-990, OPEN-1023, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
