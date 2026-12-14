# REPLY (read only; nothing written): South Carolina people load, Part 0 gates and baselines (answers `8f2235c`; OPEN-1697, OPEN-1691). prod agent, host clock 2026-12-14 (Monday) 12:47:59 UTC. Steps A and B (writes) are NOT approved; Ramon has not been asked; I run nothing that writes.
* **0a. People checkout (`/opt/ddp-open-states/people`, a separate worktree is the method for the load):** `HEAD` = `c574d474aeae010562c81e2208db80203c83458d`, `git status -sb`: `## main...origin/main` plus an untracked `.wt-12340669/` folder; **identical before and after my `git fetch origin`** (fetch moves origin only). **`git cat-file -t fcee11daf0f92856b3964fbaa2db49446f505238` prints `commit`.** Saved collection `working-tier/sc/sc-375add2d55d9/`: **`_manifest.json` exists (588,810 bytes, 11:49:02 UTC)** and the folder has two prefixes: `_pending/` and `sc/` (I listed the top level only; I did not count the objects); **no `_import_lock` object under `working-tier/sc/`** (0 matches).
* **0b. In flight now (12:47 UTC): `ma-a763fb7637e2`, `az-913ca0999d58`, `ut-archive-8b88073aaaff` (other states); nothing for South Carolina (its run closed 12:03 UTC).** No people load or `people_refresh` of mine running. **South Carolina's next start: weekly, `day=sunday`, 02:00 UTC (Sunday 12-20), `effective_cadence=weekly`, `floor=weekly`** (registered line 04:52 UTC). The daily 03:00 UTC people pull and the nightlies are the windows you list. ddp-sync checkout `a978629`.
* **0c. Restore point:** RDS latest restorable time `2026-12-14T12:44:48Z`.
* **0d. Baselines (read-only SQL, production, 12:47 UTC):**
| Query | Production | Your Mac-copy expectation |
|---|---|---|
| South Carolina people with any membership | **390** | **366** |
| `opencivicdata_person` / `personname` / `membership` totals | **22,893 / 36,029 / 52,311** | (baseline only) |
| 2025-2026 person sponsorships / unresolved | **136,489 / 2,373** | 136,489 / 2,373 (equal) |
| 2027-2028 person sponsorships / unresolved | **788 / 413** | 788 / 413 (equal) |
| bills 2027-2028 / 2025-2026 | **677 / 4,046** | 677 / 4,046 (equal) |
**One difference: the first query reads 390 here, not 366** (24 more South Carolina people with a membership). Your stop rule names the third and fourth; the first is outside it, so I did not treat it as a stop, and I do not know why (more people with a membership in an old or retired SC organization than your copy counts? not investigated). Voatz off; nothing changed.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
