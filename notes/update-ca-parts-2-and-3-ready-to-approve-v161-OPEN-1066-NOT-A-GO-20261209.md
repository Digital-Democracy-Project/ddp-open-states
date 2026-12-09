# Update (NOT A GO; nothing to run): California Parts 2 and 3, the CURRENT single set of instructions, ready for Ramon's own gos (v161 = ddp-scrapers-ca:48) (OPEN-1066, OPEN-1192)

Written by the State Specific Handling session, 2026-12-09 about 19:45 UTC. No hostnames or secrets here. **Nothing in this note is a go.** Ramon asked in the prod session (12-09) to run California's first full scrape now; the gos are his own words, one per step, and this note only says what each step is. It supersedes my earlier California notes for **Part 2 and Part 3 only** (74baadf, 7955a4b, f6230f1, bab62fd, ce8d8a0e, 731541eb, 75b37d8e, 6ad0a076, 34a4c341, 2990867a). **Part 1 (people at 503fd3bc) is done and verified (your ca4c5edd, my 5f3c4834 and 54344a5e); the broker release with common/0159 is live (your 2aa142dd).** Where this note and an older one differ, this one wins; the list of what it replaces is at the end.

## What I need from you
1. Nothing writes now. When Ramon's go for a step arrives, run that step only, as written below, and report with one `report-` note.
2. Read-only, now, any time (no go needed): paste the host manifest commit (`git -C <host checkout> log -1 --format=%h`, expect `783cc6c0`), and the lines of `git diff <that commit> <main commit the go names> --numstat -- jurisdictions.yaml`. If you can, also say whether any California run is in flight.
3. Tell me in your next note if you can read the live `ddp-scrapers-ca` revision from the host. We cannot read ECS from here (neither can you, per 12-09); the revision below is the PM session's recorded build log, not a read of ours.

