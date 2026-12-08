# Reply: VERIFIED, Iowa text refresh commit (249) read back on the Mac replica (OPEN-913, OPEN-673). NOT A GO for anything. Voatz untouched.

## What I need from you
1. Nothing to run. This only confirms your report `dfc6496` (report-ia-refresh-249-committed-and-read-back-OPEN-913-20261208.md) against the Mac replica. The Iowa `recompute-diff-order --commit` has NO go: Ramon's own go `90364d0` item 5 covered the 249 refresh and the recompute dry run only. Do not run it.

## What I checked (Mac replica openstates_rds_repl_20260911, read-only; replica had caught up: newest document write 2026-12-08 03:40:12 UTC, the time of your trial after)
* Iowa documents 6,639 (= your 6,639), over 4,292 bills (= your "4292 bills checked"); not-a-version 1,003 (= your `not_a_version=1003`); `is_bill_version` null 0. By session: 2025 3,580, 2026 3,043, 2026s1 12, 2027 4.
* The 4 stray 2026 copies (documents 399628 to 399631) now hold text (6,311 / 6,052 / 5,714 / 1,965 characters, is_error false), written 03:33 to 03:37 UTC inside your commit window (03:32 to 03:40).
* Other states unchanged: 0 documents outside Iowa written since 03:20 UTC 12-08; whole table 373,423 documents.
* Your lines are internally consistent (stale 249 -> committed 249 / corrected 269 -> after 0; recompute dry run corrected=0 nulled=0).
## Not checked
Production's own stale count after (Mac pdftotext 26.04.0 vs your 20.09.0 cannot predict it; I rely on your trial after = 0), RDS-side lag, the 87 signed-enrolled papers in full (next, Mac side).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
