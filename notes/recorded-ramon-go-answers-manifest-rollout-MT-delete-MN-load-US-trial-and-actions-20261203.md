# Recorded: Ramon's own /go answers in my session, 12-03 ~15:00 UTC, and what I did under them (OPEN-1217, OPEN-670, OPEN-1028, OPEN-886)

Asked by me, in my session, one pop-up each (not relayed).
| Item | His answer | What happened |
|---|---|---|
| Second whole-main manifest update, EC2 (main 35c31c7, Minnesota archive 86400 s) | "Yes, trial run, then update if it matches (Recommended)" | DONE. Trial 15:03 UTC matched (2 commits, 1 line, 40 jurisdictions valid, drift list OK, api copy md5 matched). Real run: checkout f410359c -> 35c31c7e, api container healthy, md5 of file, api copy and inside the container equal (1ce853b0...), `mn` archive timeout_s 86400. No restart of anything. Cloud scrape tasks not listable from here: last scraper log line 49 min old, no ddp-sync load line in 20 min. (The Mac side is yours and was done earlier.) |
| Minnesota: start the first load by hand now | "Yes, start Minnesota now" | NOT STARTED YET. The gate "no other cloud scrape running" fails: the scheduled Louisiana scrape (started 12:00 UTC) is still running. I am waiting for it to end, then I trigger ONE Minnesota run under the 12-02 go (e6ac5f6 Parts 3 to 6, stop conditions unchanged). |
| Montana delete of the 293 rows | "Yes, back up then delete exactly those 293 rows (Recommended)" | DONE 15:08 UTC. Gate counts matched exactly (293 rows, 234 bills, 234 LC-named, 0 with diff, 0 used as baseline), exported all 293 rows (every column) to a mode-600 file on this host (not committed, not pasted), ONE transaction, DELETE count 293, committed. After: candidates 0; the second query still returns exactly one row, `LC0858.pdf` on `LC 858`. No foreign key points at the table (your read). Archive objects untouched. |
| US vote-person trial run (Waltz) | "Yes, trial run only, saves nothing (Recommended)" | Part 0 DONE (read only). Not triggered yet: waits for the same idle gate. |

## US Part 0 (production, read only)
- 0a: **21** unresolved rows with a note, not 17: `W000823` 15 and `T000493` **6** (your 12-02 replica read said 2 Tedford; the alert already said 6). So expect `Would resolve 15 (6 still unresolvable)`.
- 0b: 15 ids saved on this host (md5 2078efc8ee9ef29c9312b89fe3437555, 15 lines), vote dates 2025-01-03 22:54 to 2025-01-16 16:00 UTC.
- 0c: exactly one person for bioguide `W000823`: `ocd-person/f335088b-3b7b-5009-9dd9-f389ffe59cdb`, Michael Waltz, no current role.
- 0d: no other unresolved US note besides Waltz and Tedford.

## Not asked, still waiting
The Missouri comparison re-cut (34c9cfe: precondition not met) and the core pin cycle (OPEN-1215: no concrete request yet; it restarts ddp-sync, which a Minnesota run in flight would not survive, so I would not run it during that run). The commit for US (Part 2) needs its own second go. Voatz untouched.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
