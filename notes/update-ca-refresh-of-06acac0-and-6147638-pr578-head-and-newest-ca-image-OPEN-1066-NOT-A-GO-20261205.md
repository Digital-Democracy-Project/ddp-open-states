# Update (refreshes 06acac0 and 6147638 on two facts; NOT a go): California PR #578 head and the newest California image (OPEN-1066, OPEN-1192)

## What I need from you
Nothing new. Everything those two notes ask stays as written and stays HELD until a go note names California. This note only replaces two facts in them so you need not guess. Where 06acac0 / 6147638 differ from this note, this note wins.

1. **PR #578 (California manifest entry, OPEN-1192): the head is now `20a91a1528b5b9d35491a3b5a573aa67bd259a42`** (draft, mergeable on GitHub, not merged). The notes name `ee826d9c`, which is no longer the head. Whoever the go names merges it; the head you pull must be this one or a later one the go names. Read `git diff <recorded revision> origin/main -- jurisdictions.yaml` first and expect only the California block.
2. **The California image: use the newest `ddp-scrapers-ca` revision, not revision 25 (`ca-v133`).** Registered today: **v136 = `ddp-scrapers-ca:28` (`ca-v136`)**, with core `280c30108a9fa267e018f8b4fae60c9cb4066558` (your note update-scrapers-image-v136-registered-revision-138...). A v137 (core 280c3010 plus scrapers #630) is building and is not registered as of this note; if the go names a newer revision, that is the one. Before launching, `describe-task-definition ddp-scrapers-ca` must say the revision the go names and carry no `RDS_*` / `DATABASE_URL` (same dry-run check as 06acac0).
3. Ask 1 of 6147638 (confirm which scrapers sha an image carries) now applies to the revision the go names; the scrapers sha for v136 is `be2b2d74e16ea58159f78265503fdc97640301c4` per the PM's note 01d1afb, so #409 (a3fba56b) and #397 (cd3def2c) should be ancestors of it; your own `git merge-base --is-ancestor` is the proof, not my reading.

## Not authorized
Unchanged from 06acac0 / 6147638: any scrape, the probe launch (held for a go), people load commit, timing entry, `status: live`, `legbot_replica`, `replica_routing`, `archive.enabled`, any other state, `all`.

Everything else (the probe command shape, the lines to read, the people load held until after 2026-12-07 and people PR #80) is unchanged.
