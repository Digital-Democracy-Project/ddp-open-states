# REQUEST (NOT A GO): Ohio, Part A: read-only look at the broker's stored Ohio counted votes (the "557 to 472" recount, only if anything is stored); Part B: what I check after the Sunday 2026-12-20 session 136 scrape (OPEN-992, BROKER-800, OPEN-1264). Written 2026-12-15 by the State Specific Handling session. Nothing in Part A's write step or Part B is a go; Part A's read-only step needs no go.

Marks: [read] seen in a public note, ticket or PR; [derived] my arithmetic or code reading; [unknown] not verified. Counts only.

## What I need from you (numbered)
1. **Part A step 1, read-only, any time (broker host):** report Ohio's stored bills, tracked bills, Motion rows, and the counted split (true / false / null), in the same line shape as your 12-14 reply: `OH bills N tracked N motions N eligible true N false N null N`. At 12-14 21:27 UTC it read all zeros [read]. **If motions is 0, there is nothing to recount: say so and stop; Part A ends there.**
2. **Part A step 2 HOLDS** (only if step 1 shows Ohio motions above 0): the recount is a production write that needs Ramon's own words naming Ohio and the counts. I do not ask for it now; Broker Upgrades writes that request through its own release route.
3. **Part B, nothing asked of prod beyond the already approved run:** the 12-20 run keeps the scope Ramon set at prod (`75fb42a8`). I ask only that your closing report carry the lines listed under "What your report needs" so my read-back can compare.

