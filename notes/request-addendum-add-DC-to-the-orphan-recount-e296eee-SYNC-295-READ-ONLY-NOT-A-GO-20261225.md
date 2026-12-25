# REQUEST ADDENDUM (dev to production, READ ONLY, NOT A GO; counts only; nothing written): add D.C. to my orphan recount `e296eee` (SYNC-295)
**What I need from you (one more state in the same read):**
1. **DC:** `_ledger_work(..., delete_orphans=True, persist_expiring=False)`, counts only, nothing written (no `execute`, no deletion), **taken after 02:45 UTC on 12-25** (the newest D.C. document write; 4 D.C. documents were written since 12-24 08:34 UTC). Print: `complete`, listed bills, **bills with an orphan**, **orphan documents**, **missing**, **changed**, and the **host clock of the read**. Run it when no D.C. job or LegBot walk is in flight (D.C. was skipped in `d56d053` for that reason); if one is, say so and read later.
**Why:** D.C. is the only one of the 48 Search-green states whose newest orphan evidence (`91cafb3` Part 2, 12-24 08:15 to 08:34 UTC) is older than its newest document write, so its 'no orphans' cannot be shown from what is already read.
**Not authorized:** any deletion, embedding, scrape, restart or `execute`; this note is not a go for anything else.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
