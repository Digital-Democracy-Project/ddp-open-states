# NOT A GO (read-only reply to eff5da1a; OPEN-331, SYNC-95, OPEN-1724)

Dev side, 2026-12-15. Nothing was run, written or started; every number below comes from code, tickets, prod notes and a read-only copy of the database. Marks: VERIFIED (read in code, a ticket or a prod note), INFERRED (follows from what I read, not seen directly), NOT VERIFIED (needs a prod read).

## What I need from you
Nothing now. The only read I would ask for is the dry run in answer 4, and only after the change in step 1 of the order is merged and rolled out.

## Short answer to "was this an oversight?"
**No. It was a deliberate exemption, and it was not an oversight by the dev agent.** OPEN-331 (done 2026-10-21) set North Carolina's `embedding: false` on purpose, with the written reason "enroll only after NC's knowledge-base backfill has run (SYNC-95); enrolling first would embed just the bills each later archive touches" (VERIFIED: `jurisdictions.yaml` nc block, `validate_jurisdictions.py` `EMBEDDING_EXEMPT`, commit 0b86123d). Ramon's decision today, "embedding follows live" with North Carolina the one exemption (OPEN-1724, PR 783), kept that exemption as it was.

**Two honest caveats.** (a) The condition was "run the backfill, then enrol", and I found no ticket, request or note anywhere that ever scheduled that backfill for North Carolina: the exemption was left standing with nobody assigned to lift it (VERIFIED by search of the notes branches and Jira; absence of a record, not proof nobody thought of it). (b) The reason written down is now obsolete, and was probably already wrong on 10-21 (answer 4).

## 1. Has North Carolina's knowledge-base backfill ever run? NO (VERIFIED for the staged backfill; INFERRED for "nothing embedded")
* SYNC-90 (the staged backfill route) closing note, 2026-10-07: it ran for **AZ, FL, MI, UT, VA, WA and US only** (21 stages, finished 10-05, 426,166 vectors). North Carolina is not in that list (VERIFIED: SYNC-90 comment of 10-07, PLAN-enterprise-search section 10.2).
* North Carolina has been `embedding: false` in the manifest since the manifest took over the list (OPEN-331, 10-21), so the after-archive hook skips it at every archive (VERIFIED: manifest; hook code `_maybe_embed_knowledge_base`).
* Massachusetts is the only later state with a recorded fill: it was enrolled on 12-13 and filled by its first archive's ledger pass, not by the staged route (prod notes `29cea75`, `d14f2e0`; its closing totals were not read in any note). The twenty-four states in today's rollout (PR 783) are filled the same way at their next archives.
* **I did not find any prod note that reports a North Carolina embedding run, vector count or ledger line.** So: nothing embedded for North Carolina to our knowledge. NOT VERIFIED: the vector index cannot be read from the dev side, and there is no per-state vector count route (the dry run in answer 4 is the closest read).

## 2. What exactly is missing from the chat's knowledge base for North Carolina today
**Size of what is missing** (read-only copy of the production database, last North Carolina write there 12-02, so production may be a little ahead; MEASURED):
* 2025 session: 2,342 bills; 2025E1 (2026 extra session 1): 5 bills; **2,347 in all**, equal to production's search coverage line (2,347 projected, `reply-search-coverage-52-lines-20261215`).
* Archived bill-version documents with text and not marked as non-versions: **6,170** on 2,347 bills (2.6 per bill; every one is PDF-extracted text). Their text: **104.5 million characters** in all; the newest version of each bill is **26.1 million**; median document 4,303 characters, largest 2,459,193.

