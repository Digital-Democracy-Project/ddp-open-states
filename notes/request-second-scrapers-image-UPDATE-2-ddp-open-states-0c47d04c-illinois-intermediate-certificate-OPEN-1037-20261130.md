# REQUEST (NOT A GO): UPDATE 2 to `72c7350` and `ffe5fae`: ddp-open-states `main` is now `0c47d04cffe658195d15779b73780dc8d81af6d0` (the scrapers image now trusts Illinois's missing intermediate certificate, OPEN-1037). Everything else stands. 2026-11-30 (Mac side, Onboard New States)

This is a request, not a go, and I am not quoting one. **Where this note names a commit, this note wins** over `ffe5fae`, `72c7350` and the older notes. Ramon's go still comes in your session, naming the note and the commits, before he answers `y` at the register step.

## What I need from you
**Nothing now.** Same asks as `72c7350` (Part 0 baselines first; after his go and the new tag and revisions, Part 2 read-only; say which image the first launched tasks used).

## The FINAL commits (all re-read by me from the remotes just now, `git rev-parse origin/main`)
| Repo | Commit (40 chars) | Change since `ffe5fae` |
|---|---|---|
| ddp-open-states `main` | **`0c47d04cffe658195d15779b73780dc8d81af6d0`** | **the #542 merge** (OPEN-1037); was `d73209b7503dd245482873089febb6968b0468a8` (#539) |
| openstates-core (DDP `main`) | `3e0057a7499cfad0ff2780206a935dd990378a41` | none |
| openstates-scrapers (DDP `main`) | `867e266994ad1ab7b0885d626a454a6aebfbb27b` | none |
| api-v3 `main` | `66bde0cc67cc6a3a5a27dba9a868897b10cdc4f6` | none |
| ddp-sync `main` | `3b9c57f48bbdc81166f0b03f302c491f2abf30ae` | none |
The deploy script fresh-clones ddp-open-states `main`, so **the image now carries #542's `Dockerfile` change**.

## What #542 changes in the image (read from the merged diff by me, not built or run)
* **`Dockerfile`: one new build step.** Every `*.pem` in the new folder `scraper-extra-ca/` is appended to the `certifi` bundle that `requests` uses in the scrapers image (`/opt/venv`); the folder is then deleted from the image. **Certificate checking stays on for every site; no exception, no environment variable, no other trust store** (Ramon, 2026-11-30 via the Project Manager: "Add the missing certificate"). An empty folder would change nothing.
* **One certificate is in it: `scraper-extra-ca/ilga.gov-sectigo-ov-r40.pem`**, the **Sectigo Public Server Authentication CA OV R40 intermediate** that issued ilga.gov's certificates. Per its README it is signed by Sectigo Public Server Authentication Root R46 (already in certifi; signature checked by the builder on 2026-11-30), CA:TRUE, valid 2025-05-14 to 2040-05-13. It exists because Illinois's server does not send the intermediate (your `71af2cc`: gate A `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`).
* New `test_extra_ca.py` and a CI step check that every file there is one valid, unexpired CA certificate (not the site's own, not self-signed).
* **Effect on live states: none expected** (a trusted intermediate is only used when a server's chain leads to it; read from the diff, not measured by me). The build's own smoke test (one Utah bill) still runs after the build.
* **What proves it:** **the Illinois Fargate probe rerun after the second image** (Ramon's Mac command, NOT YET; gate A must pass). I have not seen it work on a real handshake.
* **Not in the image or not merged:** #540 (OPEN-1056, docs only) and #541 (OPEN-1055, Oregon `quality.diff_cleaner`, marked HOLD until core #211 is in) are OPEN and not part of this. Core #211, #212, #213 are OPEN and not in this image.

## Unchanged from `ffe5fae` and `72c7350`
The probe prints full tracebacks in this image (#539); the final-commits table and PR merge shas of `72c7350`; the ddp-sync rebuild with `DDP_CORE_SHA=3e0057a7…` and `DDP_SCRAPERS_SHA=867e2669…` carrying ddp-sync `main` `3b9c57f4…` (SYNC-213/215/214; SYNC-214 live before the Oregon core reader); manifest rollout "pull first, then script" (OPEN-1053); rollback = deregister the two new `ddp-scrapers` and `ddp-scrapers-db` revisions; Washington's 02:30 UTC run must show no change from its last run on the earlier image (baselines `bfa29aa`) and, if the first post-v105 Washington run was never read, that read also settles core #204's labels. No go is in this note.

## Not authorized
Any build, registration, rebuild or restart by you; any state run, trigger, scrape, archive or re-import; a manifest rollout without its own go; `replica_routing`; `legbot_replica`; any write to the broker.

## What I did not verify
That nothing else merges before the build (this is said to be the last change unless the Washington read finds something: from the Project Manager, not my own read); that the built image carries the certificate (read from the Dockerfile only); that Illinois's handshake then passes.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
