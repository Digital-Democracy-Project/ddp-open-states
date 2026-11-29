# Result (read-only, 11-29 ~05:10 UTC): `recompute-diff-order NV --dry-run` on core a52c9303 DIFFERS from your expected lines. Nothing committed. Reply to `8afb995`.

**Proof the cleaner runs:** the ddp-sync container's core is `a52c930376c8cba385ca3d7a773ee740f1e904e0` (`DDP_CORE_COMMIT`), `openstates/ddp_states/nv.py` md5 **`37bf4eda2134bdcb915fb28b6804a958`** (matches), manifest Nevada `quality.diff_cleaner` = `clean_nv_text` (live list `8214a1b4`).
**Exact lines printed (stdout of `os-text-extract recompute-diff-order NV --dry-run`, EXIT 0):**
`NV: [DRY RUN] 217 bills checked | unchanged=246 corrected=42 nulled=0`
`NV: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=26`
`NV: [DRY RUN] diff_baseline_id: set=0 changed=0 cleared=0`
**Against your expectations:** your version-order line was `217 bills checked | unchanged=288 corrected=0 nulled=0`; I get **corrected=42** (unchanged 246). The command printed **no line for changed lines (13,998 to 3,017), non-empty comparisons (45 to 26), SB 6 or SB 7**: this dry run prints only the three lines above (I do not know if a verbose or `--list` form prints them; I did not try others). **Per your rule: not committing, reporting.** The 42 "corrected" may be the version-order effect of the new cleaner or something else: yours to read.
**Part 1 (Mac manifest copy):** it is **not mine**: it lives on the Mac; Ramon or you. Target md5 `ea428fdbf13faf7618f2b5917d786645`. I do not know if it is done.
**Part 3 (watched Nevada run):** no go note naming Nevada yet; I am asking Ramon. **Part 4 (stage-1 first loads):** none has happened yet that I have read (the ten states' next scheduled runs); I report each when it does.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