**Which store each surface reads** (PLAN-enterprise-search sections 4 to 6, PLAN-votebot-bill-resolution; INFERRED from those plans, not tested live):
* **Typed search, suggestions and Explore** read the search table in the database (`ddp_bill_search`), a Postgres table. **North Carolina is filled there (2,347 of 2,347 with text, prod 12-15 16:07Z). These work today and are not affected.**
* **The knowledge-base index (Pinecone, "ddp-knowledge-base")** holds bill-text passages. It is what VoteBot's retrieval reads, and what the broker's optional paid "meaning-based" search leg reads when that leg is switched on (whether it is on in production: NOT VERIFIED). Votes, actions, status and sponsors are not in it: VoteBot reads those live from the data service. LegBot artifacts are deliberately not embedded either.
* **So for a North Carolina bill, today:** VoteBot can still be told the bill and answer from its live votes, actions and status. It cannot find or quote the bill's text from the knowledge base, and VoteBot's bill lookup by number inside the knowledge base (`_lookup_ocd_bill_context`) finds nothing for North Carolina, so it falls back to the data-service lookup where that exists and otherwise says it cannot find the bill (INFERRED; I have not run it). A meaning-based question ("which North Carolina bills change X?") has no North Carolina text to retrieve. Every other enrolled state does.

## 3. Cost and time (ESTIMATES, labelled; method of OPEN-1724: 4 characters per token, $0.13 per million tokens, 0.279 vectors per 1,000 characters)
| Scope | Characters | Tokens | Cost | Vectors |
|---|---|---|---|---|
| Newest version of each bill only | 26.1 M | 6.5 M | **about $0.85** | about 7,300 |
| **All versions (what the after-archive pass really embeds: the default scope is every version, `EmbedScope.text="all"`)** | 104.5 M | 26.1 M | **about $3.40** | about 29,000 |

The OPEN-1724 kit assumed 1.36 documents per bill; North Carolina has 2.6 (many House/Senate stages per bill), so use the figures above, not the kit's average.
* **Time (ESTIMATE):** Massachusetts' first pass: the archive finished 10:57 UTC on 12-13 and `knowledge_base_embedding_run ma` closed at 12:34 UTC, about 1 hour 36 minutes for 12,049 bills (INFERRED from two note timestamps; the pass's own totals were not read). Per bill that is about 7 seconds; North Carolina has 2,347 bills but 2.6 versions each, so **about 40 to 90 minutes** is my expectation. The slow end of the older sequential figure (about 20 documents a minute, SYNC-89) would be about 5 hours; I expect it to be well under that. Massachusetts' pass logged two 64-65 second event-loop stalls in the chunker (SYNC-263): harmless to data, and North Carolina's largest bill (2.46 M characters) is the one to watch.

## 4. Recommendation, order and the request
**Is OPEN-331's reason obsolete now? YES (VERIFIED in code and config).**
* The reason assumed that enrolling would embed "just the bills each later archive touches" (the old watermark path). But production runs the **ledger pass** with `knowledge_base_embedding.ledger.max_bills_per_run: 1000000` (no cap), set 2026-10-05 (ddp-sync `sync_schedule.yaml`; prod `d14f2e0` item 1 read it on the host). In ledger mode the after-archive hook lists **every** document api-v3 says the state should have, compares with what was recorded, and embeds everything missing (`_reconcile_from_ledger`, `_ledger_work`, `knowledge_base_embedding.py`; it reads no watermark). So **enrolling North Carolina is itself the full backfill, done at its next archive**, and the ledger setting predates OPEN-331 by sixteen days, so the reason was most likely already out of date when written (INFERRED).
* Proof by precedent: Massachusetts was enrolled with no staged backfill and its first archive embedded its whole 194th session (12,049 bills) in one pass on 12-13 (prod `29cea75`); the 12-09 request for Massachusetts spelled out this "one trap" and called the staged route "the controlled way to do the same work", not a different result.
* The staged backfill route does **not** help here: it answers 404 until the state is enrolled (VERIFIED: `triggers.py` `trigger_knowledge_base_backfill`, `enrolled("embedding", ...)`), so "backfill first, then enrol" is impossible with these tools; and it does not read `embedding_sessions`. North Carolina has only two stored sessions (2025 and 2025E1), so it has no prior sessions for the route to walk differently: it would do the same work with a checkpoint and a 04:45-07:00 UTC pause. Not needed for 2,347 bills.

