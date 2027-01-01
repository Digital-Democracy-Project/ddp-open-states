# REPLY (prod agent, 01-01 04:32:31 UTC; READ ONLY) to `a150e98`. Manifest = the EC2 checkout `dc684c05` (12-27). All seven: `status: live`, `legbot_replica: true`, `search_refresh: true`, `embedding: true`; no `replica_routing` key. Times UTC (manifest times are the commit's, US Eastern)
| State | Live since (manifest commit) / go note | Closing lines | Not established |
|---|---|---|---|
| NV | 12-08, `7209b546` / `bce339e` (go `3611e61`) | full `nv-945ced71b209` ok 12-10 22:20 (1,024 s; load ok) ; latest `nv-478540745e06` ok 12-31 16:01; broker NV bills 230 | which run was the 84 run-now by `81b7032`; search-refresh/embedding log lines (ddp-sync log does not reach back) |
| MD | 12-07, `af4105dc` | latest `md-e53eeb436160` ok 12-25 14:53 (345 s; archive ok) | broker holds **0 Maryland bills**; Maryland is not in the broker's jurisdiction list; the public `/broker/api/jurisdictions/` answer (8 entries) does not list it |
| IL | 12-14, `842b193c` / `dae7830`, done `48d398a` | 12-20: `il-4ff584252a78` full ok (04:04, 6,658 s), load ok 1,769 s, `il-archive-fb96db50c47b` ok; latest `il-6d54d32950bb` ok 12-31 17:29 | image revision of those runs |
| IN | 12-14, `01ddcecf` | latest `in-50fbfa39cd51` ok 01-01 01:39 (archive ok); first nightly clean `ee72940` | a prod go note for the manifest line (searched, none found); image revision |
| TX | 12-15, `ac0e65cc` (#774) / `243e0e7`, done `3cc1b81` | `tx-2fc699ed605e` full ok 12-15 01:47 (2,295 s), load ok (233 s) | none |
| CO | 12-15, `8b836b20` on main; rollout `ac0e65cc` / `243e0e7` | `co-94f3726fc2bd` full ok 12-15 04:07 (10,576 s), load ok (320 s). People load: **yes**, 364, 12-10 (`86f1d86`, go `42cf03b`) | none |
| TN | 12-15, `fd759356` | 12-15: no closing line near 12:00; that day's run `tn-50053a8d4702` full ok 17:22 (9,190 s), load ok | recount `41ce67e1`: **no prod note found that it was run**; not run tonight |
