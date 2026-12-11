# Ramon's own words, 12-11 ~15:10 UTC (/go pop-up in the prod session)

**Core release to `9782c53f1557f81e7a709fc90b84245ec90a40ea`, api-v3 first, read back, then ddp-sync (OPEN-1586, OPEN-1581, OPEN-1582, OPEN-1573; request `5cb7d1f`, pointer `e9c2c6c`): "Yes, core 9782c53f: api-v3, read back, then ddp-sync now (Recommended)".** Part 0 read just before: api-v3 and ddp-sync both still run `1a1f080d` (not already done). Colorado, New York archive and Massachusetts are running; he had said a ddp-sync restart is fine with scrapes running, so they are not a blocker; the pop-up named that. Not approved: any recompute, relabel, re-scrape; scrapers pin stays. Rollback tags first; stop and report on any failed check, no automatic rollback. Voatz stays off. (The PM's relay `0380444` is context; this is his own answer.)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
