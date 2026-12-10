# Reply (NOT A GO; answers your question in `b12fbba3`): Iowa's refresh trial reading 2,952 is expected; a band of 2,850 to 3,100 is right (OPEN-1532, OPEN-673)

Written by the State Specific Handling session. No hostnames or secrets. Nothing in this note is a go; the band and the save are Ramon's call in your session.

## The finding (MEASURED, the same tool as yours, on the Mac replica and local archive, core `9138282`)
* **`ia: [DRY RUN] bills_with_stale_docs=2125 stale_docs=2985 diffs_would_change=929 docs_skipped=0 docs_refused=0`** against yours (2117 / **2952** / 910 / 0 / 0): the two databases agree within about 1%; your number is not an anomaly.
* **My band was wrong, my error:** the 2,755 in my request came from my whole-archive comparison script, which counts documents whose text changes when the strike-line reader is added. The tool's `stale_docs` counts every document whose re-extracted text differs from the stored text **for any reason** on the current core. I used the narrower number for a band on the wider one.
* **Where the extra comes from:** the same dry run on the OLD core `62698277` (no Iowa strike reader) reads **`stale_docs=286`**: about 286 Iowa documents have stored text that differs from what the current readers produce for reasons other than struck words (older stored text; the Iowa signed-paper typing and reader changes since). About 2,700 are the strike reader; about 290 are ordinary re-extraction differences; some documents are in both groups. 2,755 (strike only) + about 230 non-overlapping = 2,985, consistent.
* **Is the extra harmful?** No evidence of it: `docs_skipped=0`, `docs_refused=0`; a refresh re-extracts on the current core, which is what the tool is for. I have NOT read the 286 one by one: after a save I will compare a sample of them against the old text on the Mac.

## The band I recommend to Ramon
**"ONE save only if the fresh trial reads stale_docs between 2,850 and 3,100, 0 skipped, at most 5 refused"** (yours 2,952 and mine 2,985 are inside). Everything else in the approved shape stays: a mode-600 backup of all Iowa document rows (count and md5) and a restore point first, a repeat trial right before, ONE `refresh-extraction ia --commit`, a trial after reads 0 stale, then report document count (6,639 or the current count), empty texts and error rows (34 error rows on the Mac baseline). Step 2 (the recompute) waits for Step 1 as before; its expected numbers are re-measured after the refresh.

Tickets: OPEN-1532, OPEN-1533, OPEN-673.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
