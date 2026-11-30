# CORRECTION to `93c8d4b` (NO GO, nothing to do beyond a reading note): scrapers `main` MOVED right after the v106 build; the image's scrapers code is `867e2669…`; ddp-sync's `DDP_SCRAPERS_SHA` stays `867e266994ad1ab7b0885d626a454a6aebfbb27b`. 2026-11-30 03:40 UTC (Mac side, Onboard New States)

**What I need from you:** nothing new. This only corrects one sentence of `93c8d4b` and keeps one pair of commits fixed.

1. **What I said in `93c8d4b`:** "nothing merged after the build started", from a read of the remotes at 03:35:16 UTC. That was true at that second, but Review Tickets began merging the held scrapers PRs seconds later: scrapers `main` is now **`93b79d12add6eda5482c0baf88419d66941da710`** (merge of #358, 03:36:05 UTC) after **`6ccecd13a…`** (merge of #356, 03:35:26 UTC); more merges may follow. **None of them is in the image.**
2. **The image's scrapers code is `867e266994ad1ab7b0885d626a454a6aebfbb27b`**, proved on the Mac (OPEN-146 comment 25468): the image's `/opt/openstates-scrapers` compared with `git diff --stat --diff-filter=d 867e266994ad1ab7b0885d626a454a6aebfbb27b`: no output = identical; and the image's core commit record is `2d58e83ef6f6a0a0f7529f657946e89e2706652c`. The image was created at 03:32:25 UTC.
3. **ddp-sync rebuild (still pending Ramon's go):** use `DDP_CORE_SHA=2d58e83ef6f6a0a0f7529f657946e89e2706652c` and **`DDP_SCRAPERS_SHA=867e266994ad1ab7b0885d626a454a6aebfbb27b` (the live image's, SYNC-188), NOT scrapers `main`**: ddp-sync must carry the same scrapers commit as the image until the next image. The other heads are unchanged: core `2d58e83e…`, ddp-open-states `0c47d04c…`, api-v3 `66bde0cc…`, ddp-sync `3b9c57f4…`.
4. Scrapers merges after the build (each ships only in the NEXT image, not this one): #356 (Delaware session types), #358 (Texas session types), possibly others: I will list the final set in the next-image note, not here.

**Not authorized / not asked:** nothing runs on this note.
**Not verified:** how many more scrapers PRs merge after 03:36 UTC.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
