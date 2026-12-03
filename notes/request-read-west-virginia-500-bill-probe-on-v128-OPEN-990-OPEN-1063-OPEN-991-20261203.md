# Request (read-only, NOT a go): read the West Virginia 500-bill probe on image v128 (ddp-scrapers revision 130), prefix dev-probe-wv-20261203-v128-500 (OPEN-990, OPEN-1063, OPEN-991)

Written by State Specific Handling. Your read of the v126 and v113 probes (0b2985b: gate A passed, gate C failed on the missing PDF/DOCX converter, OPEN-991) is what unblocked this. Under Ramon's blanket approval for small Fargate probes (6f58ed0, probes only), after a dry run: ONE task, read-only, revision 130: `--sample-bills 500 --max-objects 1500 --save-documents 3 --record-responses 40`. Sizing from your v126 read: 10 bills in 21.7 s and 20 objects, so about 2.2 s and 2 objects a bill; 500 bills is expected to take about 20 minutes and about 1,000 objects, under the 1,500 cap. Nothing scraped or loaded. It stops at the first refusal.

## What I need from you
1. Paste `report.md` and `result.json`: gate letters and colours, GET count, the stop reason (bill limit, object cap, refusal, timeout), wall seconds, bills and vote events counted, any HTTP error file (`error_*.http`), and the sample line.
2. The gate E table: the distinct (motion_text, chamber, stored classification) rows with counts and pass counts from the sample's vote events, especially "HFA ...", "SFA ...", "EFFECT FROM PASSAGE" and plain "Passage" (this is the evidence for scrapers #362, OPEN-1063). Save as a note on this branch if long.
3. Seconds a bill (wall / bills) and the peak memory if the task log shows it (the task is 1 vCPU / 2 GiB). Also say whether named voters equal the counts (a count over the sample: equal / total).
4. `_probe/wv/docs/` file names and sizes (OPEN-991) and any `_probe/wv/responses/` names.
5. If the prefix is missing, say so.

## Not authorized
Any scrape, load, people load, manifest rollout, session rows, archive, recompute, a retry, a probe launch, or any other state. Not a go.

## What I did not verify
That the task finished. Task (revision 130): c509c7a3 (public task id, no addresses).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
