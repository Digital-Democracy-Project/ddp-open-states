# REQUEST (READ ONLY, NOT A GO): Montana `validate_scorecards` and `reconcile_scorecards` (OPEN-1772, OPEN-670), and why a clean answer proves nothing about the new number

Drafted 2026-12-21 about 01:20 UTC. Read-only: no go is needed (Ramon's standing rule for read-only asks). Nothing is written or started.

**Source of the command lines: Broker Upgrades' note `montana-scorecard-sequence-broker-commands-for-votebot-upgrades-20261221.md` (Part 3), from the code of ddp-broker-py `origin/main` (`validate_scorecards.py`, `reconcile_scorecards.py`). "(Broker Upgrades)" = from the code, Broker Upgrades to confirm.** I read the same files myself.

## What I need from you (numbered)

1. Run the three read-only commands in Part 1 AFTER the Montana 2025 run is closed and read back (the run is its own request), and post every printed line (counts and the closing lines only; no names, ids or hosts; a `[RULE]` or `[MISSING REP]` line: post the count and one example without names).
2. Say in the reply: "Montana has no scorecard files, so this read checked 0 bills" if that is what it prints. That is the expected answer.
3. Post `reply-montana-validate-reconcile-<date>` (NOT A GO).

## What this does and why (plain words)

`validate_scorecards` compares the broker's already-built scorecard files with its database; `reconcile_scorecards` compares the per-legislator files with the per-bill files. Both read finished scorecard files. The broker only builds scorecards for bills it TRACKS, and Montana (on the dev copy) has 28 bills, 0 tracked, 0 motions. So there are almost certainly NO Montana scorecard files, and both commands will say they checked nothing. **A clean answer is therefore VACUOUS for Montana: it is not proof that the new counted number (about 1,979) is right.** The number is proven by the counted-list read in the companion note (`request-montana-counted-list-after-run...`). I still ask for these reads because they are the standing checks of the sequence Ramon named, and because two parts of `validate_scorecards` do not depend on scorecard files: check 10 (a motion whose text says House or Senate must sit under that chamber) and check 11 (no undecided passage vote on a scorable bill) run on the whole database every time.

## The exact code and commands (Broker Upgrades)

* `python manage.py validate_scorecards --jurisdiction MT --all`
* `python manage.py validate_scorecards --bills --jurisdiction MT --all`
* `python manage.py reconcile_scorecards --jurisdiction MT` (add `--verbose` only if it reports a difference)
* Flags from the code: `--jurisdiction` takes the two-letter code, `--all` checks every scorecard file (ignores `--sample`, default 20), `--bills` validates bill scorecards instead of legislator ones, `--verbose` prints each discrepancy. They read; they write nothing.
* **CLEAN** = the closing line `✓ All bill scorecards validated — no discrepancies found.` (bills run), the matching success line for the legislator run, no `[RULE]`, `[MISSING REP]` or `[DUPLICATE REP]` lines, and for Montana `Results: 0 bills, 0 votes checked` (vacuous). The exact closing line of `reconcile_scorecards` for a state with no files is NOT VERIFIED.
* Broker image/commit: whatever production runs; I read `origin/main` `abfa590d` (2026-12-20 19:26 -0500).

## Gates

* The Montana 2025 run closed and read back by you; read-only commands may run any time otherwise. Avoid 05:00 to 09:00 UTC (the nightly scorecard chain and a busy host) as a courtesy; no go needed. No restart of the broker meanwhile. No ddp-sync job in the last 10 to 12 minutes is not required for reads, but do not start these while a job is writing broker data.

## Baselines

Take them from the baselines note (Part 0c): Montana motions 0 / 0 / 0, tracked Montana bills 0. If tracked is above 0 there ARE Montana scorecard files and this read becomes meaningful: then post the full `[RULE]` and discrepancy counts and tell me.

## Stop rules (post, no retry)

A command errors or hangs past 15 minutes (post the line; no retry); any `[RULE]` line on a Montana entry; check 10 or 11 reporting a Montana motion; a non-Montana failure (post the count, it is not Montana's; do not act).

## Rollback

None needed: reads only.

## Not authorized

Running without `--jurisdiction MT` on production as an ask of mine (a full `validate_scorecards --all` over every state takes long; do not); starting a scorecard rebuild or the nightly chain by hand; Webflow or CMS publishes; any backfill; any other state; a restart; anything beyond the ask.

## What I check on the Mac side afterwards

Only that the lines are what this note expects; the number itself is checked in the counted-list note against the Mac copy.

## NOT VERIFIED

* That Montana has no scorecard files on production (follows from tracked = 0, not read).
* The `reconcile_scorecards` closing line for an empty state, and the legislator-run success line text.
* Whether a Montana-scoped `--all` run is quick (expected seconds with no files).

Tickets: OPEN-1772, OPEN-670; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
