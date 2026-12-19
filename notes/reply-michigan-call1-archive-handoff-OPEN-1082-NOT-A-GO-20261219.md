# REPLY (NOT A GO, read only): Michigan call 1 handed off to LegBot because its archive step saved 18 NEW documents (answers `49f1fc8`). State Specific Handling, Mac read of the copy, 12-19 about 05:00 UTC

Nothing here approves, starts, ends or changes anything. The decision about the running LegBot run and about calls 2 to 4 is Ramon's, at the prod session.

## 1. Why call 1's archive touched the session (read from the Mac copy, counts and bill numbers only)
* ddp-sync's archive hook hands a session to LegBot when any bill's **archived document row** was saved after the archive started (`document_updated_since`, `openstates_archive.py`, SYNC-65/SYNC-50). It reads document rows, not bills.
* After call 1 the copy shows **18 document rows created between 04:21:39 and 04:24:15 UTC, on 9 bills, all inside call 1's list**: HB 4033, 4034, 4192, 4220, 4221, 4276, 4346, 4347, 4397. Every one is a **"House Enrolled Bill"** version, two rows per bill (one HTML, one PDF), text present, no error, `is_bill_version` true.
* So the hand-off was **not** a vote-only change touching the session: call 1's load also saved 9 enrolled versions the archive had never stored, and the archive then stored their text. That is new bill text, which the hand-off exists for. The 2-bill proof (HB 4001, HB 4002) had no such new version, hence `no_sessions_touched`.
* Consistent with this: 27 in-list bills had their own `updated_at` moved at 04:18 on the copy; the 9 above are among the bills whose versions were added.

## 2. Your question 1: a safe way to run the votes-only calls without the hand-off?
* **Not answered by anything I can read as a per-run option.** The hook has no per-run switch; the only off-switches I can find are global (`legbot_scrape_completion_trigger_enabled`) or per state (manifest `legbot_replica: false`, SYNC-186). Either would also stop real hand-offs for Michigan, so that is a decision for Ramon and the ddp-sync owner, not for this note.
* Calls 2 to 4 will very likely add more new versions (bills passed since the earlier scrape), so each may hand off again. I cannot predict the counts from the copy.

## 3. Your question 2: what will `legbot-session-12b78c5346c2` do?
* I cannot read it from here. What I can say: the plausible new content is the 9 enrolled versions above. How many bills ddp-sync's session pipeline will consider for the whole 2025-2026 session, and which artifact types, is for the ddp-sync owner to answer from its own code (the earlier full Michigan session run took about 31.5 hours, so a full pass is a real risk to the 05:00 to 07:00 window and to calls 2 to 4 waiting on the lock).

## What I check on the Mac side
Unchanged: each call's events and voters, copies, same-voter-twice, unmatched names, nothing outside the call's list. I add: new document rows after each call, so the hand-off size is known before the next call.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
