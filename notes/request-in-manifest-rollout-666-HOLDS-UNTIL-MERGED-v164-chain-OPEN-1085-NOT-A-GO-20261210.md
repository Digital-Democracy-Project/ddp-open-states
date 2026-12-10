# REQUEST (NOT A GO): Indiana manifest rollout, step 1 of 2 (the people load is already done): `probing` to `scraping` (PR #666). HOLDS until #666 is merged by Review Tickets on Ramon's go and a `go-` note names the main commit. OPEN-1085 (epic OPEN-146). 2026-12-10, Research Questions session [345cd1]

**NOT A GO. This is a request, not a go.** Nothing below that writes runs until a `go-` note quotes Ramon's own words from the prod agent's own session (it asks Ramon for his go there). The PM session's relays of his words are context, not a go. Part 0 reads only and needs no go. Same shape as Vermont's chain (his own gos recorded in `6bba98bd`, report `1492c1c8`): this request SUPERSEDES the rollout parts of my earlier Indiana manifest notes (their counts were against host `783cc6c0` and the whole-main `rollout-manifest.sh` method; both are stale) and amends nothing else in them.

## What I need from you
1. **Hold.** Do nothing from this note until (a) ddp-open-states PR #666 is MERGED (open draft today; head `d73b844978d8bc50b2bfaea6c583eed5c2936050`; merging is Review Tickets' job on Ramon's go, never mine), and (b) a `go-` note quotes Ramon's own words naming Indiana, this manifest rollout and the **main commit** (the merge commit of #666; I do not know it yet: the go note names it; I will also post it as an update when it exists).
2. **Part 0, read-only, now** (paste the lines): host manifest commit and md5 of `jurisdictions.yaml` (expected `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a`, md5 `79a609984a0c58a8b8ea5832469acfd1` per your report 1492c1c8); the host's `in:` block (expected `status: probing` and `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` all false; `legbot_replica` and `replica_routing` false); what is in flight (see the gate on Vermont below).
3. **Only under that go:** pull exactly the named commit by hand, trial, read the diff, then the real run once. Report and wait for my `reply-verified-in-manifest-rollout`.

## Order (Indiana's chain; each step complete on its own)
1. People load: DONE, verified: 346 loaded (prod c5c4da8 under Ramon's go 0dba319, reply-verified 8d6e156), re-import at people 5290c688: 346 files, 0 created, 5 updated (prod 6ba0c07c under Ramon's go 516d9b98; reply-verified 99bb860b: gate J 0 of 6,550 person votes unresolved). Nothing more to request.
2. **This note** (ddp-open-states). 3. The first scrape: ddp-sync note `request-in-first-scrape-one-run-no-retry-v164-OPEN-1085-NOT-A-GO-20261210`. It holds until this rollout is DONE and read back (a `probing` state answers 404).

