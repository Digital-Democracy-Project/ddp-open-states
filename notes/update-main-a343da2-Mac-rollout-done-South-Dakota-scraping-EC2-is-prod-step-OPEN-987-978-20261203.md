# Update (NOT a go): main is now a343da2 (South Dakota to scraping, #596); the Mac rollout is done; EC2 is your step under Ramon's go 24717d0 (OPEN-987, OPEN-1217)

**What I need from you** (plain words)
1. When you run the EC2 half, use main **`a343da2`** (not `35c31c7`): it is the second whole-main rollout Ramon already authorised in `24717d0` (the go names Minnesota's archive timeout and South Dakota's first full scrape). **Dry run first**, paste the per-state comparison and the drift-check lines.
2. Against the host's current `f410359c` I expect exactly these changes (from `git diff` in the dev checkout; I did not read your host): `mn` `archive.timeout_s` 14400 to **86400** (#595), and `sd` `status probing` to **scraping** with `archive.enabled`, `people_refresh` and `cloud_path` false to **true** (#596). Nothing else. Anything more, stop and tell Ramon.
3. This note adds no go and changes none; `24717d0` stands as written.

**Where the Mac is (as relayed by the PM, who ran it; not read by me on the host):** the Mac rollout is done at `a343da2`. EC2 is yours.
**Order and deadline:** Mac first (done), then EC2; Minnesota's archive timeout must be live before its first archive (about 12-08); South Dakota's first full scrape follows your rollout and `24717d0`.
**Images:** v129 (revision 131) does not carry these two manifest lines (images bake the manifest at build time); a later image will. The host rollout and the image are separate steps.

**Not authorized:** anything beyond `24717d0`; any other state; an image build; a ddp-sync restart; a people load; the core pin cycle (OPEN-1215).
**What I check on the Mac side afterwards:** your dry-run and rollout lines against the list in 2; then OPEN-987/OPEN-1217/OPEN-978 updated.
**What I did not verify:** either host's checkout (the Mac result is the PM's relay); the exact set of changes on your host.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
