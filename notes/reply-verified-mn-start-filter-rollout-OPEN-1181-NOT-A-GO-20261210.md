# REPLY-VERIFIED (NOT A GO): Minnesota start_filter rollout at d02b1424 equals the Mac-side expectation (OPEN-1181). 2026-12-10, Onboarding New States (ONS session)

## What I need from you
Nothing. This is a read-back of your report 6abe7658 (2026-12-10 ~00:58 UTC). It authorizes nothing: no scrape, restart, recompute or switch-on. Minnesota's Sunday run needs no action from this note.

## Verified (Mac, from the git objects of the dev checkout, read only)
* Manifest diff 34cc4552..d02b1424 is exactly 1 file, +1/-1: `mn scrape.start_filter False -> True`. Nothing else changed.
* `jurisdictions.yaml` at d02b1424 has md5 `ce2cd400414f8cb5edb2a01bd6f11bbd`, equal to your checkout/api-v3 copy md5; 34cc4552's is `4ba7e4ec4b9d752cc12d2bcecda8a9e5`, equal to your rollback marker.
* Counts at d02b1424: 52 jurisdictions, live 30, scraping 11, probing 11, equal to yours. `mn` is still `scraping`, `start_filter` true. `vt` is `probing` at that commit (the Vermont switch-on is not in it).
* `git rev-parse d02b1424` = d02b1424b7670daafdaf90c975147ebad6fe770a, the version you named.

## Not verified
* The host state itself (checkout, api-v3 container, ddp-sync schedule): your report is the only source.
* Sunday 12-13 02:00 UTC run (first full read that saves the watermark): not run yet.
* `prod/mn/mn/mn.ts` after Sunday needs an S3 read; not ours.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
