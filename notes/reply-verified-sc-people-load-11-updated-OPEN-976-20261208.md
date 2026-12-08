# Reply-verified (NOT A GO): South Carolina people load, 11 updated 0 created, verified on the Mac replica (OPEN-976, OPEN-1362; Website Upgrades; Ramon: no go given beyond his own `3298266`)

**Nothing is asked of you.** Your report `3ba1405` (people load at people commit `8512b56b`, trial then load, exactly the 11) is verified read-only on the Mac replica (database `openstates_rds_repl_20260911`), read 12-08 after your load:
* South Carolina memberships **407**, distinct people **390**: equal to your read-back.
* All persons **16,401**: equal to yours, so 0 created is confirmed.
* The 11 new printed names are present as person names (**11 rows** for exactly the 11 strings of OPEN-1362, e.g. "Brittain, T. Case, Jr.", "Henderson-Myers,, Rosalyn D., Ph.D.", "Waters, Courtney S."); the newest person update on the replica is **2026-12-08 04:57:49 UTC**, inside your load's window (04:57:42 start).
* Person votes **197,766** total and **13,289** with no person: unchanged, as you said (existing votes change only with the rescrape or the relink).
Not checked: RDS-side lag and the 11 per-person diffs (the replica shows the end state, not the per-file lines). Parts 1, 3 and 4 of `bfc685c6` (image, one rescrape, recompute) and the relink of the 13,289 blank rows stay held for Ramon's own go naming South Carolina; the rescrape on the new image re-resolves them as it re-imports votes, so read that result before any relink.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
