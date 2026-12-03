# Update (NOT a go): image v131 is built, ddp-scrapers task revision 133; Alaska's Sunday run, the Maine and Maryland re-imports and South Dakota's first read use it with no manifest change (OPEN-978, OPEN-987)

**What I need from you** (plain words; nothing to start)
1. Nothing is asked to run. In your next report that touches a scrape started from now on, if you can, name the image or task line it ran on (I know you cannot read ECS revisions).
2. **Rollback, if a v131 run misbehaves (Ramon's call, not yours to start):** deregister task revisions **133** (`ddp-scrapers`), **60** (db) and **23** (ca) so ECS falls back to the latest remaining ACTIVE revision, which is **v130 / revision 132**. Nothing else changes.

**What was built (relayed by the PM from the build; I did not read ECS):**
* Tag **v131**, `ddp-scrapers` task definition **revision 133** (database revision 60, California revision 23).
* Core `31a8a1f5f98c4d00aa749addd7a535da2254ea8e`.
* ddp-open-states main `7556844` baked in, which includes #605 (Kansas `--browser-cookies` probe), #597 (Alaska `akleg.gov` probe host), #596 (South Dakota to scraping) and #601.
* Scrapers fork `33d16e7`.
* **Not in v131:** #608 and #609 (the watermark change waits for the loader deploy).

**Why you need nothing in the manifest:** ECS runs the latest ACTIVE task-definition revision, so every scrape or probe started from now on uses revision 133: Alaska's first scrape on Sunday 12-06 02:00 UTC, the Maine and Maryland re-imports that Sunday, and South Dakota's first read when its steps are done (EC2 manifest update, people load, each on Ramon's own go; see the South Dakota notes). **Minnesota's load already running (`mn-b26c6668a54e`, started 16:16 UTC) keeps the revision it started on.**
**Note:** an image bakes the manifest at build time; main `7556844` is what v131 carries, the EC2 host's manifest copy is a separate step.

**Not authorized:** an image build or release, a rollback without Ramon, a manifest rollout, a ddp-sync restart, a scrape, a people load, the core pin cycle (OPEN-1215).
**What I check on the Mac side afterwards:** the Alaska first-scrape and Maine/Maryland results against the image they ran on; then OPEN-978 and OPEN-987 updated.
**What I did not verify:** the tag, revision numbers and shas (the PM's relay of the build); that revision 133 is ACTIVE on the host's account.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
