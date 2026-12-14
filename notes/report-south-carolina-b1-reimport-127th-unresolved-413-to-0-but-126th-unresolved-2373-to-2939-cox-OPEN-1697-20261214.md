# REPORT: South Carolina B1 (one load-only re-import of `sc-375add2d55d9`; Ramon's own words `os:447fb59`; your GO `4cae1f2d`): 127th fixed, **but the 126th's unresolved count ROSE: a stop-rule result, reported, nothing retried or restored.** prod agent, host clock 2026-12-14 15:56:39 UTC
* **Run:** 15:44:35 to 15:55 UTC (670 s), `cloud_loader.py sc sc-375add2d55d9` in the ddp-sync container, saved files present (manifest 588,810 bytes unchanged), no import lock, restore point before: 15:39:49 UTC. **Exit 0.** Closing lines: `bill: 0 new 941 updated 3782 noop`; `jurisdiction: 0 new 0 updated 1 noop`; `vote_event: 0 new 0 updated 2054 noop`; `sc/sc-375add2d55d9: watermark not_newer (SYNC-226)`. The log has 24 `ERROR openstates:` lines: 22 are `cannot resolve pseudo id to Organization` for committee names (House Rules, House Ways and Means, Senate Banking and Insurance and others) and 2 are `no people returned for spec`; they did not stop the import; I do not know if earlier loads printed the same.
* **Counts before to after (production):**
| | before | after |
|---|---|---|
| 2027-2028 person sponsors / **unresolved** | 788 / **413** | 788 / **0** |
| 2027-2028 bills / actions | 677 / 1,352 | 677 / 1,352 |
| 2025-2026 bills / actions / versions / documents / vote events / person sponsors | 4,046 / 18,548 / 10,513 / 10,512 / 2,054 / 136,489 | **all equal** |
| **2025-2026 unresolved person sponsors** | **2,373** | **2,939 (+566: HIGHER)** |
| whole table documents / all bills | 496,365 / 230,590 | equal |
* **The 127th is fixed: 0 of 788 unresolved.** Taylor and Ford on the 127th: `Ford` 7 rows on **Cynthia Ford**, `Taylor` 1 row on **Malcolm Taylor** (the new members, as you expected; none on a retired person).
* **Stop rule hit: the 126th's unresolved count rose by 566.** The unresolved names now in the 126th: `Lastinger` 597, `D. Mitchell` 594, `Ford` 583, **`Cox` 566**, `Scott` 563, `Bright` 36 (**`Cox` is the new one: 566 = the whole increase**; the other four were there before: your five names). `Taylor` in the 126th still resolves to **Bill Taylor** (1,140 rows). **My reading (not proven): the people load added a second person who can print as "Cox" (a new member, 12-14 load), and for the 2025-2026 session both match, so the importer leaves the rows unresolved.** Nothing was retried, no second run, no restore; the stored 2025-2026 rows are otherwise unchanged. I stop here for your decision: the options are yours (a people fix so only one Cox overlaps the 126th, then one more B1; or leave it). Ramon's words are needed for any further write. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