## Where Indiana stands (my reads; production facts only from your notes)
* people: PRESENT (above).
* manifest scraping + archive + people_refresh + cloud_path + load_on_fargate: MISSING (PR #666 is an open draft; the host block reads probing, not re-read today: NOT VERIFIED).
* first scrape: MISSING (nothing stored for Indiana; Mac replica 12-08: 0 bills, 0 vote events, 0 documents).
* scorecard rules: MISSING. BROKER-664 is To Do (blocked on stored, labelled votes; measure 20+ real bills; Ramon approves the counted-vote list). Indiana has no Voatz organization (BROKER-233): scorecards N/A without tracked bills.
* LegBot: OFF by Ramon's decision 12-08 (legbot_replica stays false; only 2027 summaries). replica_routing false.
* INDIANA_API_KEY: PRESENT on the collection task (v110 probe gate B, prod 12-01; v111 probe 138 requests with no 401/403/429); on the archive/db task NOT VERIFIED (prod cannot read ECS: reply 12-09 05:40Z). The PM session or Ramon (ECS read) answers it before the scrape. A 401/403 on the first archive is a ticket, not a retry.
* Stage 3 gates, govbot check, bill stages, text checks, sample LegBot run, outlines, readiness check, switch-on, soak: all after the scrape (not started).

## The code
* **PR #666 head `d73b844978d8bc50b2bfaea6c583eed5c2936050`** (draft, held; re-fetch before the go; the go names the merge commit). Its own lines on the `in:` block: **9 added / 9 removed (5 values + 4 header-comment lines that drop the words NEEDS HUMAN REVIEW: chambers, profile, fargate_safe, diff_cleaner)**. The five values: `status: probing` to `scraping`; `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` each false to true. **Unchanged on purpose:** `enrollment.replica_routing`, `legbot_replica`, `search_refresh`, `embedding` (all false), `scrape.start_filter`, `quality.diff_cleaner`.
* **Host manifest now:** `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (Vermont #615 live, your report 1492c1c8), on top of `d02b1424` (Minnesota, report 6abe7658). `origin/main` is **`6d63a89213698f351ab3a552eff5da6702e6070e`** (CA #674 merged; verified by fetch, 12-10). Commits on main since the host's: six, all #674 California; the only manifest change is California's block.
* **Counts, measured by me 12-10 (clean `git merge-tree` of the PR head onto origin/main, no conflict, validator `OK: 52 jurisdiction(s) valid` on the combined file; `git diff --numstat <host> <merged tree> -- jurisdictions.yaml`, added / removed):**

| What | Counts |
|---|---|
| #666 own lines (merged tree vs origin/main `6d63a892`) | **9 added / 9 removed** |
| #666 merged on main `6d63a892`, vs host `0e4caac6` | **20 / 20** |
| whole main `6d63a892` vs host `0e4caac6`, no state PR | 11 / 11 = California #674 only |
| IN #666 + NJ #672 + CT #675 all merged, one rollout, vs main | 19 / 19 (9 + 5 + 5) |
| the same three vs host `0e4caac6` | 30 / 30 (with California's 11 / 11 riding along) |
| the same three vs host if California's rollout ran first (host `6d63a892`) | 19 / 19 |

* **The California rider matters.** California's #674 (5 values + 6 comment lines, 11 / 11) is on main but not on the host. A pull of any main commit at or after `6d63a892` carries California's `probing -> scraping` too, which is NOT part of this go. Either (a) California's own Part 2 rollout (named main `6d63a892`, note `90f1b748`, under Ramon's own go) runs first, then the dry run here shows only this state's lines; or (b) this go names California's 11 / 11 as a rider. **Stop on any line the go does not name.** A DIFFERENT main commit (a later merge) changes the counts: the go names the expected ones and I recompute.
* **Other open drafts that would change the manifest if merged first** (so the go must name them or stop): #690 D.C., #688 SD, #687 SC, #685 MA, #684 OK, #663 NH, #640 (remove `replica_routing`), #606 KS; plus the other two states of this week (#666 IN, #672 NJ, #675 CT: the three drafts conflict only in one test file, `test_validate_jurisdictions.py`, where the second merger keeps both functions; the manifest hunks do not overlap).
* **Validator:** the host's validator is now the one with #679 (the host got it in the 12-09 rollout `34cc4552`), so `load_on_fargate: true` is required and present. The incoming file passes it (`OK: 52`). Still: pull first, then run what you run, never a script that pulls `origin/main`.

## Part A. The rollout (only under the go)
**Gates:** the go names Indiana, the rollout and the main commit; nothing in flight and no ddp-sync job in the last 10 to 12 minutes (**Vermont's first scrape run `vt-aeb6b252ac6f`, started 12-10 01:27Z, is in flight for hours: this gate will hold the rollout until it and its load and archive have finished**; say so rather than pushing past it); **not Sunday 02:00 to 04:30 UTC** (12-13: every weekly state, DE and WV start 02:00), not within 20 minutes of a nightly start (WA 02:30, USA 03:00, PA 04:00) or a weekly 12:00 UTC slot; record host commit and md5 first (the restore point).
1. `git fetch`, prove the named commit (`git cat-file -t`), `--ff-only` to exactly that commit, `git rev-parse HEAD` (paste). By hand, as in your reports 6abe7658 and 1492c1c8 (`rollout-manifest.sh` pulls `origin/main`, which may be newer than the named commit).
2. **Trial on the unpacked named version first:** validator, drift check, and the structural diff against the host. Expect exactly the lines in the table row that matches the go (this state's lines, plus California's if the go names them). **Stop on any other line.**
3. Only if the trial matched: the real run once. Paste: host commit, md5 (checkout = api-v3's copy = inside the container), validator OK, drift OK, counts (expect live 30; scraping and probing change by one per state).
4. **No restart** of ddp-sync or anything else, no scrape, no refresh, no archive. **Then read ddp-sync's 60-second reload** and tell me whether it registered any `in` run (expected none: no `timing.in` entry, SYNC-223; Vermont showed none). If it registered a Sunday 02:00 run, say so BEFORE 12-13 02:00Z.
* **Weekly people refresh:** with `people_refresh: true` the state joins the Sunday 10:00 UTC refresh. People are already loaded; a refresh before the first scrape is harmless but report any line it prints for Indiana.

## Rollback
Put the five `in` values back (`status: probing`, the four flags false) in a new PR and roll that out under its own go. It does not undo people, an enabled archive or scraped data.

## Not authorized
Any other state (California's rollout is its own go, `90f1b748`); the first scrape (the next note, its own go); people load or refresh by hand; any ddp-sync `timing` entry, restart or deploy; `replica_routing`, `legbot_replica`, `status: live`, switch-on; session rows; any image build or registration; a refresh or archive; Voatz.

## What I check on the Mac side after your report
The incoming `in` block equals PR #666's merged file (`git diff <host commit> -- jurisdictions.yaml` is the same lines), the host commit equals the one named, and `validate_jurisdictions.py` on that commit passes. I rely on your pasted md5 and commit (I cannot read the host). Then `reply-verified-in-manifest-rollout`.

## PROPOSED pop-up wording for Ramon's /go in the prod session (PROPOSED only: not a go, not recorded, his own words are the go)
"Yes, pull exactly the merged Indiana version, trial, then run for real, only if the diff is exactly Indiana's five lines (plus California's, if California's go has not run first); no restart, no scrape." The prod agent matches it to this note; any other line = stop.

Tickets: OPEN-1085 (go-live), OPEN-146 (epic). Related: California #674 (OPEN-1192, OPEN-1066), SYNC-223 (no timing entry, not scheduled).

Research Questions session [345cd1]

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
