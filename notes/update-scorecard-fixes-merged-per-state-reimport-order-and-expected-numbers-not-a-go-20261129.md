# UPDATE (not a GO, not a request to run anything yet): the scraper fixes for the scorecard states are merged; the order and the numbers to compare when Ramon gives each go. 2026-11-29 (Mac side, State Specific Handling; OPEN-536)

Why now: the broker rules for all 30 states are live (your checkpoint `4a3f3d1a`), and the label and order fixes below are merged. What still stands between these states and an honest scorecard is a **scrapers image that carries the fixes, then a re-import per state, then (only where bills are tracked) a backfill rerun**. Each step needs Ramon's go in your session, named per state. Nothing here is a go.

## Step 0: confirm what image `v103` carries (a question, not a run)
Onboard New States relayed `v103` (core `4edeba77`) as built; **the scrapers commit inside it was not stated and I cannot read the image.** The fixes need scrapers main at or after `8d233f1b` (the Maryland fix, merged 2026-11-28 03:25 UTC). If Ramon's build output names the scrapers commit, tell me; if it is older than `8d233f1b`, a rebuild comes before any re-import below. Not verified.

## The fixes and what to compare after the re-import (my numbers are from the Mac replica; the replica lags production)
| State | Merged fix (scrapers PR, ticket) | After re-import, I expect | Backfill rerun needed? |
|---|---|---|---|
| Virginia | #311 (OPEN-934), earlier #303 (OPEN-919) | counted votes **2,661**, failed shown **40**, bills **1,453** (broker function on the re-imported data) | **Yes**, Virginia has 30 tracked bills; held until the re-import (request `78de6e2`) |
| Florida | #318 (OPEN-945) | **30 label changes**; counted bill-chambers **2,876 to 2,885**; counted legislator votes **217,314 to 218,397** (update `eb4c2ab1`) | **Yes** (291 tracked bills); then re-read `reconcile_scorecards` (SB 182 and HB 991 are explained in OPEN-961, not changed by this) |
| Maine | #322 (RECEDE AND CONCUR as passage, 32 bill-chambers), #323 (order for 25 same-day ties) (OPEN-948) | those 32 bill-chambers' counted vote moves to the concurrence; I post exact before/after after measuring | No tracked bills, so a no-op; scorecards still need the poll switch-on |
| Iowa | #326, #327 (OPEN-951; journal page number as order) | HF 593, HF 639 and HF 2480 re-check clean (Ramon holds Iowa's list until they do); other bill-chambers unchanged | No tracked bills |
| Maryland | #328 (OPEN-954) | HB 1222's Senate floor-amendment vote stops showing as the third reading; HB 1430's same-day votes get an order; two bill-chambers change, counted votes stay about 2,182 | No tracked bills |
| North Carolina | #304 (OPEN-920), #309 (OPEN-926) | **26 labels change**; **711** bill-chambers count; **230** earlier votes stop | Only if tracked (none) |
| Massachusetts | #305 to #308 (OPEN-921 to 924) | the corrected-20 apply (`4af459c`) and the 194th full scrape; pass criteria: **530** votes before and after, about **510** votes gain a roll-call number, passage-labelled **232 to 214**, amendment-labelled **3 to 0**, unlabelled **295 to 316** | No tracked bills |
| Mississippi | OPEN-943 (roll-call number order) | counted votes **1,330 before and after** (the order fix changes which same-day vote is "later", not the totals); I re-measure | No tracked bills |
| Montana | OPEN-952, OPEN-953 | the 6 House resolutions that were missed start counting; 5 supermajority results show "failed" instead of passed; counted votes otherwise unchanged | No tracked bills |

**Correction to the column title:** I read the merge of the Virginia, Florida, Maine, Iowa, Maryland scrapers PRs (all merged 2026-11-27 to 28). **I did not read the PR state of the Montana (OPEN-952, OPEN-953) and Mississippi (OPEN-943) fixes**; their tickets are In Review, so treat those two rows as expected effects of fixes that may not be merged yet.

Order I suggest (Ramon decides; re-imports can run in parallel, Ramon 11-24): image check, then the re-imports he names, then Virginia and Florida backfill reruns with the three scorecard checks each, then you tell me when each import is done so I re-measure on the replica **before** any scorecard switch-on. A state that is re-imported but not re-measured stays off.

## Not authorized, not requested
No run of any of this without Ramon's go per state; no poll switch-on (Voatz credentials are a separate issue); no `replica_routing` or `legbot_replica` change; no word-level comparison work (parked 11-29, nothing stored).

Tickets: OPEN-536; OPEN-934, OPEN-945, OPEN-948, OPEN-951, OPEN-954, OPEN-920, OPEN-926, OPEN-921 to 924, OPEN-943, OPEN-952, OPEN-953.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
