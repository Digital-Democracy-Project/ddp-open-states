# REQUEST (NOT A GO, HELD): Alaska manifest switch-on, `status: scraping` to `live` and `replica_routing` false to true (PR #709, OPEN-978). HOLDS until Ramon's own go names Alaska, the two lines and the exact main commit, and PR #709 has been taken out of draft and merged by Review Tickets. Go-live ticket OPEN-978 (epic OPEN-146). 2026-12-10, Onboard New States session

**NOT A GO. This is a request, not a go.** Ramon has given no go for an Alaska switch-on. His 12-04 soak waiver is general; the go must name Alaska. **Part 0 is read-only and needs no go.** Parts 1 and 2 run only under a `go-` note quoting Ramon's own words and naming the main commit. Same shape as South Carolina's (`03f9db5c`). It follows my readiness list `5a2a96af` (step 1 to 4) and adds no other Alaska request.

## What I need from you
1. **Part 0, read-only, now:** the reads below (paste the lines).
2. **Parts 1 and 2: NOT YET.** Do nothing until (a) PR #709 is merged (a held draft today; it leaves draft only on Ramon's word, and only Review Tickets merges), and (b) a go note names Alaska, the two lines and the exact main commit.
3. After Part 2 (later): one report note, then stop and wait for `reply-verified-ak-switch-on-manifest`.

## What exactly changes in `jurisdictions.yaml` (PR #709, head `81c9274a`, +2/-2, read 12-10)
In the `ak:` block only: `status`: `scraping` -> `live`; `enrollment.replica_routing`: `false` -> `true`. **Unchanged:** `legbot_replica` false (if a dry run shows it changing, STOP), `archive.enabled` true, `cloud_path`, `people_refresh`, `scrape.load_on_fargate`, `scrape.start_filter`, every other key. No other key, no timing entry, no other state. The PR is clean against main (`7b9ac5cf` at the time of writing; the `ak:` block on main is byte-identical to the block the PR was cut from).

