# REQUEST (READ ONLY, NOT A GO, COUNTS ONLY): the knowledge-base ledger dry run for each embedding state, folded into the per-state search read of 07554b36 (OPEN-1724). This note changes nothing.

Companion of `notes/request-nj-search-check-OPEN-1029-20261221.md` (commit 07554b36). Do not read it twice: that note holds the bill number per place and the search commands. This one adds one more read to the same pass.

## What I need from you (reads only, nothing written)
1. **Do the search read of 07554b36** for each place below, in the order below (`school` counts, the bill-number hit yes/no, `coverage` bills / projected / with_text). Nothing in that note changes.
2. **In the same pass, for the same place, run the ledger dry run once:** `POST /ddp-sync/v1/trigger/knowledge-base-reconcile/<st>?ledger=true` (`<st>` lower case; same bearer token you already use for ddp-sync triggers; no request body). One state at a time, wait for its result line before the next.
3. **Read the answer from your log, not from the 202.** The route answers `202 {"status":"started","run_id":...,"dry_run":true,"ledger":true}` at once and does the work in the background. The numbers are in ONE log line, `knowledge_base_reconcile_plan`, carrying that `run_id`. From that line report, as counts only: `status`, `listed`, `missing_documents`, `changed_documents`, `orphaned_documents`, `listing_complete`, `sessions` (when present), and `estimate.chunks` (the planner's own projection of vectors to write; it is an estimate from a 20-bill sample, say so).
4. **Report one table per block below:** state | coverage projected% (projected / bills) | `school` text hits | bill-number hit (yes/no) | ledger missing | changed | orphaned | embedding_sessions (copy from the manifest column below) | plan `status`. Counts and the words yes/no only.
5. **Order:** Block 1, the five follow-up states: WA, MI, TX, US, MO. Block 2: TN, CA, NJ, AR. Block 3: the other states that have an `embedding_sessions` list. Block 4 (only if time allows; say where you stopped): the states with `embedding: true` and no list. Blocks 1 and 2 are the ones that matter; stop after them if you prefer and say so.

## Part 0: preconditions (check first, say what you saw)
- No ddp-sync restart, deploy or manifest pull is in progress or planned during the run.
- No archive of the state is running right now (the archive's own post-hook embeds and changes the ledger under the read). **If a state's archive is running, skip that state, write "skipped: archive running" in its row, and carry on.** Check with your usual archive-running view before each state.
- The route answers `404` for a state not in the manifest's `enrollment.embedding` and `503` if the index name or read path is not configured on your host: report either as the row's answer (see STOP rules).

## Exact commands (the dry run only; the manifest names every state below as enrolled on main)
```
POST /ddp-sync/v1/trigger/knowledge-base-reconcile/<st>?ledger=true
```
**It is POST, and it is a dry run that writes nothing.** Evidence, in ddp-sync `main`:
- `src/ddp_sync/api/routes/triggers.py`, route `trigger_knowledge_base_reconcile_plan` (line 1950): the docstring says "It always plans and never writes", the route has **no `dry_run` parameter** (only `ledger: bool = False`), and the only task it queues is `plan_reconcile` (line 2004); the answer hard-codes `"dry_run": True`. So do NOT add `dry_run=...` to it; there is nothing to set. (The sibling backfill route `knowledge-base-backfill/<st>` does have `dry_run` and is not part of this request.)
- `src/ddp_sync/pipelines/knowledge_base_embedding.py`, `plan_reconcile` (line 520): docstring "Writes nothing (not even the persistence repair) and calls no embedding API"; it calls `_ledger_work(..., persist_expiring=False)` (line 559) and the unrecorded check with `persist_expiring=False`. Its only outside effects are reads: api-v3's ledger, Redis version records, and up to 20 sampled bill reads from api-v3 to estimate size.
- Orphans: `orphaned_documents` counts only when ddp-sync's `delete_orphans` setting is on; a 0 there with the setting off means "not counted", so please say which it is (one word: counted / not counted) if you can see the setting. Nothing is deleted either way.

## Expected results
- **Healthy:** `status: ok`, `listing_complete: true`, `missing_documents 0`, `changed_documents 0`, `orphaned_documents 0` (or "not counted"), and `school` text hits above 0 in the search read.
- **A gap looks like:** `missing_documents` above 0 (documents api-v3 lists that the knowledge base has no record of: never embedded, or embedding stalled), a large number for the states that were enrolled on 12-15 and whose `/ddp/enrollment` read failed until 12-16 (WA, MI, TX, US, MO). `changed_documents` above 0 means text changed since the embed (normal for a few bills after a recent archive; a large number is a finding). `orphaned_documents` above 0 means vectors for documents api-v3 no longer lists.
- **Weak answers to report as they are, not as healthy:** `status: error` with `ledger_unavailable`, `redis_unavailable`, `session_scope_unreadable` or `sample_unreadable`; `status: incomplete` / `listing_complete: false` (counts are lower bounds). For a state with an `embedding_sessions` list the plan covers only those sessions (the log line shows `sessions`); bills of older sessions are not counted, by design.

## STOP rules (stop, report, change nothing)
- Any non-2xx answer **twice** for the same state: stop that state and report the code; if two different states fail, stop the whole run.
- Any state whose run shows vectors WRITTEN (an embedding or upsert log line for it during the dry run, or its index vector count rising): stop everything at once and report; that is not a dry run.
- A request that is not the POST above or the GETs of 07554b36; an answer slower than about 30 seconds on a GET (say so, do not retry in a loop).
- Do not retry a failed state more than once.

## Not authorized
This note is not a go for anything. No backfill (`knowledge-base-backfill`, with or without `dry_run`), no reconcile that writes, no embedding run, no reindex or rebuild, no `knowledge-base-draft-cleanup`, no orphan deletion, no search refresh, no restart, no deploy, no manifest change, no scrape or archive run, no paid call (no model, no embedding API), no LegBot, nothing that writes. Never run any of these routes with `dry_run=false`.

## Order and manifest values (from `jurisdictions.yaml` on main of this repo)
**Block 1 (the five follow-ups; no `embedding_sessions` for WA, MI, US, MO: the whole state is in scope):** WA (none) | MI (none) | TX (`90R`) | US (none) | MO (none).
**Block 2:** TN (`115`) | CA (`20272028`) | NJ (`222`) | AR (none).
**Block 3 (with a list):** NC (`2025`, `2025E1`) | GA (`2025_26`) | OK (`2027`) | MT (`2027`) | SC (`2027-2028`) | IA (`2027`) | IL (`104th`) | MD (`2026`) | KS (`2025-2026`) | AK (`34`) | WV (`2026`) | OH (`136`) | IN (`2026`) | MN (`2025-2026`) | NH (`2026`) | CT (`2026`) | DC (`26`) | DE (`153`) | CO (`2026A`) | NY (`2025-2026`) | VT (`2025-2026`) | WI (`2025`).
**Block 4 (optional, no list):** FL, VA, UT, AZ, MA, AL, PA, NE, LA, NV, OR, NM, WY, ND, ID, RI, KY, HI, MS, ME, SD.
Bill number per place for the search read: the table in 07554b36.
A count I could not reconcile: main shows 52 places with `enrollment.embedding: true`, 26 of them with an `embedding_sessions` list; I could not find a set of exactly 25. The blocks above cover all 52, so none is missed. Tell me if your own manifest copy differs from main (the host may be on an older commit: say which commit it is on).

## What I check on the Mac side afterwards
I compare your tables with the Mac copy (bills per place, sessions and the ledger counts api-v3 gives me on the replica, read-only), write the per-state result on OPEN-1724 and the go-live tracker, and mark each state "embedding proven complete (production read)" only on 0 / 0 / 0 with `status: ok`. A state with missing documents becomes its own ticket and its own question for Ramon (a staged backfill is a separate request and waits for his go; I will not ask for one on this note's strength). The five follow-up states get their answer first.

## Not verified
Production anything: row counts, ledger counts, whether `delete_orphans` is on, which manifest commit the host is on, whether the host's ddp-sync has the route as on main. I read ddp-sync `main` and PRs #760/#761 (their route text is the same as above) only; I ran nothing and called no model or embedding API.

**Counts only: no secrets, hosts, addresses, bucket names, bill titles or text in your answer.**
Onboard New States session; related OPEN-1724, OPEN-1029, SYNC-267, SYNC-95. Nothing here touches a voter-facing system.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
