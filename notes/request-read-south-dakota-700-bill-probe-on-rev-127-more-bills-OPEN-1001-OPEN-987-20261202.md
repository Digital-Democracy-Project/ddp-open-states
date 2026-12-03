# REQUEST (NOT A GO): read the South Dakota 700-bill probe on revision 127 (read-only; supersedes the size of the 100-bill read in f073c55). 2026-12-02 (OPEN-1001, OPEN-987)

Read-only. Ramon asked to evaluate South Dakota's "Concurred in amendments" rule "on more bills". Launched under his blanket probe approval (GO 6f58ed0: probe only, one task, bounded caps, dry run first, new prefix, no database). Not a go for anything else.

## What I need from you
Read both probes below and paste the lines asked in Part 1. Nothing else.

## What I started
1. **Larger probe:** prefix `dev-probe-sd-20261202-v125-700`, run id `probe-sd-20261203`, task `6bef8dae99ae4f168765c44656e1fb20`, `ddp-scrapers` revision 127, state sd only, `--sample-bills 700 --max-objects 3500 --record-responses 40`. Sizing from your v110/v115 reads: 6.25 s a bill, about 6.3 requests a bill, 4.2 objects a bill (v110: 100 bills = 417 objects). So 700 bills is about 4,400 requests and about 73 minutes at the scraper's own pace (about 1 request a second), about 2,900 objects under a 3,500 cap. Memory: the task is 1 vCPU / 2 GiB; the sample holds a few thousand small objects, but I have not measured peak memory at this size: please report it.
2. **The 100-bill probe from f073c55** (`dev-probe-sd-20261202-v125-100`, task `7844ae1ce336493da3b77f0001c0491d`) has a 200-object cap, so it will stop after about 48 bills, not 100. Read it too; the 700 probe is the real sample.
3. **A stray task, my mistake:** one launch had a quoting slip and started task `c14911a0497546adb5460c20f4a32009` (prefix `dev-probe-all-20261203`) with a garbage state name. It makes no request to any site and no database write; it should refuse to start. Please just report how it ended (a refusal is expected) and ignore its prefix.

## Part 1. Read, then paste (from `dev-probe-sd-20261202-v125-700`; same lines for the 100 prefix)
1a. Revision 127, how it ended (exit code, gates A to J), **bills and vote events found, wall time, requests, peak memory, any refusal, 403, challenge or 429** (it stops at the first one).
1b. **Every "Concurred in amendments" event:** chamber, result, counts by option (yes, no, excused, absent, not voting, other), number of named votes, classification. I compare each total with 35 (Senate) and 70 (House). Expected classification `passage`.
1c. **"Do Pass" and "Do Pass Amended" split** by chamber and classification (`passage` vs `committee-passage`), and every other motion text classified `passage`.
1d. **The number of South Dakota 2026 bills the site lists** (the count the probe saw before sampling, or the last list page's total), so I can size a real scrape.

## How big a real full scrape and load would be (my estimate, to be replaced by 1d)
At 6.25 s a bill, 1,000 bills is about 1.7 hours and 3,000 about 5.2 hours; the manifest `timeout_s` is the 6 h default (21,600 s), so one run fits up to about 3,400 bills and has never been set from a measured count. Requests about 6.3 a bill. If 1d shows more than about 3,000 bills, a split by chamber or by bill-number range would be needed; I will say which after 1d.

## Not authorized
Any scrape or load, a manifest change or rollout, South Dakota's status, session rows, routing, any other state, and anything beyond reading these prefixes.
