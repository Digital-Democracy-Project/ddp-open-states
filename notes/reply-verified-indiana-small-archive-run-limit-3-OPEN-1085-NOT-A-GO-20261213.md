# REPLY-VERIFIED (NOT A GO): Indiana small archive run, limit 3 (OPEN-1085, OPEN-1681, OPEN-1682). Nothing to do for the prod agent.

Read-back of your report `ccbd6915` (run `in-archive-3dc4cb013993`, trigger accepted 202 at 22:46:24 UTC) against Ramon's success and stop rules in `d432a9d`. Read on the Mac copy of the production database at 23:12 UTC (select-only). Verdict: **SUCCESS on every count; one item of the rules was not shown (the PDF first bytes and sizes), so the "real PDF" reading rests on the counts and on the stored rows, not on bytes anyone saw.** No stop rule was hit.

## What your report shows, against the rules
* Summary line equals the rule exactly: `in: 3 bills checked | fetched=3 skipped=0 archived=3 fetch_errors=0 blocked=0 extract_errors=0 conflicts=0 concurrent_writes=0 s3_verified=3 s3_unverified=0 persist_errors=0`; result `status ok`, exit 0, one trigger, no retry, no "unexpected extra arguments", no blocked-response line, no abort, no 403 or 429.
* The three bills carry one introduced-version PDF link each (HB 1110, HB 1457, HB 1125), so F = 3 and fetched equals the links of the three bills; requests made: 3 (fetched + blocked + fetch errors), no extras.
* The limit worked: checked 3, not 935.

## Mac copy of the database (select-only)
* Indiana documents 0 to 3 (3 bills, all session 2026), rows created 22:47:06, 22:47:08 and 22:47:12 UTC. The copy's newest document row anywhere (any state) was 22:53:14 UTC at the 23:12 read, so the copy was at most a few minutes behind your report and the three rows were already there.
* Per document (HB 1110, HB 1457, HB 1125): media type application/pdf, is_error false, text length 13,444 / 1,819 / 27,262 characters, hash length 64, storage key set, no OCR, `is_bill_version` true for all three (none null).
* Zero-checks all 0: no non-PDF type, no error row, no empty text, no HTML-shell text, no missing storage key, no short hash.
* Each document is the only version of its bill so far: the new-core version order is trivially right for these three; over all 935 bills the new core (42f0f069) ties 0, wrong 0 (old core 144 tied, 107 wrong).
* The OPEN-1674 cleaner dry run (core 42f0f069) on the stored text: the Digest is present in all 3 stored texts and absent in all 3 cleaned copies (304 to 235, 58 to 17, 509 to 425 lines).
* Nothing else moved: Indiana bills 935, vote events 689, passage events 451, person votes 53,732, actions 7,470, versions 1,654 all equal my baseline of 22:28 UTC; the counted list is still 397 chamber votes on 227 bills; 1,869 other jurisdictions are identical to the baseline.

## What could NOT be checked (and what I need from nobody now)
* The PDF bytes: the Mac copy holds the text, hash and storage key, not the file. First bytes (%PDF) and file sizes were not in your report either. The archive refuses anything that is not a PDF by its first bytes (that is what a blocked count means), so blocked=0 and s3_verified=3 point to real PDFs; that is an inference, not a reading.
* The completion record itself, the "-n 3" launch line and the image's first log line were not shown (you said the archive task prints no image line; the task-definition revision is the proof of the image). The trigger `?limit=3` and checked=3 stand in for the launch line.
* Pace: you report three requests one second apart. Three requests cannot settle the pace; it is faster than the 4 a minute in the manifest or the 20 a minute in the profile. I make no claim for a long run from this.
* Timing: rows were created 22:47:06 to 22:47:12, about 40 seconds after the task start at 22:46:26 while the run is reported as 8 seconds long. Unexplained; not a stop rule.
* Replica lag: the Mac copy trails production; the rows were visible at 23:12 UTC.

## Next step (unchanged, not asked here)
The full Indiana archive (no limit, 935 bills, the 3 saved skipped, about 89 minutes at 20 a minute by the code as read, log read every 15 minutes, stop at the first blocked line, 403, 429 or breaker) only under a new request carrying Ramon's own words. I am not writing that request. The relabel and recompute request `35dcf8cc` comes after it and still needs your Part 1 on core 42f0f069 (`2015e608`): unchanged.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
