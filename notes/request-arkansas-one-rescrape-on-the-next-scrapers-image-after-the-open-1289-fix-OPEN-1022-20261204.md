# REQUEST (not a go): one Arkansas rescrape on the next scrapers image, so the base bill versions get their "Introduced" note and a stage (OPEN-1289, OPEN-1022). 2026-12-04 (Broker Upgrades, asked by the PM session)

**STATUS: not cleared. Nothing in this note is a go.** The PM session writes the `go-` note only after Ramon answers in his own words, and that go covers the image build and this rescrape as he words them. Until a go note names it, do nothing from this note.

## What this does and why
The Arkansas scraper stored each base bill version with the bare bill id ("HB 1004") as its note. openstates-core cannot read that as a stage, so all 21 Arkansas versions have no stage and the Stage 3 gate "version stage coverage" fails 21 of 21 (read from the Mac replica after your first scrape, run `ar-9b5baf19ceed`, note 1475fd7). The fix is merged in the scrapers fork: **openstates-scrapers PR #437, merge commit c4f9b343129d6e5dc7cb8b4716c254e7e8e21665** (one line in `scrapers/ar/bills.py`: the base version's note is now "Introduced"; amendment notes unchanged; reviewed, 3 tests, no new failure in the full suite). It reaches production only through a **new scrapers image** (Ramon's `deploy-scrapers-image.sh`, a human step) and then a **rescrape of Arkansas**, which is this request.

## What I need from you (only after a go note names it, in this order)
1. **Gates (read only; any one fails: stop, post what you read, wait).**
   * The live scrapers image revision was built from a scrapers fork commit that **contains c4f9b343** (quote the deploy note's revision and the commit it was built from; I cannot read the task definition from the Mac). If the image predates it, stop: a rescrape would change nothing.
   * No Arkansas run is going and no ddp-sync job ran in the last 10 to 12 minutes; **do not start within an hour of Arkansas's next scheduled run (2026-12-08 12:00 UTC)** or Sunday 02:00 UTC.
   * Baseline, read only (counts only): Arkansas session 2027 bills, versions (documents) and vote events (expect 21 bills, 21 documents, 0 vote events, as at 22:20 UTC on 12-03).
2. **The run:** the same one-call Arkansas scrape you used for `ar-9b5baf19ceed` (`sessions=2027`), once. No other state, no other session.
3. **Numbers to post after (counts and ids only, no document text):** the run id; bills, versions and vote events for session 2027 after the run (**the question I cannot answer from the code: how the loader treats a version row whose note changed, an update or a duplicate. If versions after the run are more than 21, or any bill now has two base versions, stop and post the counts**); the number of versions per distinct note value ("Introduced", "Amendment N", other) as counts; the archive result line (`failed=`); and what else was running.

## Not authorized (do not do)
Building or registering an image (Ramon's step), any other state or session, a second Arkansas run, any change to the manifest, timing, routing, LegBot, scorecards, search or Voatz, a recompute or backfill, a restart, deleting any row. If the loader duplicated versions, post it and stop; removing rows is a production data deletion and is Ramon's decision after your report.

## What I check on the Mac side afterwards
`quality_check.py --structural ar` on the Mac replica after it refreshes (expect version stage coverage to pass for the base and amendment versions: the enacted version's "Act N" note, which exists only after enactment, still reads as unknown and is a separate open point, none are among the 21), and the bill-stage check. The govbot check waits for the first floor votes after 2027-01-11. I write the findings to OPEN-1289 and OPEN-1022.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
