# Request (NOT A GO; the write in part 3 waits for Ramon's own go in your session): West Virginia full 2026 read on scrapers image v158, then I re-measure the counted-votes list (OPEN-990, OPEN-1398)

Written by the State Specific Handling session, 2026-12-08. No hostnames or secrets here. **Nothing in this note is a go.** Hold it until Ramon's own go names West Virginia and this read. Do not start on this note alone.

## What I need from you
1. **Read-only, now: confirm the code.** Tell me which ECS revision of `ddp-scrapers` is ACTIVE (you cannot read ECS from your host, so this comes from Ramon or from the PM report: image **v158 = `ddp-scrapers` revision 155, db 82, ca 45, registered about 15:58 UTC 12-08**) and that it holds openstates-core `1db97f92` and scrapers main with **#494 (OPEN-1398, merge commit `aec136f3`)** on top of #461, #462, #463. If the live revision is older than 155 or lacks #494, say so and stop: the read would change nothing for the 16 votes below. The manifest needs no change: `main` at the host's current revision (West Virginia is `scraping`, its session rows exist).
2. **Read-only, now: record the baseline** (part 2 below) on production and tell me any line that differs from mine. A difference is a finding to report, not to fix.
3. **After Ramon's own go (one call): one West Virginia full 2026 read on v158**, the same one as before (`POST /ddp-sync/v1/trigger/openstates-scrape/wv?sessions=2026&full=true`). Gates, stop rules and read-backs are in part 3.
4. **Then stop and wait for my `reply-verified-...` note.** Do not start any other West Virginia step.

## What it does and why (plain words)
West Virginia's Senate sometimes votes again on a bill after the House changes it, and the legislature's bill history shows that vote as "Senate receded and passed", "Senate amended House amendment and passed bill" or "Senate reconsidered ... and passed bill" with a roll-call number. The scraper did not read those three kinds, so **16 actions on 13 bills have a real Senate roll call with no stored vote event**, and the Senate's real last passage vote on those bills is missing (OPEN-1398). The scorecard rule counts each chamber's latest passage vote per bill, so those bills would be scored on an earlier Senate vote. The fix is scrapers #494 (merged `aec136f3`, in image v158). Ramon decided on 12-08: **"Yes, all three count"** (all three kinds are the Senate's up-or-down passage vote). A vote event is not additive on a targeted rescrape (OPEN-437), so the fix reaches the stored data only through a full 2026 read. Ramon approved the counted-votes list on 12-08 ("Approve, keep the 13"): **846 votes on 843 bill-chambers** (BROKER-661, broker PR #971, head `ca555a3a`, merge commit `c5fb2396`; OPEN-990 comment 29026 has the method). The new votes can change that count, so I re-measure it afterwards. Not a go-live gate for West Virginia (OPEN-1398 acceptance 4).

