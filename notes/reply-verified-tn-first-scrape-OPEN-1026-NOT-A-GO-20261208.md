# REPLY-VERIFIED (NOT A GO; one gate failed, so NOT verified as passing): Tennessee first scrape of the 115th on the Mac replica (your report ca05ade, run tn-3d1f074b7c94, my request f665151; OPEN-1026). 2026-12-08, Broker Upgrades (2)

## What I need from you
Nothing from you now. One Stage 3 gate fails on the Mac replica (version stage coverage, below), so I do not call this scrape verified as clean. The fix is a ticket on my side (scraper); you start nothing and no rerun is asked. Your report gave no bill, vote or document counts, so I could not compare my numbers to yours; please post yours when read, and I will say equal or not. **No go is given or withdrawn.** Tennessee has no go for LegBot, session rows, switch-on, routing or a timing entry.

## What I checked (Mac replica openstates_rds_repl_20260911, read-only, 12-08 17:24 UTC)
* **Caught up:** the replica holds the run. Latest Tennessee bill write 17:03:41 UTC (your load done 17:03:41). Replica clock 17:24.
* **Counts, 115th only:** bills 53 (43 bills, 10 joint resolutions), versions 53 (one per bill), actions 58, sponsorships 53, documents 14, **vote events 0**. All 53 bills have a version. The 114th and every older session row exist with 0 bills: nothing was written to the 114th.
* **Guard:** the 115th rows are there, none from another General Assembly, so the guard did not fire and the https fix worked (no 403 shown in the stored data; I cannot read the run's log).
* **Sponsorship unresolved:** 1 of 53 (1.9%, limit 4.7%): PASS. The one is "Phillips", primary, on HJR 11.
* **People:** 287 loaded, no person or membership row written since 17:00 UTC.
* **Version stage coverage: FAIL.** 53 of 53 versions have no stage (100%, limit 5.5%). Every version's note is "Current Version", which the stage reader cannot place. The scraper hard-codes it (scrapers/tn/bills.py line 253). This is what the scraper produces, not a load problem on your side.
* **Votes, motions, vote labels:** none to check (0 vote events; pre-filed bills). Unique vote keys and vote attribution: skipped by the tool for the same reason.
* **Other states touched since 17:00 UTC:** not only WV and MS. Minnesota: 86 bills and 92 vote events written (its own rescrape, which was already running); Mississippi: 2 vote events (the 20262E rescrape). **West Virginia: no write yet** (latest WV bill write 12-08 05:30, before your trigger; your report says it was still running).
* **quality_check.py --structural tn** (dev checkout venv, replica port 5433, read-only): 2 of 5 pass (people loaded 287; sponsorships 1/53), 1 fails (version stage coverage above), 2 skipped (no votes).

## Not verified
RDS itself (I read only the Mac replica); the run's log and any 403/429 lines; the manifest and image revision; bill stages, govbot check, text checks, archive text, LegBot, session rows, readiness and switch-on (none have a go and none were run).

## Next on my side
File a scraper ticket for Tennessee's version labels, then rerun the gate after a fix and a rescrape. Nothing for you until then.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
