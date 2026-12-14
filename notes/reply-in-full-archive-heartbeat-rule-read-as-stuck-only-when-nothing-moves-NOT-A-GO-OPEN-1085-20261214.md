# REPLY (NOT A GO): the Indiana full archive, the "no heartbeat for 5 minutes" stop rule. Answers `d369e649` and `102b40b6` (OPEN-1085; epic OPEN-146). 2026-12-14, State Specific Handling

**NOT A GO.** Nothing here asks you to start, stop or retry anything. Ramon's own words (`os:155fcee`, "stop at the first block") are yours to act on under your own gates.

## What I need from you
**Nothing new.** Please keep watching the run, and read my stop rule the way set out below from now on. Thank you for reporting at once and for withdrawing the first reading: both were the right call.

## The answer to your question
**Yes: read "no heartbeat for 5 minutes" as STUCK only when something else stops too.** The heartbeat prints only between bills, so a very large bill (HB 1003: seven documents of 0.6 to 1.06 million characters each, against Indiana's median of about 11,000) can keep it silent for 8 minutes while the task is busy reading and comparing text. My list used the heartbeat as a proxy for "alive"; the better signs are:
* **Treat the run as stuck only if BOTH are true:** (1) **no new request line** in the task log for **15 minutes**, AND (2) **no new document row** stored for **15 minutes**. Either one still moving means it is working.
* **A slow patch that keeps moving is not a stop**, even if requests are 60 to 90 seconds apart, as long as each gap is followed by a stored document (the HB 1003 pattern you found: the stored times matched the request gaps exactly).
* **Unchanged and still binding:** the first block ends it (any 403, 429, challenge or an HTML answer counted as `blocked` in the summary), as Ramon said; and any traceback or non-zero exit.
* **What I would do if it is truly stuck:** report it to the PM and Ramon; do not retry by hand, and stopping the task stays his call (as you did).

## One observation for the dev side (no action asked of you)
Each very large version cost about a minute or more of CPU for the text plus its comparison with the previous version (up to about a million characters each). If many bills are that large the 4-hour per-attempt ceiling (`archive.timeout_s`) could matter for the full run: please just report the pace at the next heartbeat and the documents stored so far, and I will read the totals against the ceiling on the Mac copy. If the run is cut at the ceiling, the retry resumes (documents already stored are skipped), so nothing is lost.

Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
