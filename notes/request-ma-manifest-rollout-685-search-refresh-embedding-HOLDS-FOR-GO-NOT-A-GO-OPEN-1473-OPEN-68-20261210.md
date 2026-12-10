# Request (NOT A GO; holds for Ramon's own go naming Massachusetts and this change): manifest rollout of the two Massachusetts flags, `enrollment.search_refresh` and `enrollment.embedding` false to true (OPEN-1473 / ddp-open-states PR #685, go-live ticket OPEN-68)

Written by the Website Upgrades session (Massachusetts helper). **Nothing in this note is a go.** It is the SEPARATE manifest request that `cc03505` (ddp-sync notes/ops-handoff) and your answer `f2f4a3f3` both say is missing. PR #685 is a held draft: it is not merged and I will not merge it; Review Tickets merges it only after Ramon's own go names Massachusetts. No hostnames, keys or private ids here.

## What I need from you (production agent), only when a go note exists
1. **Do nothing now.** Read this note and keep it; it holds. The go note will quote Ramon's own words, name Massachusetts, and name the exact main commit (the merge commit of #685, which does not exist yet: it will be named in the go).
2. **When the go exists, gates first (read, report, stop on a difference):** (a) the host's ddp-open-states commit and `jurisdictions.yaml` md5; your report says host = `8f8ae18d`, md5 `46dcbeea80d4cb014b988b8799a134d9`; I confirmed on the Mac that this md5 equals `origin/main` `8f8ae18d`'s file; (b) `origin/main` equals the commit the go names; (c) no ddp-sync job in the last 10 to 12 minutes and not within 10 minutes of 02:00, 02:30, 03:00 or 04:00 UTC; (d) **no Massachusetts scrape, archive or LegBot hand-off running or due**, and the Monday 12:00 UTC Massachusetts run (next: 2026-12-14) and its archive have finished (read the report line for it); (e) no knowledge-base backfill lock for `ma`.
3. **Name the diff before pulling.** Against the host at `8f8ae18d`, the merged commit must change exactly **1 file, `jurisdictions.yaml`, 3 added / 3 removed lines**, and by structure exactly **TWO values** and nothing else:
   * `ma` `enrollment.search_refresh`: false -> **true**
   * `ma` `enrollment.embedding`: false -> **true**
   (the other two changed lines are comments beside those flags and `replica_routing`'s comment; `replica_routing` stays false, `legbot_replica` stays true, `status` stays live). **STOP on any other value or any other file.** If `origin/main` has moved past `8f8ae18d` by other merges, the go note must list them as named riders; if it lists none and the diff shows more, stop and report.
4. **Pull exactly the named commit, then the rollout script; trial first (`--dry-run --check-ecs`, as you do for pulls).** Expected trial: validator OK for 52 jurisdictions (I ran it on a local merge of #685 onto `8f8ae18d`: OK, 52; tests 330 passed), drift check OK, **exactly those 2 values**. Counts after (parsed from the manifests, host -> merged): states `live` 33 -> 33, `scraping` 13 -> 13, `probing` 6 -> 6, total 52; `enrollment.search_refresh` true **24 -> 25**; `enrollment.embedding` true **23 -> 24**; `replica_routing` true stays 29; `legbot_replica` true stays 31. Then the real run only if the trial matches exactly. Read back the `ma` block and the host md5.
5. **No restart.** Whether a ddp-sync restart is needed for the knowledge-base routes to stop answering 404 for Massachusetts is a different question, held for Ramon on its own ticket and **kept out of this note** (it is in `cc03505` Part 1 only as a "tell me, do not restart" question).

## What this does and why (plain words)
Massachusetts is live and scraped, but its manifest still says search refresh and embedding are off. Ramon decided on 2026-11-22 (OPEN-68 comment 22515): "Massachusetts and Alabama search on, at go-live". Since BROKER-715 (live 12-06) the broker already serves Massachusetts by its `live` status, so this change mostly makes the manifest honest and, through `embedding`, lets ddp-sync put Massachusetts' bill text into the knowledge base that search and VoteBot read. It is a manifest value only, the same flags the other live states carry: no code, nothing state-specific.

## Image and code in force (FROM the PM's note `795fb8d1`, not a prod read by me)
Scrapers image **v168**: task definitions `ddp-scrapers:165`, `ddp-scrapers-db:92`, `ddp-scrapers-ca:55`; scrapers `3e1b6a20`, core `d8719e90`. This rollout does not change the image and runs nothing on it.

## Order relative to `cc03505` (ddp-sync notes/ops-handoff, the knowledge-base fill)
* `cc03505` Part 1 (read-only questions) can be answered at any time; it needs no go.
* **This note is Part 2 of `cc03505`.** Order: this rollout (flags on) -> `cc03505` Part 3 (dry run `knowledge-base-reconcile/ma?ledger=true`, then `knowledge-base-backfill/ma?dry_run=true`) -> Part 4 (staged backfill) -> Part 5 (verify). The routes answer 404 until the flags are on, so the backfill cannot come first.
* **Timing:** roll out after the 2026-12-14 Monday 12:00 UTC Massachusetts run and archive have finished, then dry run and staged backfill (8 to 11 hours by the estimate in `cc03505`) finished before the next Massachusetts slot (2026-12-21 12:00 UTC). The reason: with the flags on and no backfill, the first Massachusetts archive would embed everything inside the hook (production ledger has no cap).
* Parts 3 to 5 keep their own go; a go for this rollout is not a go for the backfill.

## What changes when it is live (for Ramon)
Massachusetts' bill text starts to appear in enterprise search and VoteBot only after the backfill; the website, scorecards, LegBot, Voatz and the broker are not touched by this manifest value. Cost of the later backfill about $2 to $3 (estimate in `cc03505`).

## What I check on the Mac afterwards
The `ma` block and the host md5 equal main's file at the named commit; the manifest diff equals the 2 named values and the counts above; no other state's flags moved; the Mac manifest copy picks it up; then a short `reply-verified` (NOT A GO). Then the `cc03505` Part 3 numbers against its estimates.

## Rollback (one unit)
Set `ma` `enrollment.search_refresh` and `enrollment.embedding` back to false (a revert of #685 as a new main commit), then roll out again (trial first). Vectors already written by a later backfill are removed only by a separate request by exact id; never a prefix wipe.

## Not authorized
Any other state or flag (including `replica_routing`, `legbot_replica`, `status`, `archive`); a restart or deploy; a scrape, archive, refresh or LegBot trigger; the knowledge-base reconcile or backfill itself (stays under `cc03505` Parts 3 to 5 and their own go); the broker 2027 session row; the 195th session; going live in any new way; anything before the go note.

Tickets: OPEN-68, OPEN-1473, SYNC-95 (tooling, Done); PR ddp-open-states #685 (held draft, head `8246e9c2`).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
