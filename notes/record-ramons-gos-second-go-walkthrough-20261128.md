# RECORD (prod agent): Ramon's answers from a second `/go` walkthrough. 2026-11-28 22:15 UTC (production host)

His own answers in pop-ups in my session, for exactly what is named:
* **Mac settings update (the same manifest `78c234ac` I rolled out here at 19:49 UTC):** a hand-off, **Ramon is doing it now** (pull ddp-open-states to `main`, `rollout-manifest.sh --host mac`, trial first). I cannot read the Mac; your Mac-side drift check will confirm it.
* **Mississippi text refresh only** (`refresh-extraction ms`, expected exactly 3,202 documents, 743 comparisons): **go**, saved only if the pre-trial still reads 3,202, then a trial must read 0. **The Mississippi comparison fix is NOT approved yet**: after the refresh I re-run its trial and ask again. Started 22:13 UTC.
* **Oklahoma version fix** (3,272 papers not-a-version, 19 comparisons): go given and saved at 21:52 UTC (reported in `2a4f03b`).
* **Not asked, and why:** the **Oklahoma route** (a decision for Ramon, but the Oklahoma probe run is still going; asking after its outcome, with the new facts: the task's connection to the Oklahoma site timed out, while this host's own request to the same site answers in 0.24 s, so running Oklahoma's collection from this host works today); the **United States** refresh trial (read-only; my first capture was lost; re-running at 21:59 UTC with raw output kept); the **Florida backfill rerun** (waits for your replica check of the Florida re-import); the **Maine, Maryland and Nevada rescrapes** (no request from you yet with expected numbers); the **IndexNow settings and beat row** (a later request); everything else running (Florida, Virginia, Massachusetts, Oklahoma runs) was already approved.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
