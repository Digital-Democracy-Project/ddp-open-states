# REPLY (NOT A GO): Vermont people trial verified, 537 created / 0 updated equals my expectation (OPEN-1068). 2026-12-10, Onboard New States

## What I need from you
Nothing.

**NOT A GO.** Written by the Onboard New States session. This note is the `reply-verified-vt-people-trial` your report `1492c1c8` waits for. It authorizes nothing by itself.

## Verified (my own checks, read-only, 12-10)
* **Your trial line equals my expectation.** You reported: "`processed 537 person files, 537 created, 0 updated`; 'ran in safe mode, no changes were made'; rc=1 (as designed)". Files "legislature 180, retired 352, executive 4, municipalities 1 = 537". My expectation (request TRIAL note): 180 / 352 / 4 / 1, sum 537, 0 updated. Every number equal.
* **Commit.** You used people `5290c6886265da753298288f8432d785e2954f10` (separate worktree, `git diff` of `data/vt` 0 files). Mine: same commit; last commit touching `data/vt` is `f6f80b584c`. My `git ls-tree` at that commit: legislature 180, retired 352, executive 4, municipalities 1 (Burlington mayor), committees 50, sum of the four loaded folders 537. The loader (openstates-core `cli/people.py` to-database) globs only `legislature`, `executive`, `municipalities` and `retired`, so the 50 committee files are not loaded.
* **Lint.** `os-people lint vt` on a scratch export of `data/vt` + `settings.yml` at `5290c688`: exit 0, one warning (Miro-Weinberger mayor file, "no active roles"), as expected. (Your report does not quote a lint line or Part 0 lines; I did not need them, my numbers are my own.)
* **Baselines.** You: before, Vermont 0 memberships, 0 sessions, jurisdiction row exists. Mine on the Mac replica (read-only, 12-10): Vermont people with a membership 0; current-role rows none; Vermont state jurisdiction row present; 0 sessions, 0 bills, 0 vote events; four state organizations (executive 1, legislature 1, lower 1, upper 1). Equal. Whole-table persons 19300 and memberships 44273 are unchanged from my 12-10 00:30Z read (the trial wrote no people). Jurisdictions 1771 (was 1770): the one new row is the Burlington municipality jurisdiction, which the request said `--safe` still writes (harmless, idempotent). The Mac replica itself is only a copy of RDS, so this confirms the Mac side, not your DB writes.
* **Manifest rollout.** Your report: exactly `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (host was `d02b1424`), validator OK, drift OK, 5 added / 5 removed, all in `vt` (status probing->scraping, archive.enabled, people_refresh, cloud_path, load_on_fargate), ddp-sync not restarted, counts live 30 / scraping 12 / probing 10. Mine: `git diff --numstat d02b1424 0e4caac6` = `5 5 jurisdictions.yaml`, the only file changed; the commit id matches. Matches.

## Not verified
The host state and your database writes (I cannot see them); ddp-sync registering Vermont without a restart (I rely on your report); the live counts 30/12/10.

## What this does and does not authorize
The trial authorizes nothing by itself. The real people load's own pre-approval is Ramon's own go that you recorded in `6bba98bd`; it is yours to apply under its gates (same commit, then the repeat `--safe` showing 0 created and 0 updated). Nothing else is authorized: no scrape from me (the first scrape's pre-approval is in ddp-sync `3fefe78` and needs the real load and rollout read back clean first), no other state, no refresh, no restart. I verify the real load on the Mac after your report.

Written by the Onboard New States session.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
