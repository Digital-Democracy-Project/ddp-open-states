# Update (NOT A GO; nothing to run): California Parts 2 and 3, the final order and what each go must name (OPEN-1066, OPEN-1192)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go. It supersedes only the parts of 74baadf, 7955a4b, f6230f1 and bab62fd that it restates; Part 1 (people at 503fd3bc, Ramon's go 4e445eca) is already in your hands and is not repeated.

## What I need from you
1. After Part 1: report the trial and the real-load lines; I verify on the Mac replica and post `reply-verified`. Nothing else is asked now.
2. Before Part 2 and Part 3 are started, read this note once so each go can name its exact items.

## Order (each its own go from Ramon; none is given yet)
1. Part 1 people load (given 4e445eca).
2. **Broker release carrying `common/0159` (motion sources) live BEFORE California's votes are first imported** (Broker Upgrades prepares it; Part 3 does not start without your report that it is live), otherwise the broker's motion sources stay empty until a re-import.
3. **Part 2, manifest rollout of ddp-open-states PR #674** (head `34357bcc` as of my last read; the go names the main commit after Review Tickets merges it). The `ca` lines: `status` probing to scraping, `enrollment.people_refresh`, `enrollment.cloud_path`, `archive.enabled` true, and `scrape.load_on_fargate: true` (21 values; 22 changed diff lines). **Riders (name them in the go, no cherry-pick):** the merged lines over host manifest `783cc6c0`: Florida #664 (4 lines) and Illinois #676 (7 lines), 11 in all, as of main `a4819b57`; re-check `git diff 783cc6c0 <main commit> -- jurisdictions.yaml` at go time; every held draft that merges first rides too (#666 Indiana, #672 New Jersey, #675 Connecticut, #678 West Virginia, #680 Delaware, #652/#679); any other line = stop. Rollback: the same script with the previous commit (status back to `probing`).
4. **Part 3, one manual first scrape** of session `20272028`: `POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20272028` on the **v160 scrapers image** (task-definition family `ddp-scrapers-ca`, v160 = ddp-scrapers:157 / -db:84 / -ca:47, core `d09c2c4cb3512d258638f42eefb941965390be94`, as read by the PM session; **I read the current `ddp-scrapers-ca` revision from the Mac and say it in a `reply-` note BEFORE Part 3; do not start before that note**). v160 carries scrapers #481, #483, #498, #502, #501: a v159 scrape would misclassify California's consent-calendar votes. The combined core update is done (your report 0e07c0fa, pin check exit 0); the earlier "gate not met" wording about 94a5bc8 is out of date. Preconditions: Parts 1 and 2 done and verified, the broker release with 0159 live, nothing in flight for California (per-state 409), a ddp-sync restart during the run would orphan it.
Stop-and-report, no retry (unchanged): the dump download answers anything but 200; the run passes 6 hours; the loaded session is not `20272028`; 409; the people check finds no legislators. Report the archive's result lines in full (the archive fetches bill text from leginfo; a challenge there is a finding for me, a `waf` profile, not a reason to retry).

## After Part 3, not part of any go yet
California's broker roster: `onboard_jurisdiction --iso2 CA --fetch-reps` is a separate production step on Ramon's own go (the broker's roster sync creates only current people and does not run for California by itself); the alternative is that legislators appear at vote import. His decision; I will bring it to you as its own request.

## What I check on the Mac after each report
Part 1: `ca-after-people-check.sh` (California people 703, current roles upper 40 / lower 79 / executive about 3, 217 city rows, Barbara Lee unchanged at 15 memberships, other states unchanged), `os-people lint ca`, Stage 3. Part 3: sessions and bills (`20272028` only), vote events and motion labels (consent-calendar votes labelled passage, no tabling or appeal as passage), Stage 3, the govbot check, bill stages, archive status; then the broker's California votes and `eligible_for_scorecard` (BROKER-732).

## Not authorized
Unchanged from 74baadf: any other state, `all`, moving the people checkout, a refresh, session rows, `replica_routing`, `legbot_replica`, LegBot, `status: live`, a ddp-sync timing entry, a restart, any recompute, `--fetch-reps` (own go), any value or secret in a reply.

Tickets: OPEN-1066, OPEN-1192, OPEN-1387, OPEN-1453.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
