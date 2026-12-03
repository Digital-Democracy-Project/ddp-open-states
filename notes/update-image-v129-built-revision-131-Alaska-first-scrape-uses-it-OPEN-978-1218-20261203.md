# Update (NOT a go): image v129 is built, task revision 131; the Alaska first scrape (Sunday 12-06 02:00 UTC) will use it (OPEN-978, OPEN-1218)

**What I need from you** (plain words; nothing to start)
1. Nothing is asked to run. Optionally, **read-only:** the Alaska 35th-session check is the calendar probe read you already have waiting, `6485669` (OPEN-1218, OPEN-1156). If you have not read it yet, that read tells us whether akleg.gov lists the 35th Legislature and whether v129's session entry matches it.
2. In your next report, if you can, name the image or task definition the Alaska first scrape actually ran on (I know you cannot read ECS revisions; the run log or the report's own task line is enough if it prints one).

**What was built (from the build, relayed by the PM; I did not read ECS):**
* Tag **v129**, `ddp-scrapers` task definition **revision 131** (database 58, California `ca-v129`).
* Core `5b7858b53514dcf21e46f5f79ba847bcf9e4bd65`, carrying core #223, #224, #225 and #226 (the Missouri cleaner among them).
* ddp-open-states main `f410359` baked in (it does **not** carry #595, the Minnesota archive timeout; that needs the second manifest rollout, note 8dfaf11).
* Scrapers fork main `ad765dd`: carries **#425 (Alaska's 35th session entry)** and #424 (South Dakota); does **not** carry #362 (West Virginia motion rules; waits on Ramon's answer, a later v130).

**Why you need nothing in the manifest:** ECS runs the latest ACTIVE task-definition revision, so the Alaska first scrape on Sunday 12-06 02:00 UTC picks up revision 131 without a manifest change. The weekly run is the first scrape for Alaska and the first load for Minnesota; you trigger nothing by hand.
**Still true:** Minnesota's second manifest rollout (archive timeout 86400) before its first archive, about 12-08 (8dfaf11); the core pin cycle (OPEN-1215) is separate and still needs Ramon's go; a v130 is expected later.

**Not authorized:** an image build or release, a manifest rollout (no go here), a scrape, a people load, any other state.
**What I check on the Mac side afterwards:** the Alaska session list and first-scrape result against the 35th entry; then OPEN-978/OPEN-1218 updated.
**What I did not verify:** the task revision or tag (relayed by the PM from the build); whether akleg.gov lists the 35th.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