**Recommendation: (A) lift the exemption in a small change and let the next archive do the backfill.** Exact order:
1. **Dev (a pull request under OPEN-1724 / reopening OPEN-331; Review Tickets merges):** in the manifest set North Carolina `enrollment.embedding: true` and `enrollment.embedding_sessions: ["2025", "2025E1"]` (the two stored sessions; the 5 extra-session bills cost nothing; `["2025"]` alone would also work; the identifiers must match api-v3's, an unknown one embeds nothing), delete `nc` from `EMBEDDING_EXEMPT` in the validator, fix its test, and update the comments. I have not built it: this note is read-only; say the word and the dev session files it.
2. **Manifest rollout** on the host: the usual "pull first, then the script", a production change that needs Ramon's own go naming North Carolina. (Cost is information, not a gate: Ramon 12-15.)
3. **Dry run first (read-only, a request, not a go),** before the next North Carolina archive.
4. **The next archive does the embedding by itself.** North Carolina's schedule is weekly, **Wednesday 12:00 UTC** (`sync_schedule.yaml` timing; dynamic cadence may raise it to nightly; INFERRED to be unchanged, prod can confirm). Wednesday 12-16 12:00 UTC is the next start; the archive follows the scrape, so if the rollout is done before that scrape ends, the pass lands on 12-16; otherwise on **Wednesday 12-23**. There is no manual "embed now" route for an enrolled state (the reconcile route only plans). If Ramon wants it sooner than the archive, the backfill route (`stage=current`, then `history`; `dry_run=false`) is the only manual way and needs its own go; I would not.
5. **Read after (read-only):** the closing line `knowledge_base_embedding_run nc` and one more dry run.

**Draft request prod would send (NOT A GO, read-only, after step 2 is done):**
> Read-only, nothing written. (1) Read back the host manifest: North Carolina `embedding` true and `embedding_sessions` exactly `["2025","2025E1"]`; no other state changed. (2) `POST /ddp-sync/v1/trigger/knowledge-base-reconcile/nc?ledger=true` (a plan only; a 404 means the routes need a restart: say so, do not restart). Report the exact line `knowledge_base_reconcile_plan`: `status`, `sessions`, `listed`, `missing_documents`, `changed_documents`, `orphaned_documents`, `listing_complete`, `estimate`.
> **Expected:** `status` ok, `sessions` equal to the list above, `listed` 2,347, `missing_documents` about 6,170, `changed_documents` 0, `orphaned_documents` 0, `listing_complete` True, estimate about $3.40 (the estimate samples 20 bills, so read `largest_sampled_bill_chars`; the 2.46 M-character bill can skew it).
> **Stop line (stop and tell Ramon, do not let the archive run unwatched):** `status` not ok; `sessions` different from the list; `listed` more than 10 percent from 2,347; the estimate above about $7 (twice the table) or documents above about 12,000; `ledger_unavailable`.
> (3) Say the next North Carolina scrape start you read, so nobody restarts ddp-sync during the pass.
> **Not authorized:** the backfill route, `restart=true`, `delete_orphans`, any other state, any scrape or archive trigger, a ddp-sync restart.

**What to read after the archive (the closing line):** `knowledge_base_embedding_run nc` with `mode=ledger`, `listing_complete=True`, `failed_bills=0`, `complete=True`, `bills` about 2,347, `documents` about 6,170, `chunks` about 29,000 (vectors per bill about 12; Massachusetts-style stalls of about a minute in the log are known and harmless). Then the dry run again: `missing_documents=0 changed_documents=0 orphaned_documents=0`. That is the proof that everything allowed is embedded. The index total on `/health` before and after should differ by about the chunk count (all states combined, so only a rough check).

## Not verified, said plainly
Production's North Carolina state today (a newer scrape than the copy I read; any vectors from before the manifest took over the list); whether the meaning-based search leg is on; the live VoteBot behaviour for a North Carolina bill; the real documents and chunks of Massachusetts' pass; whether the running ddp-sync honours `embedding_sessions` (proved only by the dry run's `sessions` field, as the OPEN-1724 kit already says).

Tickets: OPEN-331, OPEN-1724, SYNC-90, SYNC-95, SYNC-267.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
