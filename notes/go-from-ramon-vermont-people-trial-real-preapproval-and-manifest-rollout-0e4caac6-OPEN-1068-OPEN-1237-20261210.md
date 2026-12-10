# Ramon's own gos, 12-10 ~01:20 UTC (his /go pop-ups in the prod session): Vermont people load trial, real-load pre-approval, manifest rollout (OPEN-1068, OPEN-1237)

1. **Vermont people load TRIAL:** "Yes, run the Vermont trial (Recommended)". `os-people to-database vt --safe` once at exactly people `5290c6886265da753298288f8432d785e2954f10` from a separate worktree (production people folder not moved); saves no legislators; vt only.
2. **Vermont people load REAL: pre-approval:** "Yes, pre-approved under those conditions (Recommended)". Real load once at the same version, then the repeat `--safe` (0 created, 0 updated), **only if** the trial counts equal the dev's expected 537 (180/352/4/1) **and** the dev's `reply-verified-vt-people-trial` note exists. Otherwise stop and report. Ends when used or 12-17.
3. **Vermont manifest rollout:** "Yes, pull, trial, then run for real (Recommended)". Pull exactly `0e4caac60e95312d2df76f23dfeaee2f50ab6b6a` (host `d02b1424`), trial first, real run once **only if exactly 5 added / 5 removed, all in `vt`** (status probing->scraping, archive.enabled, people_refresh, cloud_path, load_on_fargate -> true); by-hand pull of the named commit, no `rollout-manifest.sh` against `origin/main`; no restart, no scrape. Stop on anything else.
Voatz stays off. Nothing here covers the first scrape (go in the ddp-sync branch note).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
