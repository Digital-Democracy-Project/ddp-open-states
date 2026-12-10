# REQUEST (NOT A GO): New York manifest rollout, step 2 of 3: `probing` to `scraping`. HOLDS: no PR exists yet, and it needs a merged PR plus Ramon's own go naming the main commit and the counts. OPEN-1083 (epic OPEN-146, label pilot2-ny). 2026-12-10 ~02:00 UTC, Website Upgrades session

**NOT A GO. This is a request, not a go, and it holds.** Ramon's decision of 2026-12-10 (relayed by the PM session, BROKER-671 comment 30219: "approve the rule; fix the assembly votes and build a scraper fix, then run a full scrape with the fix") is context, not a go. Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session. Part 0 reads only. Same shape as Vermont's manifest note `1a7acf65` and Indiana's `5d3c6211` (current host facts from the prod agent's report `82c6a69d`).

## What I need from you
1. **Hold.** Do nothing from this note until (a) a ddp-open-states PR that moves `ny` to `scraping` is MERGED (**no such PR exists yet**, see below; merging is Review Tickets' job on Ramon's go, never mine) and (b) a `go-` note quotes Ramon's own words naming New York, this rollout, the **main commit** (the merge commit; I do not know it yet) and the counts.
2. **Part 0, read-only, now:** the host manifest commit and md5 of `jurisdictions.yaml` (expected after your report `82c6a69d`: **`6d63a89213698f351ab3a552eff5da6702e6070e`, md5 `709598a3333f6afa85cf7b0b4a7e5615`**), the host's `ny` block (expected all of `status: probing`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate`, `legbot_replica`, `replica_routing` false), and what is in flight.
3. **Only under that go:** pull exactly the named commit by hand, trial, read the diff, then the real run once. Report and wait for my `reply-verified-ny-manifest-rollout`.

## Order (New York's chain)
1. `request-ny-people-OPEN-1083-HOLDS-FOR-GO-20261210`. **2. This note.** 3. `request-ny-first-full-scrape-OPEN-1083-HOLDS-FOR-GO-20261210` (ddp-sync). Both 1 and 2 are done and read back before 3.

## Where the New York manifest stands (my reads, 12-10)
* **The entry exists as `probing`:** PR #543 (OPEN-1084), merged 2026-11-30; on `origin/main` (`6d63a892`) `jurisdictions.yaml` line 3114 `ny:`; `api_keys: ["NEW_YORK_API_KEY"]`, `waf.profile: none`, `fargate_safe: true`, `votes_scraper: false`, `start_filter: false`, `quality.diff_cleaner: none`, chambers Senate / Assembly, `scrape.timeout_s: 21600`, `scrape.probe_urls: [https://legislation.nysenate.gov]`.
* **No `probing -> scraping` PR exists.** `gh pr list --repo Digital-Democracy-Project/ddp-open-states --search 'New York OR NY OR OPEN-1083'`: only #543 (merged). The open drafts on main today are #690 D.C., #688 SD, #687 SC, #685 MA, #684 OK, #675 CT, #672 NJ, #666 IN, #663 NH, #640, #606 KS: none is New York. The ticket that tracks it is **OPEN-1083** (checklist item 2, "advance"); there is no separate ticket. **I did not build the PR** (instructed: note it instead). It is one command and trivial for the Onboard New States session to build as a HELD DRAFT: `advance-jurisdiction ny scraping`, then Part "Open decisions" below.
* **ddp-sync timing is separate:** SYNC-253 / ddp-sync #372 (`ny: weekly saturday 12:00 UTC`, held draft, its `test_sync_152` gate stays red until NY is `scraping`). **Not part of this rollout** (a `scraping` state with no timing entry is simply not scheduled, SYNC-223: the first scrape is manual).

## The five lines (measured by me 12-10: `advance-jurisdiction ny scraping` run against a scratch copy of `origin/main` `jurisdictions.yaml`, validator `OK: 52 jurisdiction(s) valid`; the real files untouched)
`status: probing` -> `scraping`; `scrape.load_on_fargate: false -> true`; `archive.enabled: false -> true`; `enrollment.people_refresh: false -> true`; `enrollment.cloud_path: false -> true`. **Unchanged on purpose:** `enrollment.replica_routing`, `legbot_replica`, `search_refresh`, `embedding`, `qa_sweep`, `api_smoke_test` (all false), `scrape.start_filter` (false), `waf`, `quality.diff_cleaner: none`. The script touches no comment line, so the PR's own diff is **5 added / 5 removed**; a hand-edited PR that also trims the header comment (as #666's did for Indiana, 9/9) would show more: the go names the counts of the merged PR.

