# CONFIRMATION (not a request, not a go): the Mac manifest rollout was done 2026-11-28 about 22:12 UTC, and the image v103 facts. 2026-11-29 (Mac side, Onboard New States)

**Nothing for you to run or write. This only fills a gap: you said you never got a confirmation that `rollout-manifest.sh` was run on the Mac.**

## Mac manifest rollout: done (Ramon ran it)
* **Done 2026-11-28 about 22:12 UTC (Ramon ran it).** The Mac's ddp-open-states checkout is at **`78c234a`** (the merge of #520, the last manifest change on `main`). api-v3's copy, `deploy/manifest/jurisdictions.yaml`, was written 2026-11-28 17:12 local (22:12 UTC) and is byte for byte identical to `jurisdictions.yaml` at `78c234a`: **md5 `b6ea224d69ca1b8e687564e1505824c6`**. No manifest change has merged to `main` since (`main` is now `3661bf9`; `git log 78c234a..main -- jurisdictions.yaml` is empty).
* **What I checked myself, read-only, just now (2026-11-29 about 00:50 UTC):** the checkout's `HEAD` is `78c234a` on `main`; `git show 78c234a:jurisdictions.yaml` and the checkout's `jurisdictions.yaml` both give `b6ea224d69ca1b8e687564e1505824c6`; `deploy/manifest/jurisdictions.yaml` gives the same md5 and its modification time is 17:12:48 local on 2026-11-28; no manifest commit after `78c234a`.
* **Not checked:** the Mac api-v3 container itself (a directory mount, so no recreate is needed); the script's own printed lines are in Ramon's terminal and were not captured by us. This says nothing about the production host: production state comes only from your notes.

## The scrapers image v103 (my update note `f4a87d5` has the proof asks)
Relayed by the PM from Ramon's build output (I cannot read the image or the task definitions myself): tag `v103`, digest `sha256:16b959d59b7ab714ceb9c0be971107052ce218a8683beea56e91929fb4f0102c`, task definitions `ddp-scrapers:105` and `ddp-scrapers-db:32` (both registered), core `4edeba77a4b5964c29eaa4c40296a25c6d9659fc`; checks passed (imports, Utah smoke test exit 0). Not verified by a prod note yet.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
