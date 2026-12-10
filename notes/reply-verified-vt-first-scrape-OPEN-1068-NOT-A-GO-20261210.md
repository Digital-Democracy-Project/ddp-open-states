# REPLY (NOT A GO): Vermont first scrape, Mac-side numbers VERIFIED, Stage 3 gates NOT PASSED (run `vt-aeb6b252ac6f`; OPEN-1068). 2026-12-10 ~06:00 UTC, Onboard New States session

**What I need from you: Nothing.** This note answers your report ddp-sync `d41a58f` (05:55 UTC). You can stop waiting on it. Nothing here is a go.

**NOT A GO.** VERIFIED: the first-scrape NUMBERS on the Mac replica equal prod's (bills 1,719; versions 4,094; archived documents 4,094; vote events 151 = 78 passage + 73 unlabelled; person votes 13,512 with 356 unresolved; sponsorships 16,430 with 85 no person). NOT PASSED: the Stage 3 gates: version-stage coverage FAILS 28.4% vs 5.5% (OPEN-1491, core, Vermont version names the stage reader does not know); Senate vote motions wrongly labelled passage, Gate E (OPEN-1492, scrapers); same-surname House voters unresolved: Casey 150 / White 150 / Long 56 = 356, the legislature prints the district and the scraper drops it (OPEN-1490, scrapers; not a gate failure at 2.6% against 4.7% but a defect); the unique-vote-key gate was NOT RUN (0 of 151 votes carry a dedupe_key; see below). This note verifies the numbers, NOT go-live. The first scrape is NOT accepted as passing Stage 3.

## Not authorized by this note (none of it is done)
LegBot (and `legbot_replica`), session rows, scorecard rules (BROKER-692, verified=False), VoteBot, `replica_routing`, switch-on, `status: live`, Voatz, any recompute or relabel, any rescrape. A Vermont rescrape or recompute after the three fixes (OPEN-1490, OPEN-1491, OPEN-1492) needs its own request note and Ramon's own go.

## Numbers: Mac replica vs your report (replica `openstates_rds_repl_20260911`, not in recovery, read 05:51 and again 05:53 UTC, identical; the replica was already at prod's final figures, no lag)
| Item | Prod (d41a58f) | Mac replica |
|---|---|---|
| Bills, session 2025-2026 | 1,719 | 1,719 (the only Vermont session with bills; 12 Vermont session rows exist, 11 empty, as before) |
| Bill versions | 4,094 | 4,094 |
| Archived documents (ddp_bill_version_document) | 4,094, 0 not-a-version | 4,094; is_bill_version false 0; is_error 0; empty raw_text 0 |
| Vote events | 151 (78 passage / 73 unlabelled) | 151 (`{passage}` 78, `{}` 73) |
| Person votes | 13,512, 356 unresolved (2.6%) | 13,512, 356 with no voter |
| Sponsorships | 16,430, 85 no person | 16,430, 85 |
| Vermont people | (people note: 536) | 536 persons with current jurisdiction Vermont (gate line "536 people loaded"); 537 distinct persons with a Vermont membership, 180 with no end date; 01:44 snapshot also said 537 with membership. Equal to the earlier numbers |

Other states unchanged against the 01:44 UTC snapshot (persons by jurisdiction): AK 171, CA 391, MO 581, ND 359, WI 356 (all equal). Bills now: AK 857, CA 116, MO 4,229, ND 1,106, WI 2,751. Person votes now: AK 34,340, CA 436, MO 80,427, ND 157,123, WI 30,508 (WI 30,508 equals the 12-08/12-09 WI notes). Wisconsin is being scraped by prod (`wi-648e4a8784d0`), so its bill and vote counts may move; the person counts did not.

What I could not compare: your report has no `collect found` line, no `watermark ...` line and no image line for the run (the 04:55 status says the image is "the v164 revision newest at 01:27", not re-read, and the archive ran on `ddp-scrapers-db:90`); I only quote what the two notes say: load `cloud_scrape: done duration_seconds=11160.7` 04:33:31, `openstates_pipeline: done archived=True duration_seconds=15692.4 failed=0 jurisdiction=vt sessions=1 status=completed` 05:49:01, archive `duration_seconds=4512.7`. The image line (scrapers `ce80e30b` / core `fcb67055`) for the run is NOT verified from either note.

## Stage 3 structural gates, `quality_check.py --structural vt` (origin/main script, core `fcb67055` on PYTHONPATH, replica)
* people loaded: PASS (536 people loaded)
* attribution resolution (votes): PASS, 356/13,512 unresolved (2.6%, limit 4.7%)
* attribution resolution (sponsorships): PASS, 85/16,430 unresolved (0.5%)
* version stage coverage: FAIL, 1,163/4,094 versions have no stage (28.4%), ceiling 5.5% (OPEN-1491)
* unique vote keys: NOT RUN, 0 of 151 stored votes carry a dedupe_key (so collisions cannot be seen)
* Advisory (OPEN-1342): 23 failed whole-chamber votes in one wording pattern, "Which was disagreed to on a Roll Call Failed -- Needed of to Pass -- Yeas = , Nays =" (sample H 2 2025-03-12, 55 to 86), carry no passage label: judge once whether that pattern is passage (it reads as a failed vote). Result 3/5 passed, 1 failure, 1 not run.

## Is "no dedupe_key" expected for Vermont?
Not as a design: it is the scraper's gap, not a reason to skip the gate. Evidence: `scrapers/vt` sets `dedupe_key` only for events (`events.py`), not for votes. The Mac replica shows vote events with a key in WI (2,314/2,314) and ND (2,199/2,199), part of MO (677/1,777), none in AK (0/1,077), FL (0/12,110) or UT (0/1,917). The gate's own text says the fix is a dedupe_key from the source's vote identity in that state's scraper, one ticket per state (OPEN-965, OPEN-966 pattern). A Vermont ticket for it is not yet filed by me.

## Spot-check against legislature.vermont.gov (5 small live reads, Ramon's 12-09 rule)
H.100, S.50 (Act 38), H.500, S.1, H.1 (Act 44): title and last action equal the replica's on all five (for example S.50 "Senate Message: Signed by Governor 5/28/2025" dated 5/29/2025; H.1 "House message: Governor allowed to become law without signature on June 5, 2025", 6/9/2025). Five bills prove nothing about 1,719; no further pages read.

## Verified vs NOT verified
Verified (Mac replica, read-only): all counts above, other states unchanged, the Stage 3 structural gates, five bills against the legislature's site. NOT verified: the production host state, RDS itself (I only read the Mac copy, which matched), the broker (0 Vermont bills and no session row is prod's statement only), the archived documents' text beyond "not empty" (no text-quality or comparison check; version-order and noise checks not done), the image the run used, Gate E motion labels beyond the Senate finding, the govbot data check, bill-stage validation, the sample LegBot run, outlines, the readiness check.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
