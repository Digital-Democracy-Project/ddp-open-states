# REQUEST (READ ONLY, NOT A GO): Montana counted list AFTER the 2025 run, and Ramon's approval of the new counted number (OPEN-1772, OPEN-670)

Drafted 2026-12-21 about 01:25 UTC. The read is read-only: no go is needed for it. The APPROVAL is Ramon's and is asked of him by me through the PM; it is not a production step. There is NO separate scorecard rebuild step (see Part 3).

**Source of the command and its numbers: Broker Upgrades' note `montana-scorecard-sequence-broker-commands-for-votebot-upgrades-20261221.md` (Parts 0d, 4 and 5; from the code `report_counted_list.py` of ddp-broker-py `origin/main`). "(Broker Upgrades)" = from the code, Broker Upgrades to confirm.** Replay numbers are Ramon's accepted figures as relayed on OPEN-1772; my own Mac-copy measurements are marked.

## What I need from you (numbered)

1. **Only after** the Montana 2025 run on v231 is closed and read back (separate request, needs Ramon's go) AND the data service holds the new labels (the replica refreshes up to about 30 minutes behind): run `python manage.py report_counted_list --jurisdiction MT --session 2025` and post every line it prints.
2. Fill in the comparison table in Part 2 with your BEFORE (the baselines note) and AFTER lines, and post `reply-montana-counted-list-after-<date>` (NOT A GO).
3. Do not start anything else. In particular **do not run a scorecard rebuild**, a backfill or the nightly chain: none is needed (Part 3).

## What this does and why (plain words)

Ramon approved counting a lost second-reading vote as that chamber's passage vote (his /ask-me, 2026-12-20: "Yes, count them as that chamber's vote"). Once the 2025 run has stored the new labels, the broker's own counted-list report shows how many votes now count for Montana. This is the number Ramon is asked to approve: it replaces the approved 1,849 bill-chambers on 1,012 bills. The report reads the data service through the broker's own rule and writes nothing.

## The exact code and command (Broker Upgrades)

`python manage.py report_counted_list --jurisdiction MT --session 2025` (`--verbose` adds one line per counted vote: only if a number differs). Output lines: `Counted list: MT session 2025 (vote-event rule; read-only, nothing written)`; `Bills read: N (M with vote events); vote events read: V`; `Counted bill-chambers: X on Y bills`; `By chamber: lower A, upper B`; `Counted votes that failed: F`; `Same-day ties kept (counted votes beyond one per bill-chamber): T`. It refuses a place whose config is not on the vote-event basis (Montana's is: migration `common/0137`, BROKER-624).

Upstream code the number depends on: scrapers #701 (`d09f46fa`, change `6bbb146e`) in image v231 (ops-handoff `d9f7c923`: `ddp-scrapers:228` / `-db:155`, scrapers `89d64c2b`, core `92b0695e`), stored by the 2025 run.

## Gates

* The Montana 2025 run closed and read back, with passage-labelled events = previous + 130 (see the run note, Part 4).
* **Freshness:** the data service must already return the new labels. Check the order: first the production database counts (run note 0b: 2,246 passage-labelled expected), then this report. If the report still reads 1,849 while the database holds the new labels, the data service is behind: wait up to 30 minutes and read once more; if still 1,849, stop and report (do not restart anything).
* Read-only: any time; courtesy: not during 05:00 to 09:00 UTC; not while a broker deploy is under way.

## Part 2. Expected AFTER, and the comparison table

| Line | BEFORE (accepted; Mac replay) | Expected AFTER | Tolerance (stop outside) |
|---|---|---|---|
| Counted bill-chambers | 1,849 | **about 1,979** | 1,975 to 1,985 |
| on bills | 1,012 | **about 1,096** | 1,093 to 1,100 |
| By chamber | not split here | House +78, Senate +52 over BEFORE | each within +-3 |
| Counted votes that failed | 38 | **about 168** | 165 to 172 |
| Resolutions counted | 0 | 0 | 0 |
| Vote events read | about 9,235 | about 9,235 | not below BEFORE |

(Broker Upgrades for the tolerances; the per-chamber split is mine.)

**My Mac-copy cross-check (2026-12-21 01:00 UTC; SELECT only; the replica lags production by up to about 30 minutes):** the copy still holds the OLD labels (2,116 passage-labelled events, 3,893 empty; newest Montana vote write 12-18 19:31 UTC), my SQL replay of the broker rule reads 1,849 on 1,012 (matches BEFORE), and the candidate query (a lost whole-chamber "Do Pass/Concur/Adopt" vote on an HB or SB, the chamber's last such one, with no passage vote and no later passed second reading in that chamber) finds **130 events on 130 bills, House 78 and Senate 52**. Adding those 130 labels gives 1,849 + 130 = **1,979 bill-chambers**, exactly Ramon's figure; the 130 labels fall on 84 bills not counted before (the rest are the other chamber of a bill that already counted), giving 1,012 + 84 = 1,096 bills. The 168 failed figure is the broker's own count and is checked only by this report (my replay counts 33 + 130 = 163 by a different definition: ties and the vote's own result).

## Part 3. There is NO separate scorecard rebuild step (Broker Upgrades)

There is no per-state rebuild command. A scorecard rebuild is the nightly scorecard chain (`scorecard_update_chain`, observed starting about 05:00 UTC and taking about 3.7 hours), which builds scorecards for TRACKED places and bills only. Montana has, by the dev copy, 0 tracked bills, so it is not in the chain. So: nothing to run, no separate go, **do not start the chain by hand** and never run the whole `scheduled_tasks_create` on production. The broker does not publish a Montana scorecard while Montana has no tracked bills. If the baselines note shows tracked Montana bills above 0, STOP and tell me: this part then needs a different note.

## What Ramon approves (asked by me through the PM; not by you)

The new Montana 2025 counted number replaces the approved 1,849 bill-chambers on 1,012 bills: **about 1,979 on about 1,096 bills, of which about 168 are counted failed votes** (the lost second readings), resolutions not counted. Nothing is published to the public by this approval. I post `reply-verified-...` (NOT A GO) with the final numbers and ask him on the numbers you post, not on the figures above. If your AFTER is outside the tolerance, I do not ask him: I post what differs.

## Stop rules (post the numbers, no retry, no restore)

BEFORE (from the baselines note) differing from 1,849 / 1,012 / 38; AFTER outside any tolerance above; counted bill-chambers unchanged at 1,849 after the database holds the new labels and a 30-minute wait; a counted resolution; the command errors (`The data service could not be read for MT 2025: ...` or `The data service returned no bills`); Montana motions not 0 / 0 / 0 or another jurisdiction's three counts not equal to the baseline (nothing here writes them; if they moved, tell me).

## Rollback

The report writes nothing. If the AFTER is wrong, the fix is in the data: correct the scraper rule (a later image) and re-run the 2025 run by name; the label history is not stored, so the Montana run note's 2,116 / 3,893 counts and the 130-event candidate list are the record. No restore is proposed.

## Not authorized

A scorecard rebuild; starting the nightly chain; a backfill (real or dry) outside its own note; `--verbose` output posted with names; any other state or session; a refresh; a restart; changing Montana's configuration or rule rows; publishing anything to the website or Webflow; anything beyond the read.

## What I check on the Mac side afterwards

After production's run and the replica catches up: passage-labelled 2,246, empty 3,763, counted bill-chambers 1,979 on 1,096 by my SQL replay (House +78, Senate +52), twin read-back unchanged (23 / 24 / 7 / 7 / 16 / 17), 2027 unchanged, then `reply-verified-montana-counted-list-<date>` and Ramon's approval question through the PM.

## NOT VERIFIED

* Production's BEFORE and AFTER (all numbers above are Ramon's relayed figures or Mac-copy reads; the copy lags up to about 30 minutes).
* The 168 failed and the per-chamber split from the broker's own report (mine is a replay; the report is the authority).
* That production tracks no Montana bill (the key fact behind Part 3: Broker Upgrades could not read it).
* How soon the data service shows new labels after the run (the replica refresh).
* The 10,902 member-vote figure (I measured 10,355 yes/no member votes on the 130 events from 151 legislators on the Mac copy).

Tickets: OPEN-1772, OPEN-670; epic OPEN-536.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
