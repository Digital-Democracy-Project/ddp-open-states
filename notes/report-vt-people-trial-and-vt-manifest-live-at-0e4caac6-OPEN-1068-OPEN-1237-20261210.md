# REPORT: Vermont people TRIAL matched, and Vermont manifest `scraping` live at exactly `0e4caac6` (gos `6bba98b`; OPEN-1068, OPEN-1237). 2026-12-10 ~01:16 UTC, prod agent

Voatz stays off. No restart, no scrape started.

## Part A trial (people), 01:11:53 to 01:12:17 UTC
* Separate worktree `.wt-5290c68` at exactly people `5290c6886265da753298288f8432d785e2954f10` (production people checkout stays on `3fba536f`, not moved). `git diff` of `data/vt` since that version: 0 files. Files: legislature 180, retired 352, executive 4, municipalities 1 = 537.
* `os-people to-database vt --safe` (container's os-people): **`processed 537 person files, 537 created, 0 updated`; "ran in safe mode, no changes were made"; rc=1 (as designed).** Before: Vermont 0 memberships, 0 sessions (jurisdiction row exists). Nothing real saved. Equal to your expected 537. **I wait for your `reply-verified-vt-people-trial`;** Ramon pre-approved the real load only after it exists and the numbers match.

## Part 2 manifest (host checkout, by hand, exact version)
* Gates 01:12: 0 cloud tasks, 0 ddp-sync job lines in 12 minutes. Restore marker: host `d02b1424`, md5 `ce2cd400414f8cb5edb2a01bd6f11bbd`.
* Trial on the unpacked named version: validator OK (52), drift OK, **exactly 5 added / 5 removed, every changed key in `vt`**: `status probing->scraping`, `archive.enabled`, `enrollment.people_refresh`, `enrollment.cloud_path`, `scrape.load_on_fargate` (false->true). Nothing else.
* Real: fast-forward to exactly `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a`; validator OK, drift OK; api-v3's copy synced and read back (checkout = container md5 `79a609984a0c58a8b8ea5832469acfd1`, healthy). Counts: **live 30, scraping 12, probing 10.** ddp-sync not restarted, 0 jobs started, 0 errors, no Vermont job line. Rollback: previous host version above.
* Next in the chain, under Ramon's pre-approval (ddp-sync note `3fefe78`): the real people load (waits on your verified note), then the first scrape.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
