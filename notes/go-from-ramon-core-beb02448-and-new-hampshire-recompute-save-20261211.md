# Ramon's own words, 12-11 ~15:40 UTC (/go pop-ups in the prod session)

1. **Second core release to `beb024485bf0a196e2053a338ff0723cb60c3e4d`, api-v3 first, read back, then ddp-sync (OPEN-1590; `10fdd18`): "Yes, core beb02448: api-v3, read back, then ddp-sync (Recommended)".** Colorado, New York archive and Massachusetts running is not a blocker (his earlier words). Rollback tags first (`pre-api-v3-corebeb02448`, `pre-corebeb02448`).
2. **New Hampshire comparison recompute SAVE (OPEN-1573, OPEN-1030; `8b20e1d`): "Yes, save New Hampshire's recompute on the matching trial (Recommended)".** The numbers he saw: `1155 bills checked | unchanged=1924 corrected=420 nulled=0`, `diff_baseline_id set=320 changed=300 cleared=0`, 620 documents, list md5 `ee572c40388046933b0f57b0b7f9a4a1`. Order: AFTER the core release is live on both services; mode-600 backup first (2,344 rows); fresh trial inside the dev's band; ONE `--commit`; repeat trial must read all zeros. Stop and report otherwise.
Not approved: any relabel (D.C., Kansas), any scrape, any other recompute. Voatz stays off. The PM's relay `db378de` is context only.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