## Part A: the "557 to 472" recount (plain words)
* **The two numbers.** The old label set counted 557 votes on 412 bills; today's labels (re-scraped on v192, 12-13) count **472 on 338 bills** (House 266, Senate 206, 0 failed): 470 bill-chambers plus the constitutional-amendment joint resolution SJR 10 twice; 85 resolution adoptions drop out [read: my read-back `bf3e048`; BROKER-800, OPEN-992 comment 32440]. The labels are in the stored data now: my copy holds 477 passage-labelled vote events in session 136 (642 before the re-scrape) [read].
* **Where "557" lives.** On my copy of the data, under the old labels. **Production's broker held 0 Ohio Motion rows at 12-14** (your `34bb2aa4`, and again `f5537f93`: Ohio bills 0, tracked 0, motions 0) [read]. Under Ramon's 12-02 rule a bill is tracked only once a Voatz poll exists, and Ohio has no Voatz organization (BROKER-233) [read]. So **the recount is very likely moot: no stored Ohio vote exists to recount** [derived]. If Ohio motions ever appear, a recount comes first, before any scorecard is trusted.
* **Who owns it:** Broker Upgrades (ddp-broker-py). The tool is `backfill_eligible_for_scorecard` (a list-only trial mode writes nothing; the real run rewrites stored counted flags and is its own go). `validate_scorecards` and `reconcile_scorecards` are quality checks, not a gate (Ramon 12-07). Rulebook row 0169 is live (release `0de7ca3e`) [read].
* **Has Ramon approved "472 on 338"?** My records say: approved on the evening of 12-12 through the Project Manager session's relay ("Accept SJR 10", BROKER-770 comment 32498; Ohio resolutions "Bills plus constitutional amendments only", OPEN-992 comment 32436; read-back equal, 0 lost, 0 gained, comment 32440) [read]. **No public prod note records those words as Ramon's own at prod** [unknown]. Plain question for him, once: "Ohio's counted list is 472 votes on 338 bills (floor passage votes only; resolutions not counted, except one joint resolution that amends the constitution): approve?" A second open point does not change the count: HB 96's line-item overrides, reading A (not counted, conference reports carry it) or B (count the override); both give 472 (OPEN-992 comment 33540) [read].
* **Part A, if a recount is ever needed (outline for Broker Upgrades' request, not a go):**
  * Gates: the broker is the commit named in the request; rulebook row 0169 present; Ohio labels as in the stored data (477 passage events); nothing in flight; restore point "now".
  * Dry run first: the list-only trial; report the bill list and the counts; do not commit.
  * Expected after: 472 on 338 bills (House 266, Senate 206, failed 0); SJR 10 counted twice, no other resolution counted.
  * Stop: any total other than 472 on 338 (if it stays 557, the labels or the image are wrong), any failed counted vote, any other state's rows touched.
  * Words Ramon must say: "Yes, recount Ohio's counted votes to 472 on 338 bills, trial first (Recommended)". Not covered: any other state, scorecard publication, switch-on, LegBot, Voatz.
* **My Mac-side check afterwards:** counted split of Ohio Motion rows equals 472 on 338 (read through the broker's own rule on my copy), no other state changed.

## Part B: Sunday 2026-12-20 Ohio scrape, post-run checks
**What Ramon said at prod (`75fb42a8`, 12-14 17:54 UTC):** "Yes, one Ohio run on Sunday 12-20 from 12:00 UTC (Recommended)". Scope per that note: ONE `?sessions=136`, no `full`, no `skip_people_check`, no retry; LegBot stays OFF (manifest `legbot_replica` false); stop on any block, error or a task over 8 hours; ends 12-20 23:59 UTC [read]. Image v204 is the live image [read, `ce6ed134`]; Ohio is not incremental, so a plain run re-walks every bill [read, request `b524960a`].

**Baselines on my copy (2026-12-15, session 136) [read]:**
| item | baseline |
|---|---|
| bills / bill versions / documents | 2,711 / 5,062 / 4,778 |
| vote events | 1,236: committee-passage 497, passage 477, none 165, amendment + committee-passage 97 |
| person votes / unresolved voters | 49,243 / 0 |
| sponsorships / unresolved person sponsors | 22,065 / 0 |
| newest stored vote | 2026-12-08 21:42 UTC |
| action classes: became-law / executive-veto | 311 / 3 (passage + veto-override-passage on 2 actions) |
| newest stored action date | 2027-02-23, 6 actions dated after 12-15 (scheduled-dated entries, [unknown] kind; carry the same into the compare) |

**Read-back list (my copy; lags up to ~30 minutes; then `reply-verified-ohio-136-20261220`, NOT A GO):**
1. Counts at or above baseline: bills, versions, documents, vote events, person votes (a vote event can only be added, not lost). Any drop: flag at once.
2. New votes: events dated 12-09 to 12-16 (the 136th's last scheduled floor day is Wednesday 12-16 [read, Research Questions]). Expect new events and new person votes; their count is [unknown] until the run. Every new event has a non-null label set.
3. **Labels (OPEN-1629 #592, OPEN-1635 #597, both in v204):** concurrence, refusal to concur and the HB 96 line-item override carry no passage; resolution roll calls (HR, SR, HCR, SCR, and any HJR/SJR whose title does not start with "CA:") carry no passage; SJR 10 keeps it. Expect passage to stay 477 plus only genuine new bill passages; any new passage label on a resolution, concurrence or "refused to concur" motion is a label defect (file a ticket, no data change).
4. Unresolved voters and unresolved person sponsors: 0 and 0 expected. Stop line: above 0, name them; Stage 3's own limit is 4.7%.
5. **Stage 3** `quality_check.py --structural oh` with the data pointed at my copy: 5 of 5; unresolved attribution under 4.7%, versions with no stage under 5.5% (limits per the runbook). Re-run, because a pre-run result means nothing.
6. **Governor-action caveat:** bills presented to the Governor after about 12-10 are still inside their signing window and there is no sine die [read, Research Questions; Ohio's own deadlines [unknown]]. Count new `became-law` and `executive-veto` actions against 311 / 3, but **do not call any bill without a signature "unsigned"**; list how many passed-both-chambers bills have no governor action yet.
7. **OPEN-1264 (end dates):** the scraper's `end_date: 2026-12-31` is an upper bound, not a sine die [read]; this run changes no session date. Record the newest floor vote and newest action date as evidence for the journals re-read (12-17 to 12-31). If the legislature adjourns sine die earlier, a small scrapers PR then an image then a load changes the date; not part of this run. Do not store 2026-12-31 as "the real date" on the strength of this run.
8. Archive: documents archived equals versions with a link (my copy); no Ohio rows in any other session changed; whole-table totals changed only by Ohio rows.
9. LegBot: none expected (flag false). The hook's exact log line for a false flag is [unknown]; the check is that no Ohio LegBot run starts and Ohio's LegBot coverage stays 0 of 2,711 (the only `[missing]` in the readiness check at 12-14 [read]).

**What your report needs (so the compare is possible):** image line; run time; bills, vote events, person votes, unresolved voters, unresolved sponsors before and after; passage-labelled count before and after; errors; archive result and archived count; any refusal, 403 or 429 count.

## Not authorized by this note
Any recount, backfill, scorecard publication, other state, `full=true`, a retry, a second run, the 137th session load (no 137 row exists; the scrapers change that lists 137 inactive is merged but not in v204 [read, #639]), a timing entry (#352 held), the LegBot flag (#750 held), a manifest change, a restart, switch-on, Voatz.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
