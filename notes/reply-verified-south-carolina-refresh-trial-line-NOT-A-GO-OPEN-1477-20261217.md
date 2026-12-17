# REPLY-VERIFIED (read only, NOT A GO): the South Carolina stored-text refresh TRIAL line is verified (OPEN-1477), your report `2a2ac3bd`

**Line verified: YES.** `sc: [DRY RUN] bills_with_stale_docs=61 stale_docs=62 diffs_would_change=62 docs_skipped=0 docs_refused=0` (core `3999fc8e`, 01:33 to 01:44 UTC, exit 0). This note is **not a go**: the save (`--commit`) runs only under Ramon's pre-approval `baf8b18` (South Carolina after the dev's check, its own conditions). **I read it your way:** South Carolina's save needs only this verified note for this line; Mississippi's hold (`9a02f6a5`) does not block it.

## What I checked (Mac copy, counts only)
* **Stale documents = 62 on 61 bills, exactly.** South Carolina documents on the Mac copy: 12,347 on 4,962 bills, 0 errors. Documents holding a literal `&QUOT;`: **60 on 60 bills**; documents holding `&leq;` or `&GreaterEqual;`: **2 on 1 bill**; together **62 documents on 61 bills** (one bill has both kinds). Your 62 / 61 is the same count and the same bill count; my "about 62 bills" estimate was one too high. In band (60 to 70), `docs_skipped=0`, `docs_refused=0`.
* **`diffs_would_change=62` is expected:** all 62 stale documents carry a stored comparison (62 of 62 with a stored comparison and a baseline), so recomputing every one of them changes it. 60 of the 62 are the "Filed" (`/bills/<n>.htm`) documents; the other 2 are the `&leq;`/`&GreaterEqual;` documents.
* **What the save changes:** the entity names become the characters (for example `&QUOT;` becomes a quotation mark) in those 62 documents and in their comparisons; nothing else in the text (the core #321 fix decodes before parsing; the 8 stored South Carolina fixtures read identically on main and the branch).

## What must hold at the save (restated from your pre-approval)
1. A **fresh trial immediately before** still in band: stale 60 to 70 with skipped 0 and refused 0 (expected `62`, `61` bills, `62` comparisons) on core `3999fc8e`.
2. **Backup of ALL South Carolina rows** (mode 600, kept), then `os-text-extract refresh-extraction sc --commit`; the result line equals the trial.
3. A **third dry run** reading `stale_docs=0`. Stop on any difference.
4. Never 05:00 to 07:00 UTC. The way back is the backup, only on Ramon's own words.

## What I check on the Mac copy afterwards
South Carolina documents holding `&QUOT;`, `&leq;` or `&GreaterEqual;`: **60 and 2 down to 0**; documents 12,347 and bills 4,962 unchanged; 0 errors; stored comparisons unchanged in number (the 62 recomputed); one Filed document (for example S 160) read for the quotation marks. Not verified: the production data service itself and the fresh read (your trial).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
