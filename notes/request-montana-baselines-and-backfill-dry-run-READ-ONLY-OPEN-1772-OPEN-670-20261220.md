# REQUEST (READ ONLY, NOT A GO): Montana broker baselines, the counted-list BEFORE read, and the `backfill_eligible_for_scorecard` DRY RUN (OPEN-1772, OPEN-670)

Drafted 2026-12-21 about 01:15 UTC. Everything here only reads: no go is needed (Ramon's standing rule for read-only asks). Nothing is written, nothing is started. The ONE write-capable item (a real backfill) is NOT asked here: it happens only if the dry run shows N above 0, and then it is a separate request and needs Ramon's own words.

**Source of every broker line below: Broker Upgrades' paste-ready note `montana-scorecard-sequence-broker-commands-for-votebot-upgrades-20261221.md` (Parts 0 and 2), written from the code of ddp-broker-py `origin/main` (`backfill_eligible_for_scorecard.py`, `report_counted_list.py`). Each such line is marked "(Broker Upgrades)" = from the code, Broker Upgrades to confirm.** The Mac-copy numbers are mine.

## What I need from you (numbered)

1. Run Part 0 (a to d) on production and post every line as printed (counts only, no ids, no hosts).
2. Run the Part 2 dry run and post its one line. If it reads `Would re-sync 0 bill(s):` say "backfill is a no-op, skipped" and stop there. If N is above 0, post the N and the bill identifiers and **do not run the real backfill**: ask Ramon through me.
3. Post `reply-montana-broker-baselines-<date>` (NOT A GO) with the lines.

## What this does and why (plain words)

The Montana sequence (OPEN-1772; Ramon accepted counting a lost second reading as that chamber's passage vote) has four steps. Before the 2025 re-read (separate request, `request-montana-2025-run-by-name-on-v231...`) we need the "before" picture on the broker, and we need to know whether the broker holds any stored Montana vote record that a backfill would re-judge. The broker only stores votes for bills it TRACKS. The dev copy says Montana has 28 bills, 0 tracked, 0 motions, so the backfill is almost certainly a no-op (as for Louisiana `5a5823c6` and Colorado `7c862405`); Part 0c reads whether that is also true on production. Montana's counted list is a READ of the data service through the broker's own rule, so `report_counted_list` gives the "before" number.

## The exact code

* Broker: ddp-broker-py `origin/main` (read 2026-12-20 19:26 -0500, `abfa590d`); run the commands in the broker's own `web` container as the runbook does. Montana's own config is migration `common/0137_montana_vote_event_eligibility` (BROKER-624, PR #864): basis `vote_event`, rule rows 0 on the dev copy (Broker Upgrades).
* The commands exist in the code: `apps/ddp-broker/scorecard/management/commands/backfill_eligible_for_scorecard.py` (flags `--gov-ids`, `--jurisdiction`, `--fresh-responses`, `--dry-run`; it works only on bills with `tracked=True`) and `apps/ddp-broker/ddpbroker/management/commands/report_counted_list.py` (flags `--jurisdiction`, `--session`, `--verbose`; writes nothing). I read both myself.

## Gates

* Read-only: no restore point is needed. Still: no deploy or restart of the broker during the reads; a read can run any time; no celery job writing at that moment is nicer but not required for reads.
* **Gate for a later real backfill (not asked here):** migration 0137 applied (Part 0a), image v231 live and the Montana 2025 run closed and read back, no celery, policy or LegBot run writing, no ddp-sync job in the last 10 to 12 minutes, not 05:00 to 09:00 UTC (the nightly scorecard chain runs about 05:00 to 08:45 UTC), not Sunday from 02:00 UTC, not at nightly state starts (IN 01:30, WA 02:30, USA 03:00, PA 04:00; ddp-sync `openstates_scrape.timing`). Ramon's own words naming Montana.

## Part 0. Baselines (production, read-only; (Broker Upgrades) unless marked)

a. `python manage.py showmigrations common` must END with `[X] 0137_montana_vote_event_eligibility`. If 0137 is not applied: stop and say so.
b. Montana's eligibility configs and rules: exactly 1 config, basis `vote_event`, and the number of rule rows on it (dev copy: 0). Any other count: stop and post it. (An ORM count of `JurisdictionEligibilityConfig` for jurisdiction `MT` and its rule rows; Broker Upgrades to confirm the model and field names if the prod agent cannot find them.)
c. Counts only: Montana `Motion` rows with `eligible_for_scorecard` True, False, NULL (expected 0 / 0 / 0; dev copy 0 / 0 / 0); the same three counts for ALL other jurisdictions together (the control; dev copy of unknown age 910 / 2,289 / 6, production differs: record it); Montana `Bill` rows total and with `tracked=True` (expected tracked 0; dev copy 28 bills, 0 tracked). Read-only ORM lines, from the models `Motion.eligible_for_scorecard`, `Bill.session.jurisdiction.iso2 == 'MT'`, `Bill.tracked` (Broker Upgrades to confirm).
d. The baseline counted list: `python manage.py report_counted_list --jurisdiction MT --session 2025` (writes nothing; reads the data service). Post every line it prints. Format from the code: `Counted list: MT session 2025 (vote-event rule; read-only, nothing written)`; `Bills read: N (M with vote events); vote events read: V`; `Counted bill-chambers: X on Y bills`; `By chamber: lower A, upper B`; `Counted votes that failed: F`; `Same-day ties kept (counted votes beyond one per bill-chamber): T`. **Expected BEFORE the 2025 run (Ramon's accepted numbers): counted bill-chambers 1,849 on 1,012 bills; failed counted votes 38.** `--verbose` adds a line per counted vote: only if a number differs.

**Mac-copy cross-check (mine, 2026-12-21 01:00 UTC; the replica lags production by up to about 30 minutes; SELECT only):** 2025 holds 4,495 bills, 9,235 vote events, 472,791 person votes, 2,116 passage-labelled events, 3,893 empty-labelled; my SQL replay of the broker rule on stored labels gives **1,849 bill-chambers on 1,012 bills** (matches), last vote failed 33 (the broker's 38 counts failed by the vote's own result and keeps ties, so the two differ by definition; use the broker's 38). Newest Montana 2025 write on the copy: 2026-12-18 19:31 UTC. It still holds the OLD labels, so the counted-list AFTER needs the v231 run first.

## Part 2. The backfill DRY RUN (read-only, calls nothing; Broker Upgrades)

`python manage.py backfill_eligible_for_scorecard --jurisdiction MT --fresh-responses --dry-run`

* `--jurisdiction` takes the two-letter code (`MT`); there is NO session flag; it works on tracked bills of the place; `--gov-ids` narrows to named bills; `--fresh-responses` bypasses cached reads; `--dry-run` calls the data service for nothing.
* It prints ONE line: `Would re-sync N bill(s): <gov ids>`. N equals the tracked Montana bill count from 0c. **Expected: `Would re-sync 0 bill(s): `.** (A real run with 0 tracked bills prints `No matching bills found; nothing to do.` and writes nothing.)
* **Dry run first, report the exact line, do not commit.** If N = 0: the backfill step is a no-op; skip the real run and say so. If N is above 0: the real run would be `backfill_eligible_for_scorecard --jurisdiction MT --fresh-responses` (add `--gov-ids <ids exactly as printed>`); it prints `Re-syncing N bill(s) via sync_bills_from_openstates... (cached reads bypassed)` then `Done. Re-synced N bill(s).` **That real run HOLDS UNTIL A GO NOTE quoting Ramon's own words naming Montana**, never while another job is writing, and is a separate request. Take the Part 0c counts and the list of bill ids first: the backfill keeps no stored old flag, so those counts are the restore point.

## Stop rules (post, no retry)

0137 not applied; Montana configs not exactly 1, or basis not `vote_event`; Montana motions not 0 / 0 / 0 (post them; that changes the plan); tracked Montana bills above 0 (post; no real backfill); the BEFORE counted list differs from 1,849 / 1,012 / 38 (post every line; do not run the 2025 run on my account, ask Ramon through me); the command errors (`The data service could not be read...` or `returned no bills`): post the line, no retry.

## Rollback

Nothing here writes, so nothing to roll back. (For a later real backfill: it recomputes the flag from the stored vote labels each time a bill is re-synced, so undoing a wrong result means fixing the labels in the data and re-running the same backfill; Broker Upgrades.)

## Not authorized

A real (non-dry-run) backfill; any other jurisdiction or "all"; `--gov-ids` for other states; a refresh or recompute; a scorecard rebuild or starting the nightly scorecard chain; the whole `scheduled_tasks_create`; the Montana 2025 run (own request, own go); a restart; anything beyond the reads listed.

## What I check on the Mac side afterwards

Your lines against my Mac-copy numbers (above); whether tracked Montana bills = 0 (then steps 2 and 4 of the sequence are no-ops and I say so on OPEN-1772); then I post the next read-only requests.

## NOT VERIFIED

* Whether production tracks any Montana bill, whether 0137 is applied there, and Montana's rule-row count at production (Broker Upgrades could not read them).
* The exact ORM spellings in Part 0b and 0c (Broker Upgrades to confirm).
* The 1,849 / 1,012 / 38 are Ramon's accepted figures as relayed (my SQL replay reproduces 1,849 / 1,012 on the Mac copy, not 38).
* Production counts differ from the Mac copy by up to the replica lag.

Tickets: OPEN-1772, OPEN-670; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
