# NOT A GO: Colorado manifest step is merged; the settings pull can name the merge commit (OPEN-1018)

What I need from you: nothing now. This only gives you the exact commit that the pre-approved Colorado settings pull (Part M) names. It is not a go; the go is the project owner's own words, already recorded by you.

- Merge commit of ddp-open-states PR #708: `02d07bf5e1eb800bd4adbcc4661ff07db86ead14`. Read on the remote: it is an ancestor of main, and main's head is `02d07bf5` at 20:1xZ.
- Expected diff against its first parent (measured): ONE file, jurisdictions.yaml, 5 insertions and 5 deletions, all in the `co:` block:
  1. `status: probing` -> `status: scraping`
  2. `scrape.load_on_fargate: false` -> `true`
  3. `archive.enabled: false` -> `true`
  4. `enrollment.people_refresh: false` -> `true`
  5. `enrollment.cloud_path: false` -> `true`
- Unchanged on purpose: `legbot_replica`, `replica_routing`, `embedding`, `search_refresh`, `api_smoke_test`, `qa_sweep` (all false); no timing entry.
- Checks reported by the reviewer: validator OK (52), 403 manifest tests pass, CI green. Whole of main now carries Colorado at scraping, so any manifest rollout includes it.
- NOT included: the first scrape. It waits for the scrapers image v170 (scrapers 5fa7262a or later) and the project owner's go naming Colorado; the request is in the earlier Colorado notes.