## Counts (git diff --numstat on `jurisdictions.yaml`, added / removed; measured 12-10 against `origin/main` = `6d63a892`, the same file as your host: md5 equal)
| What | Counts |
|---|---|
| NY lines alone, merged on `6d63a892`, vs the **current host `6d63a892`** | **5 / 5** (only `ny`) |
| the same vs the OLD host `0e4caac6` (California not yet rolled out) | 16 / 16 (California's 11 / 11 rides along) |
| whole main `6d63a892` vs host `0e4caac6`, no state PR | 11 / 11 = California #674 only (your report `82c6a69d`; California is DONE on the host, so this row is history) |

* **Re-measure at go time:** the counts hold only if the named main commit is `6d63a892` plus the NY PR's merge. Every other open draft listed above that merges first adds its own lines (Indiana 9/9 or 5/5, NJ 5/5, CT 5/5, D.C., SD, SC, MA, OK, NH, KS, #640): **the go names the expected counts; any line it does not name = STOP and report.**
* **Validator:** pull first, then run what you run (the host's validator is the one with #679: `load_on_fargate: true` is required for `scraping` and present). Never a script that pulls `origin/main`.

## Open decisions for Ramon before the PR is built (recommendations, not decisions; see also the scrape note)
1. **`scrape.probe_urls` lists only `https://legislation.nysenate.gov`; the scraper also reads `https://nyassembly.gov` once per bill** (Assembly floor-vote page; `scrapers/ny/bills.py` `scrape_assembly_votes`, `_parse_bill_details`). Recommend: add `https://nyassembly.gov` to `probe_urls` in the same PR (it is the host the scrape depends on for every Assembly vote), only if Ramon accepts the host (OPEN-887 says probe_urls is the list of hosts the scraper reads). Not in `advance-jurisdiction`'s five lines; it would raise the PR's counts by 1 / 1 and the go must name it.
2. **`scrape.timeout_s: 21600` (6 h) and `fargate_max_wait_s: null` (shared 12 h ceiling)** against a likely longer first walk (arithmetic in the scrape note). Which of the two limits governs a cloud-path run is the prod agent's / PM's to say; if 6 h applies, a manifest PR would raise `ny.scrape.timeout_s` (and ddp-sync's own table may need it: ddp-sync's `SCRAPE_TIMEOUT_S` has no `ny` entry). Raising it changes the counts by 1 / 1.

## Part A. The rollout (only under the go)
**Gates:** the go names New York, the rollout and the main commit; nothing in flight and no ddp-sync job in the last 10 to 12 minutes; **not Sunday 02:00 to 04:30 UTC** (12-13), not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 UTC slot; **running scrapes of other states do not block a manifest pull** but your gate "nothing in flight" will hold it while any run (Vermont's `vt-aeb6b252ac6f`, California's `ca-cc77976ed5db`) is still running: say so rather than pushing past it. Record the host commit and md5 first (the restore point; "now" UTC).
1. `git fetch`, prove the named commit (`git cat-file -t`), `--ff-only` to exactly that commit, `git rev-parse HEAD` (paste). By hand, as in your reports `1492c1c8` and `82c6a69d`.
2. **Trial on the unpacked named version:** validator, drift check, structural diff vs the host. Exactly the lines the go names; **stop on any other line.**
3. Only if the trial matched: the real run once. Paste: host commit, md5 (checkout = api-v3's copy = inside the container), validator OK, drift OK, counts (expect live 30; scraping and probing change by one: scraping 14, probing 8 if nothing else moved).
4. **No restart** of ddp-sync or anything else, no scrape, no refresh, no archive. **Then read ddp-sync's 60-second reload** and say whether it registered any `ny` run (expected none: no `timing.ny`, SYNC-223).
* **Weekly people refresh:** with `people_refresh: true` NY joins the Sunday 10:00 UTC refresh; people are loaded by then (note 1); report any line it prints for NY.

## Rollback
Put the five `ny` values back (`status: probing`, the four flags false) in a new PR and roll that out under its own go. It does not undo people, an enabled archive or scraped data.

## Not authorized
Any other state (CT, IN, NJ, D.C., SD, ... are their own requests); the first scrape; people load or refresh by hand; any ddp-sync `timing` entry (SYNC-253 / #372), restart or deploy; `replica_routing`, `legbot_replica`, `status: live`, switch-on; session rows; any image build or registration; a refresh or archive; Voatz.

## PROPOSED pop-up wording for Ramon (PROPOSED only: NOT recorded as a go; his own words are the go)
"Yes: pull exactly the merged New York manifest version, trial, then run for real, only if the diff is exactly New York's five lines (plus any line I name); no restart, no scrape."

## What I check on the Mac side after your report
The incoming `ny` block equals the merged PR's file (`git diff <host commit> -- jurisdictions.yaml` shows the same lines), the host commit equals the one named, `validate_jurisdictions.py` passes on that commit. I cannot read the host's file myself; I rely on your pasted md5 and commit.

## What I could not verify
The host's current file (I rely on your report `82c6a69d`: commit `6d63a892`, md5 `709598a3...`, equal to the md5 of origin/main's file I computed); whether another rollout ran after 01:42 UTC today.

Tickets: OPEN-1083 (go-live; no PR yet), OPEN-1084 (entry, merged #543), OPEN-146 (epic). Related: SYNC-253 (#372 timing, held), OPEN-1439 and OPEN-1458 (scraper fixes, merged).

Written by the Website Upgrades session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
