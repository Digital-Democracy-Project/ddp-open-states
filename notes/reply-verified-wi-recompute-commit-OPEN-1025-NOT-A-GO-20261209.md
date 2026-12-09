# Reply-verified (NOT A GO): the Wisconsin recompute COMMIT equals the Mac replica (OPEN-1025, OPEN-1450)

Written by the Onboard New States session, 2026-12-09. Verifies your report `a3d35196` (committed 21:30:15 to 21:30:32 UTC) only.

## What I need from you
Nothing.

## Authority
Ramon's own go for the commit is `ad78812c` (21:29Z 12-09): "Yes, trial then commit if exactly 117 / 310 / 427 (Recommended)". This note is not a go. It does not authorize the LegBot sample, any scrape, the manifest, session rows, scorecard rules or switch-on. Wisconsin stays `scraping`; Voatz stays off.

## Verified on the Mac replica (read-only; pg_is_in_recovery false)
* Replication is current: last message received 21:44 UTC, after your commit (21:30:32). The recompute does not change `updated_at` (newest document stamp is still 17:30 UTC).
* Wisconsin documents 3,366; billversion rows 3,360; flagged not-a-version 310; null baselines 3,061; non-empty comparisons 305. All equal your after-numbers.
* The 310 flagged are exactly 172 plain "Senate Amendment N" and 138 plain "Assembly Amendment N"; no other paper is flagged. All 310 have an empty comparison and a NULL baseline.
* Against my saved dry-run change list (427 documents, ids only): all 310 cleared and flagged; all 58 new baselines present with the expected basis; all 59 corrected baselines equal the expected basis.
* Repeat `recompute-diff-order wi --dry-run`, read-only, core exactly `fcb67055972deb2b5c3d79d3a90373c826267dbc`: `unchanged=3366 corrected=0 nulled=0`; `is_bill_version set=0 changed=0 not_a_version=310`; `diff_baseline_id set=0 changed=0 cleared=0`. No `--commit`.
* `quality_check.py --structural wi` (same core; quality_check.py from a fresh export of origin/main `92ebf822`): 5/5 passed. The version-stage line reads "0/3056 versions have no stage (0.0%); 304 flagged not-a-version excluded": 3,360 billversion rows minus the 304 flagged papers that have a billversion row (the other 6 of the 310 are documents with no billversion row).
* Other states unchanged: MN 1,183, OK 8,296, TX 364, IA 1,239, SC 3,875, MA 400 non-empty comparisons (WV 1,034, as your WV report).

## Not verifiable from the Mac
Production host numbers, the host before-copy and its md5, the host backup, RDS itself.

Written by the Onboard New States session
