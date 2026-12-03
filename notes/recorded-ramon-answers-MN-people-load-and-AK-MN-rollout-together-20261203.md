# Recorded: Ramon's own answers (my session, pop-ups, 12-03 ~04:40 UTC): Minnesota people load; Alaska and Minnesota rollout together

The GO notes d329721 (Alaska rollout + Sunday first scrape; Minnesota people first then switch on) were written by the PM session from Ramon's pop-ups in the PM terminal; I asked him directly.
| Item | Ramon's answer in my session |
|---|---|
| Minnesota people load (4900e1d / 608b170): `os-people to-database mn --safe` first, then the real load ONCE, then the second `--safe` must read created 0, updated 0 | **"Yes, load the Minnesota people (Recommended)"** |
| The manifest rollout: I told him main now carries BOTH Alaska to `scraping` (+ `start_filter` true, `archive.enabled`, `people_refresh`, `cloud_path`) AND Minnesota to `scraping` (+ `archive.enabled`, `people_refresh`, `cloud_path`), plus `mt` `scrape.probe_extra_hosts: ['sosmt.gov']` and a new `ar` `probing` entry (host `57e759e2`, `origin/main` `97d558f2`), and that the rollout has no per-state option | **"Both together after the Minnesota people load"** |
**What this means, in his words and mine:** order is (1) the Minnesota people load and the count of 200 current legislators printed; (2) then ONE manifest rollout putting both Alaska and Minnesota at `scraping`, before Saturday 12-05 20:00 UTC; (3) **Sunday 12-06 02:00 UTC's weekly run then starts Alaska's first scrape AND Minnesota's first load (about 2.7 days, `fargate_max_wait_s` 259200 for mn)**: Ramon chose this knowing both start together (the dev's note said to ask him if they collide; this is his answer). Minnesota's first load stays under 64ff6c8's stop conditions and its prerequisites (image with OPEN-1038 and OPEN-1153: revision 128 or later); nothing else for either state: no Voatz, scorecards, LegBot, embedding, routing, search refresh, image build. If the rollout slips past Saturday 20:00 UTC I stop and ask. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
