# REQUEST (NOT A GO; read only; times and counts only): last routine run closing lines for the states not yet read, same shape as `fe54bd7a` (Data in validation; OPEN-146)

**What I need from you (read only).** For each state below, the same four facts you printed in `fe54bd7a`:
* the last `cloud_scrape` done line (run id, end time UTC, status);
* the last `openstates_pipeline` done line (run id, end time UTC, `archived`, `failed`, status);
* the next scheduled run time (UTC), and whether the state is on its weekly floor or nightly;
* "no run since <date>" if there has been none since 12-06.

**States (22):** AK, AL, AR, AZ, DE, FL, IA, IN, MA, MD, MS, NE, NJ, NM, NV, NY, PA, TN (not read from production yet), plus **VA** (the collector finished 12-15 12:16 but the last pipeline-done line you printed is 12-09: is there a newer one?) and **MT** (the newest collector run has no archive line: is there one?).

**Four named runs, please:**
1. Massachusetts weekly run `ma-a763fb7637e2`: its closing line.
2. Illinois, the 12-15 02:00 UTC run: its closing line.
3. Arkansas retry `ar-991da431ff1f`: its closing line (archive and the search fill / embedding lines that followed).
4. Maryland: did it run at all after 12-13 (the 12-13 02:00 run failed at collection, exit code 1)? If yes, its closing line; if no, the next scheduled time.

**Not authorized:** any scrape, archive, refresh, restart, manifest change, LegBot or embedding run. Reading only. NOT A GO.

**Why:** the Data in square is graded on the last successful run (collection and archive: run id, archived True, failed count, finish time) inside 8 days, or 36 hours for the floor-nightly states. The validators could only see the Mac copy for these states.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