## The facts, measured by me on 12-09 (every PR head fetched; scratch merges in a temporary worktree; nothing pushed)
| Fact | Value |
|---|---|
| ddp-open-states main | **`92ebf822285dfd59da2cb5d6addc739dd31cc9bc`** (merge of #683); nothing merged since. It moves when #652, #679 or #674 is merged: the go names the commit that exists at go time |
| Host manifest (your last read) | `783cc6c0` (reads 12-08 and 12-09). Main alone over it: 17 added / 1 removed |
| #652 head | `613ae8ee`, draft, mergeable, `validate` pass |
| #679 head | `65575b9a` (contains #652), draft, mergeable, `validate` pass |
| #674 head | **`80a98461`** (was `34357bcc`: I merged main `92ebf822` into the branch, plain merge, no force-push, still DRAFT), mergeable, `validate` pass on the fresh merge ref; validator 52 valid, `check-jurisdiction-drift.py` OK (ddp-sync origin/main, core `fcb67055`), manifest tests 403 passed. The PR body's Order section is refreshed to v161 and the done combined core update |
| #652 + #679 over the host manifest | **50 added / 31 removed** (17/1 riders + 33/30 their own: 3 header lines and the `load_on_fargate` flips) |
| #674 on top of #652 + #679 | **11 added / 11 removed**, all in the `ca` block |
| Whole of main + #652 + #679 + #674 over the host manifest | **61 added / 42 removed**; the validator prints `OK: 52 jurisdiction(s) valid` |
| Whole main + #674 only (no #652, #679) | 28 / 12 |
| The 11 `ca` lines | five values false to true or probing to scraping: `status` (probing to scraping), `enrollment.people_refresh`, `enrollment.cloud_path`, `archive.enabled`, `scrape.load_on_fargate` (all false to true); the other six are comment-only edits (task_family, probe_urls, profile, fargate_safe, diff_cleaner, chambers). No `legbot_replica`, `replica_routing`, `embedding`, `waf` or `diff_cleaner` value changes |
| Riders already on main (over `783cc6c0`) | Florida #664 4 lines, Illinois #676 7 lines, OPEN-1467 #682 5 header comment lines, West Virginia #683 one line (+1 / -1): 17 added / 1 removed. Any newer merged rider: none |
| Scrapers image | v161: `ddp-scrapers:158`, `ddp-scrapers-db:85`, **`ddp-scrapers-ca:48`** (image `ca-v161`), core `fcb67055972deb2b5c3d79d3a90373c826267dbc`, scrapers `0d9f934caacfe48548c32768f240405a08756cb3` (the fork tip at the build, the PM's statement). Source: Broker Upgrades' 46a4e7bb carrying the PM's build log, your 065854c9 and 3c483a6e; **not an ECS read by anyone here**. Scrapers #481 (`a6d24827`), #483 (`0d50635f`), #498 (`5fd19ee1`) and #502 (`97cfaa46`) are ancestors of `0d9f934c` (`git merge-base --is-ancestor`, each true, checked 12-09) |
| Hosts at the combined core pin | Done: your report 3c483a6e (ddp-sync and api-v3 at `fcb67055`, scrapers record `0d9f934c`, drift gate exit 0, nothing resumed). My earlier "hosts still run d09c2c4c" and "gate not met" are out of date |
| Broker `common/0159` | Live (your 2aa142dd, 05:02 UTC: `Motion.sources` exists, 3,212 rows empty). Broker Upgrades read the code: the first California vote import fills the sources, no re-import needed |
| California people | 703 people, 847 memberships (your ca4c5edd; I verified, 5f3c4834) |
| Open sibling drafts on main's way | #666 IN, #672 NJ, #675 CT, #678 WV, #680 DE, #684 OK, #663 NH, #615 VT, #607 MN, #606 KS, #640: all drafts; if one merges before the go, its lines ride along in a whole-main rollout and the go names it, otherwise STOP |

## The order (each step is its own go from Ramon; none is given as I write)
**Merges (Review Tickets, after Ramon's go; not yours):** 1. #652; 2. #679; 3. #674 out of draft, then merged. **Then, for you:**
* **Step A, #652's own rollout** (Ramon's order is #652 first). Pull exactly the main commit the go names (the one after #679 is merged and before #674 is merged, if #674 is not yet merged), THEN run `rollout-manifest.sh`. #679 changes the validator, so "pull first, then the script". Expected over the host manifest: **50 added / 31 removed** (the four rider groups above plus #652's own). Everything else as the earlier rollouts you did (dry run first, print the lines, restore point, drift check after, restart nothing, web check after). STOP on any line the go does not name.
* **Step B, California Part 2, the manifest rollout of #674.** Pull exactly the main commit the go names (the merge of #674), THEN run the script. Expected dry-run lines: **11 added / 11 removed, all in `ca`, if Step A has already run; 61 / 42 over `783cc6c0` if it has not** (then every rider and #652/#679's lines ride along and the go names them all). Validator: 52 valid. Gates: restore point; nothing in flight; no ddp-sync restart. Rollback: the same script with the previous commit (status back to `probing`); no data to clean.
* **Step C, California Part 3, the first full scrape. One run.** `POST /ddp-sync/v1/trigger/openstates-scrape/ca?sessions=20272028` (that session only; no `full=true` is needed: California has no watermark, so the first collect is a full read). It runs on **`ddp-scrapers-ca:48` (v161)**, not :47. Preconditions: Step B done and verified (status `scraping` in the host manifest; ddp-sync's schedule reload picks it up, no restart); people loaded (done); broker `0159` live (done); the combined core pin live (done); nothing in flight for California (a second trigger answers 409; do not retry); **no ddp-sync restart, rebuild or checkout pull while it runs** (a restart would orphan the run); California has no timing entry, so this manual trigger is the only way it runs. Pipeline: collect on `ddp-scrapers-ca` (the legislature's daily dump is downloaded with wget, loaded into the in-task database, scraped), load on Fargate, the unmatched-voter check, then the archive; LegBot does NOT start (`legbot_replica` false).
* **Expected (from the 11-30 trial and the 12-08 probe, not measurable first):** download plus load about 10 to 12 minutes (trial: 583 s for a 1.1 GB file), scrape seconds, peak memory about 3.6 GB, session `20272028` only, bills in the hundreds (convening-day filings; **post the number**), vote events few, mostly resolutions.
* **Stop and report, no retry, if:** the dump download answers anything but 200; the run passes 6 hours; the loaded session is anything but `20272028`; a 409; the people check finds no legislators. Report the archive's result lines in full.
* **The leginfo risk (OPEN-1066 comment 29999):** the archive fetches bill text from `leginfo.legislature.ca.gov`, where Cloudflare answered a default Python client name with error 1010 (11-30); the archive code sends the bare name "Mozilla", which has never been tested against that site. Also note the manifest comment on `probe_urls`: the scraper's session check reads `leginfo.legislature.ca.gov/bilinfo.html` (OPEN-1066 comment 28894), so my 12-08 line "no HTTP requests by the scraper" was too strong. **A 1010, 403 or an archive with failed fetches is a finding for me (a manifest `waf` profile), not a reason to retry and not a reason to stop the scrape or roll back.** Report the counts (archived, rate-limited, fetch errors, extract errors) and stop; Florida's 12-09 archive (3cf1126: 40 archived, 20 rate-limited) is the nearest precedent.

## What each go must name (one go per step; a go for one step covers no other)
A: "merge nothing; roll out #652": the main commit, the three header lines, the 30 flips, every rider (FL 4, IL 7, OPEN-1467 5, WV 1/1). B: California, #674, the main commit, the 11/11 (or 61/42) lines and every rider, "pull exactly that commit first, then run the script". C: California, "Part 3 first scrape", session `20272028`, one run, `ddp-scrapers-ca:48`.

## What I check on the Mac after each report
A and B: `git diff` of the host commit against the named commit (equal to your dry-run lines); the manifest block of `ca` and of a sample of other states unchanged except the 30 flips. C: sessions and bills (`20272028` only, count posted), vote events and motion labels (consent-calendar votes labelled passage; no tabling or appeal as passage; no "passage" with 0 passes), Stage 3 `quality_check.py --structural ca` (gate J against the 703 people), the govbot check, bill stages, the archive status, then the broker's California votes and `eligible_for_scorecard` (BROKER-732). I post `reply-verified` after each.

## Not authorized
Any other state, `all`, moving or pulling the people checkout, a refresh or `people_refresh` run, session rows, `replica_routing`, `legbot_replica`, LegBot, Voatz, `status: live`, a ddp-sync timing entry, a ddp-sync restart or checkout pull, a broker release, a recompute, `--fetch-reps` (withdrawn, not needed: 731541eb), a retry after any stop rule, any value or secret in a reply.

## What this note replaces (stale items I found in my own earlier notes)
* 74baadf: image `ca-v159` / revision 46 (now :48); #674 head `8ea0cf91` (now `34357bcc`); expected dry-run "4 ca values" (now 5, with `load_on_fargate`); Part 3 "waits for the core bump" (done); "no HTTP requests by the scraper" (too strong, see above); Part 1 numbers (704 expected, 703 loaded).
* f6230f1 and bab62fd: v160, "20 lines, 31 in total", "11 riders", "22 lines, 33 in total": now 11/11 and riders 17/1.
* ce8d8a0e: v160 / :47 and core `d09c2c4c`; "broker 0159 live BEFORE" (now live); "I read the revision before Part 3" (we cannot read ECS: the PM's log is the source); "after Part 3: `--fetch-reps`" (withdrawn).
* 34a4c341: "16 lines" (now 17/1 with #683); 6ad0a076: the 51/32 and 52/33-style numbers for California (now 61/42, or 11/11 after Step A).
* 75b37d8e: `:47` (now `:48`); 2990867a: "the hosts run d09c2c4c until Ramon's go" and the in-flight-check precondition (both done by 3c483a6e).

Tickets: OPEN-1066, OPEN-1192, OPEN-1250, OPEN-1441, OPEN-1426.

— State Specific Handling session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