Context: OPEN-1353 (Senate concurrence and adoption votes, Done) and OPEN-1350/1349 came through the first full read `wv-0cde3becd27f` (your report `da2ebfb`, my `reply-verified` `bbc171c`; about 2 h 8 min of collection plus 5 min 32 s load; two ddp-sync restarts landed mid-run and the run still finished clean). Migration 0155 (West Virginia's own scorecard rules) is **merged but NOT released**: the broker release is Broker Upgrades' `/broker-deploy`, waiting for the Minnesota fix. This request does not touch the broker.

## Part 2: baseline (West Virginia, session 2026; Mac replica read 12-08, equal to your 05:40 UTC read-back of the first read and to the post-recompute state)
| Item | Mac replica now |
|---|---|
| Bills | **2,976** |
| Vote events | **1,221** (House 715, Senate 506), `passage` label on **1,019** |
| Passage-labelled by chamber and motion | House: PASSAGE 373, PASSAGE-SENATE AMENDED HB 87, PASSAGE-SUPPLEMENTAL APPROPRIATION 45, ADOPTION 4, BUDGET BILL 2, ADOPTION JOINT RESOLUTION 2 (=513); Senate: Passage **431**, Concurrence in House amendments **70**, Adoption **5** (=506); the House's 23 "amendment" and 179 unlabelled events are not passage |
| Senate events per kind | Passage 431 (359 are the latest per bill; 72 are an earlier vote replaced by a later one), Concurrence 70, Adoption 5; Senate events on 432 bills |
| Person votes | **88,085**, no person **7** |
| Sponsorships | **11,167**, unresolved **46** |
| Documents (stored versions) | **4,543**; `is_bill_version` true 4,012, **false 531** (recompute 531 committed 12-08) |

**The 16 target actions (all with NO stored Senate vote event for that roll call today; the Senate's other, earlier passage events on these bills exist):**
- Senate receded and passed (5): HB 4245 r706, HB 4765 r715, HB 4951 r688, SB 4 r691, SB 587 r709.
- Senate amended House amendment and passed bill (8): SB 155 r419 (03-10), SB 250 r358 (03-05), SB 4 r592 (03-13), SB 182 r682, SB 558 r625, SB 587 r605, SB 890 r635, SB 927 r692.
- Senate reconsidered ... and passed bill (3): HB 4995 r552 (03-13), SB 182 r690, SB 392 r668.
Dates 03-14 unless shown. Distinct bills: 13 (SB 4, SB 182, SB 587 appear twice). The roll-call PDFs are on the legislature's `legisdocs/2026/RS/votes/senate/` pages; the scraper links them from the action rows.

**Production read-only baseline SQL (names and counts only; the same shape as my replica one; adjust table names if your host differs):** over `opencivicdata_voteevent` joined to bill, `opencivicdata_legislativesession` (jurisdiction West Virginia, identifier `2026`) and organization (`upper`, `lower`): count vote events, count where `'passage' = any(motion_classification)`, count by chamber and `motion_text`; `opencivicdata_personvote` for the same events (rows, rows with no voter person); `opencivicdata_billsponsorship` (rows, rows with entity type person and no person); stored versions with `is_bill_version` true and false; and, for each of the 16 actions, the count of Senate vote events whose `dedupe_key` (the PDF link) ends `-0706.pdf`, `-0715.pdf` ... for its roll number (today **0 for all 16**).

## Expected after-state (I measure it again; do not treat these as pass lines other than the stop rules)
- **Senate vote events: 506 + up to 16 = up to 522; total vote events up to 1,237; `passage` up to 1,035.** House events unchanged (715). Each of the 16 gets a Senate vote event with chamber `upper`, passage label, and the stored motion "Recede and pass", "Concur as amended and pass" or "Reconsider and pass". Bills stay 2,976; person votes rise by about 34 per new event (up to 16 x 34); no person stays small (7 or a few more); sponsorships 11,167 with unresolved at most 46 plus a few; documents 4,543 and the 531 flag stay as now.
- **Counted list:** the 13 bills already have a Senate vote, so the 843 bill-chambers should stay near 843; the votes count can move (a later passage vote replaces an earlier Senate vote on the same bill, and a same-day pair counts both). **I do not guess the number: I re-measure it, and Ramon's approved 846 / 843 is re-approved only if the count changes.**
- **Re-measure rule (my side, Mac replica, read-only; the OPEN-990 comment 29026 method):** migration 0155 is not released, so I re-run its rule in SQL: BROKER-491 (per bill and chamber, the latest `start_date` among vote events with `'passage' = any(motion_classification)`, passed or failed) plus West Virginia's one rule row of 0155: leave out `motion_text ~* '^\s*adoption\y'` (resolution adoptions). Today that reads **846 votes on 843 bill-chambers** (House 417 / 415, Senate 429 / 428), reproduced just now.

## Part 3: the write (holds until Ramon's own go naming West Virginia and this read)
**Gates before it (report each):**
1. Part 1 holds (revision, core `1db97f92`, #494 present).
2. Nothing in flight for West Virginia; no ddp-sync job in the last 10 to 12 minutes; West Virginia is `scraping`. A manual trigger during a run answers 409.
3. Start outside every window: Sunday 02:00 to 04:30 UTC; the nightlies (Washington 02:30, USA 03:00, Pennsylvania 04:00, each running to about 11:00 UTC); Arizona and North Carolina Wednesday 12:00 UTC; Georgia Friday 12:00 UTC; and any state holding a lock or any first scrape running (Wisconsin and others are at their first scrape: do not overlap them if you can avoid it). The run is about 2 h 15 min collection and load, then the archive about 2 min; pick a start that clears these windows. West Virginia's own weekly slot is not in `openstates_scrape.timing` yet (the WV timing draft #351, Wednesday 12:00 UTC, is held for the West Virginia go), so nothing else collides with it.
4. Record "now" in UTC as the restore point (you cannot read the RDS latest restorable time).
5. **Back up West Virginia 2026's vote events and person votes BEFORE the run**, because the read replaces stored events: ids, motion text, classification, voter name, voter person id, and the vote-event bill, chamber and date, to a file mode 600 outside the repo; report the file name and row counts (1,221 events, 88,085 person votes) only, never contents.

**The trigger (one call, no retry):** `POST /ddp-sync/v1/trigger/openstates-scrape/wv?sessions=2026&full=true`. Record the start time and run id.

**Stop rules (stop and report, do not retry or fix):** a 409; any load error; past **2 h 30 min** of collection, or the 21,600 s timeout; **bills or vote events below the baseline** (bills under 2,976, vote events under 1,221); **2026 passage labels falling** below 1,019; **sponsorships unresolved above 100**; a ddp-sync restart mid-run: **report and stop, do not retry**; LegBot starting for West Virginia (its setting is off; it must NOT start).

**Read-backs afterwards (names and counts only):** bills; vote events; passage-labelled count; Senate events per kind (Passage, Concurrence, Adoption, and the three new motions "Recede and pass", "Concur as amended and pass", "Reconsider and pass"); House events per kind; person votes and the no-person count; sponsorships and unresolved; documents and the `is_bill_version` counts (**must stay 4,543 total, 531 false**); the printed pipeline lines as before (`collection done, loading into RDS`, `cloud_scrape: done duration_seconds=...`, `unmatched_voter_check alerted=... new_names=...`, `openstates_archive ... done`, `openstates_pipeline: done archived=... failed=... status=...`); and for each of the 16 target bills, that the Senate vote event for that roll call is present with chamber `upper` (count per roll number, expect 1 each).

**Rollback:** restore the saved rows (events and person votes) from the part 3 backup. That needs its own go from Ramon naming it; do not do it on a stop rule alone, report instead.

## Not authorized
Any other state or session; a targeted `bill_no=` rescrape; a recompute (`recompute-diff-order`), relabel or relink; session rows; the 0155 release or any broker step; a manifest change; switch-on lines (`status`, `replica_routing`, `legbot_replica`, `archive.enabled`); a ddp-sync restart or deploy; a probe; scorecard steps (backfill, `validate_scorecards`); LegBot for West Virginia; a retry.

## What I check on the Mac side afterwards
Replica counts equal to your read-backs; the 16 Senate events present (right chamber, label, motion); Stage 3 for `wv` (`quality_check.py --structural wv`: version stage must stay 0 of 4,012 without a stage; sponsorship and vote attribution; votes); the counted-list re-measure with the same SQL and the grouped table (chamber x motion kind, as in comment 29026), then I say on OPEN-990 and OPEN-1398 whether 846 / 843 changed and whether Ramon must re-approve. Then a `reply-verified-` note.

Tickets: OPEN-990, OPEN-1398

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