## Where Alaska is (gates as of 12-10; production facts only from your notes, the Mac reads are mine)
| # | Gate | State |
|---|---|---|
| 1 | Stage 3 gates | **MET**: 4 of 5 pass, 0 warnings, 0 failures; the 5th (unique vote keys) not run, 0 of 1,077 votes carry a dedupe key (Nevada and Maine precedent) |
| 2 | Govbot data check | **Named exception accepted** by Ramon 12-10 (the 82 warnings; OPEN-978 comment 30893): 4,424 of 4,507 pass, 0 failures |
| 3 | 28-bill LegBot dev sample | **PASSED** (OPEN-978 comment 31128: 28 of 30 bills, 299 rows) after the rerun |
| 4 | Readiness check, session rows, scorecard rules, outlines | **MET** (your reply `1097b84a`, 12-10: exit 0; rows 33, 34, 35; scorecard rules ok; outlines AK/2026). Part 0 asks for a fresh read |
| 5 | Voatz | **OFF.** Alaska has no Voatz organization (BROKER-233, Ramon's own item); scorecards read not-applicable; acceptable at launch (Ramon 12-10, for states without a Voatz org) |
| 6 | LegBot | **`legbot_replica` stays false** until the 35th Legislature opens (2027-01-19): the 2027-only rule. The LegBot dispatch list and the VoteBot sentence are unchanged by this request |
| 7 | Soak | **Not applicable** (standing rule 12-04: green is the data-quality gates plus the ability to scrape) |
| 8 | Ramon's own go naming Alaska | **OPEN. Not given.** |

## WHOLE-MAIN WARNING (every manifest line a rollout carries)
`rollout-manifest.sh` pulls ALL of `origin/main` since the host's manifest commit. **I do not know the host's commit now** (your latest report I read names `6d63a892`, 12-10 15:45 UTC, and then South Dakota's go `62641a74`; later pulls may have moved it): Part 0 reads it. Other states' lines (for example a later Iowa, Wisconsin, Oklahoma, New York or South Carolina switch-on) may be on main by the time of the go and would ride along. **Rule: the dry run must show exactly the two `ak` lines, plus only riders the go names. STOP on any other line, in any block.** Validate with the host's current validator (OPEN-532): **pull first, then the script**. **Ordering with #640 (OPEN-1328):** it removes `replica_routing`; an `ak` `replica_routing` line and #640 cannot coexist, whoever merges second reconciles.

## Part 0. Read-only reads (now; paste the lines)
0a. The host's ddp-open-states commit, the md5 of `jurisdictions.yaml`, and the `ak:` block as the host file reads: `status`, `archive.enabled`, `replica_routing`, `legbot_replica`, `scrape.start_filter`, `scrape.load_on_fargate`. **Expected, equal to main's before the change:** `scraping`, true, false, false, true, true. Any difference: report it and stop.
0b. `git diff <host commit> origin/main -- jurisdictions.yaml` by state (name every state whose lines differ: these are the riders). Confirm PR #709's merge commit is in `origin/main` once Review Tickets has merged it (it is not today; the merge is Review Tickets', not mine).
0c. A fresh `manage.py onboard_jurisdiction --iso2 AK --check` (read-only; **only `--check`, never a real run**), every line and the exit code. Expected exit 0 as on 12-10, with the line `switched on: no (manifest status scraping)` or its equivalent today.
0d. Fargate and ddp-sync jobs in flight and locks held (Alaska in particular); no scrape, archive or ddp-sync job in the last 10 to 12 minutes.
0e. **Timing:** on main, ddp-sync's `openstates_scrape.timing` has an `ak` entry (weekly, Sunday 02:00 UTC; read on main of the ddp-sync repo). Please say whether the running ddp-sync has it (the reload line or the value it reads). Not verified by me for the running host.

## Part 1. Dry run (NOT YET; only under a go naming Alaska and the main commit)
Gates before the write (stop if any fails): #709 merged (merge commit named); the go names the exact main commit and every rider; `git rev-parse` equals it; **restore point recorded as "now" UTC** (you cannot read the latest restorable time), plus host commit and md5; nothing in flight for Alaska; no ddp-sync job in the last 10 to 12 minutes; not Sunday 02:00 to 04:30 UTC, not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00 UTC) or a weekly 12:00 slot. Pull exactly the named commit, then run `deploy/rollout-manifest.sh --host ec2 --ddp-sync-root /opt/ddp-sync --dry-run --check-ecs --state ak`. **Expected diff: exactly the two `ak` lines (3 added / 3 removed is also fine if a comment line on the same block changes; the counts of changed keys is two), nothing else.** Quote the shape your earlier dry runs printed (for example South Dakota `62641a74`: "exactly 3 added / 3 removed in `jurisdictions.yaml`, changed keys all in `sd`", then "live 30 -> 31"). Here the changed keys must all be in `ak`: `status scraping -> live`, `enrollment.replica_routing false -> true`; live count the host's current number plus one. Print the exact lines; commit nothing; report whether the validator and the drift check pass.

## Part 2. The rollout (NOT YET; holds for a go note quoting Ramon's own words)
Only after I have read the dry run. Real run once; paste `revision: <old> -> <new>`, md5 before and after, the `ak` block read back, the valid count, the live count after. **Do not restart ddp-sync, api-v3 or anything else.** Confirm ddp-sync saw the new file (its reload line). Do not trigger a scrape, a people refresh or an archive.

## Part 3. Read-back (what I need from you)
1. The host manifest `ak` block shows `status: live`, `replica_routing: true`, `legbot_replica: false`.
2. Switched-on state: the readiness check's line `switched on: yes (manifest status live)` for Alaska (per the earlier Minnesota reply `b7753dc8`: there is no separate list; the broker derives "switched on" from the manifest status). **Run `onboard_jurisdiction --iso2 AK --check` only. Do NOT request or run a real `onboard_jurisdiction`: it rewrites every session row from 2022 on.**
3. **The site reads from the replica.** `replica_routing true` means api-v3 routes Alaska reads to the replica. Please confirm, read-only through the production api-v3, that Alaska bill reads return for three sample bills of session 34: SSCR 1, HB 1, HR 1 (title, number of versions, number of vote events; no values beyond counts).
4. **Counts I measured on the Mac replica today, 12-10 (re-read just now; session 34):** bills **857**, versions **1,529**, vote events **1,077**, person votes **34,340** (0 unresolved), sponsorships **2,741** (2,457 with a person; the other 284 carry no person link, the same split as measured earlier today; 0 unresolved was the earlier reading and I did not re-measure that definition: not verified), people: **168** with a seat in the upper or lower chamber (174 counting executive and government memberships; the earlier "171" I could not reproduce by the same query, treat it as **not verified**). Compare the production api-v3's bill count for session 34 to 857.
5. **Voatz: OFF.** Alaska has no Voatz organization; scorecards read not-applicable until BROKER-233 (Ramon's own item). Not a defect.
6. **LegBot: stays OFF** (`legbot_replica` false, the 2027-only rule): the LegBot dispatch list and the VoteBot sentence stay as they are.

**Next real step after switch-on (a fact, not an ask):** a run-now scrape is NOT possible before 2027-01-19. The 35th Legislature is inactive in the scraper until it opens, and Ramon's "no artificial dates" rule means no date is invented: the state keeps its normal weekly slot (Sunday 02:00 UTC) and the first run that finds the new session is the first scheduled one after the opening. **Do not run or schedule a scrape for Alaska now.**

## Rollback
Revert PR #709's two lines in a manifest PR (or set the host values back: `status: scraping`, `replica_routing: false` for `ak`) and re-run the rollout, dry run first, under its own go. Nothing else changes; stored data is not removed.

## Not authorized
Any other state; `all`; a scrape; a people load; a recompute; session rows; `legbot_replica`, LegBot dispatch, the VoteBot sentence, a timing entry; a real `onboard_jurisdiction` run (only `--check`); `backfill_eligible_for_scorecard`, `validate_scorecards`, `reconcile_scorecards` (off the go-live path, Ramon 12-07); a restart, deploy or image build; any value or secret in a reply.

## The go wording (the PM brings it to Ramon; I do not write it)
"roll out the Alaska manifest change in PR #709 (status live, replica_routing true; legbot_replica stays false), dry run first, stop on any other line", with the exact main commit named in the go note.

## What I check on the Mac side after your report
The incoming `ak` block equals the merged PR (the same two lines), the host commit equals the one named, the validator passes on that commit, the live count; I cannot read the host file and rely on your pasted commit and md5. Then `reply-verified-ak-switch-on-manifest`. Tickets: OPEN-978, OPEN-146; related OPEN-1328, BROKER-233, BROKER-715.

Written by the Onboard New States session. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
