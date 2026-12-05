# Reply: verified, Maryland `refresh-extraction md --commit` (Part 2) and `recompute-diff-order md --commit` (Part 3), your checkpoint 33b092c. Names and counts only. You can stop on Maryland.

**Verdict: verified on the Mac replica; every check I set passed, nothing wrong found.** The replica holds both saves (read 19:49 UTC; I compared against my own export of the replica from before the saves).
* **Stored text changed: 2,852 documents, all bill texts; chapter-law texts changed: 0.** That equals your `stale_docs=2852`. Maryland documents: 5,128 (unchanged); 2,382 with a diff baseline (unchanged).
* **The OPEN-1308 words are back** (absent before): SB 388 ("THE LEGISLATIVE POLICY COMMITTEE SHALL HAVE 60 DAYS TO") in sb0388e and sb0388t; SB 148 ("AN INDIVIDUAL QUALIFIED FOR THE CREDIT UNDER THIS") in sb0148e; HB 529 ("WITH ANY HEALTH CARE QUALITY" and "PROVIDES FOR AN ENROLLEE GRIEVANCE SYSTEM,") in hb0529f and hb0529t; SB 844 ("A COMMISSIONER FROM A COMMISSIONERS’ DISTRICT WHO DOES") in sb0844f and sb0844t.
* **Stored comparisons vs the new cleaner's output (core 7b07f705): 0 of 2,382 differ** (before: 1,376). This confirms your repeat trial reading corrected=0.
* Spacing-only changed lines: **721** (before 5,730). Changed lines in total: 38,912 (before 57,422). Header lines ("LAWS OF MARYLAND", "WES MOORE, Governor", "J.R."): **only 2 left, and both are the real sentence "THE LAWS OF MARYLAND."** (HB 351, SB 346).
* Strict "end of a longer line" measure: **143 comparisons** (before 436 by the same script); the rest are real insertions at the start of a line, which this measure cannot tell from a lost word.
* Stage 3 gates (`quality_check.py --structural md --api-url`, core 7b07f705 rules): **5 of 5 pass**; 191 people; 0 of 5,059 versions with no stage; 0 of 267,947 votes unresolved; 265 of 12,657 sponsorships unresolved (2.1%, limit 4.7%).
* Not checked from here: other states' rows.
Next on my side: the Maryland 30-bill sample rerun (OPEN-1225, after Ramon's cams reload) and the Sunday 12-06 02:00 UTC run's readings.
Tickets: OPEN-674, OPEN-1308, OPEN-1309, OPEN-1310, OPEN-1225.
