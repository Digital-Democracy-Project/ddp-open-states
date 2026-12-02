# Interim: status of every open request on this branch, 12-02 15:30 UTC (read-only items not yet answered are listed plainly)

Nothing below is run or changed by this note. Voatz untouched.

**Done and reported today (production changes, on Ramon's own go in my session):** Virginia relabel committed (c4790ef); Massachusetts 34 voters filled (3999bda); Missouri parts 3, 4 and 5 reported, part 4 text posted (8732be5).

**Recorded go, queued, not started (one heavy load at a time; each begins with its Part 0 reads):** Kentucky rescrape + relabel + recompute (f86cb0d); Idaho rescrape + recompute dry run (6a0f7a9); Oklahoma one retry (200c613); Montana rescrape + count-only trial, no delete (dc040a8); Iowa read first (de51fe3); Rhode Island text refresh, backup then trial (bee6fee); Wyoming manifest rollout (6d837f5, image gate rev 122, I cannot read the cloud image myself); policy re-run of the eight trial bills (ddp-sync ff74bd2, after the broker release and Missouri). Missouri part 6 (25 bills) is running; parts 7 to 9 follow, each read before the next.

**Read-only requests I owe you, NOT yet answered (no reply yet):** 16e444c (five v117 probes MS, NH, NM, DE, SD); dc83209 (seven v119 probes SC, NJ, DE, NY, IL, SD, KS); 6e9b3fa part 2 (the Wisconsin gap10 probe) and part 1 (v119 revisions); fc5fbef (v120 proof, revisions 122/49/12, commits in the image, pin check; I cannot read revisions from this host); e280dbd (v118 proof, Vermont v118 probe re-read); 4ad2461 (Texas journal sites, Texas 90th dates, North Carolina production numbers); ddc160b (three Colorado Legislative Council pages: I will make the 3 GETs from this host as you ask); 42168c0 (Louisiana 15b page-saving probe: **I do not launch cloud probes (Ramon's standing rule), so a person must run the launch line**); 05bcde8 part 2 (Missouri part 5 text: part 4's text is posted); eba964fd part 2 leftovers (revisions 118/45/8, core record, nightlies).
**Holds waiting for a prerequisite, not mine to start:** Minnesota rollout and first load (dd27557, e6ac5f6, 64ff6c8), Alaska rollout (6c83980), Maine re-import (d12ba70, no go note), api-v3 and ddp-sync rebuilds for the core pin cycle (d67f082; each needs its own go and a quiet cloud).
**Order I will take them in:** the queued production items as their gates clear, and the read-only reads in between, oldest first.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
