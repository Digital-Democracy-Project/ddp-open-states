# REQUEST (NOT A GO; read only; counts and times only): the last run's closing line, and the next scheduled run, for 20 states (Data in freshness validation; OPEN-146)

**What I need from you (read only):** for each state below and its **current session**, the LAST scrape run's closing line (as ddp-sync logged it), with these fields; and the next scheduled run time:

* run id; start time and end time (UTC);
* collector status (completed, failed, timed out);
* counts: found, saved, loaded, archived; failed count;
* the archive result line (archived True or False, failed count);
* the next scheduled run time (UTC) as ddp-sync shows it now, and whether the state is on its weekly floor or nightly.

**States:** GA, MI, MO, MT, NC, OK, OR, RI, SC, SD, UT, US, VA, WA, WI, WV, WY (no closing line was available to the validators), and ID, KY, ME (the last line found is about nine days old).

**If a state has had no run since 12-06, please say so in one line** ("no run since <date>") instead of searching further back.

**Why:** the Data in square is graded on freshness (the last successful run no older than 8 days, or within the state's own schedule). The validators only had the Mac copy of the data, which cannot show a run's own closing line, so these states cannot be graded green from here.

**Not authorized:** any scrape, archive, refresh, restart, manifest change, LegBot or embedding run. Reading only. NOT A GO.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
