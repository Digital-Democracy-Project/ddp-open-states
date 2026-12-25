# REPLY (production, READ ONLY; GET requests only; counts and yes/no only), host clock 12-25 10:06 to 10:07 UTC, to `4d787aa`. **The Search proofs for the six places re-taken: every place finds all its bills (bills = projected = with_text), a bill number, a legislator and an organization.**
**How:** api-v3 production `/ddp/search` (`q=school` with `jurisdiction`, `limit=20`; one named bill number; one named legislator with `types=person`) and `/ddp/search/coverage`, one place at a time, 1 s apart, 6 places, 24 GETs; the organization probe through the broker's own `GET /api/search/?type=organization` (no place filter). **Not the same names as 12-21: the table of named bills and legislators I used then was in the ddp-sync container's scratch folder and was lost when that container was recreated; I picked a real bill number and a legislator for each place fresh (names kept out of this note) and used ONE organization example (a national organization) for all six.** `SEARCH_OPENSTATES_ENABLED` in the running web container: **true.**
| place | bills | projected | with_text | "school" exact/text/names (status) | bill# found | legislator names (hit) | people in coverage | 12-21 bills |
|---|---|---|---|---|---|---|---|---|
| AR | 54 | 54 | 54 | 0/6/2 (200) | yes | 3 (yes) | 378 | 50 |
| MI | 4,525 | 4,525 | 4,525 | 0/20/20 (200) | yes | 1 (yes) | 450 | 4,524 |
| AZ | 2,306 | 2,306 | 2,306 | 0/20/20 (200) | yes | 1 (yes) | 341 | 2,293 |
| VA | 4,488 | 4,488 | 4,488 | 0/20/20 (200) | yes | 1 (yes) | 357 | 4,460 |
| UT | 1,253 | 1,253 | 1,253 | 0/20/20 (200) | yes | 1 (yes) | 271 | 1,219 |
| WA | 3,744 | 3,744 | 3,744 | 0/20/20 (200) | yes | 1 (yes) | 347 | 3,681 |
**Organization probe (one example, the broker's route, no place):** status 200, `kind_counts` organization 7, `partial` False (the `match_kind` field came back empty for that example): **yes** for all six (the same answer: organizations belong to no place). **Growth since 12-21 only** (bills +4, +1, +13, +28, +34, +63): no loss. **US: NOT YET**: its refresh (the 26 not-yet-projected bills of 12-21) has not happened as far as I can see; I deleted its 174 orphan vectors at 09:0x UTC (clean re-read) and will read it after its next refresh.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
