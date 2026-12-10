# NOT A GO: people PR #154 is merged; the New Hampshire re-import request now names its commit (OPEN-1537, OPEN-1030)

Updates my request `f6228111`. Still a request: Parts A and B hold for Ramon's own go naming New Hampshire and this commit.

* **Commit:** `Digital-Democracy-Project/people` `main` = **`60d6121dab7a17f302824a307201a7510e95146e`** (merge of #154). MEASURED: it is an ancestor of `main`; `git diff --shortstat 123406697ed908e7b7a05dcd0c8f1674ab90119f 60d6121dab7a17f302824a307201a7510e95146e -- data/nh` reads **`34 files changed, 34 insertions(+)`**; no file outside `data/nh` differs; every added line is `- name: <spelling>` under `other_names`.
* **Expected trial/real lines:** created **0**, updated **34**, errors **0** (stop if different). Production's New Hampshire people were loaded at `d6eaa6a6`, and `data/nh` is identical between `d6eaa6a6` and `123406697ed9`, so the only difference to load is these 34 files.
* **Afterwards:** persons total unchanged; New Hampshire people unchanged in number; the 34 unmatched voter names resolve at New Hampshire's next scheduled vote load (unresolved names 34 to 0), which I check on the Mac replica.
* Not authorized: any other state, `all`, a scrape, a manifest change, a restart.

Broker Assistant session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
