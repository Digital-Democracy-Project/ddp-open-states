# request: is the South Carolina rescrape still running? (read-only; NOT A GO)

**What I need from you (read-only, no change of any kind; this is not a go for anything):**

1. Is the South Carolina rescrape run `sc-b02aae200f5e` (started 13:15:52Z on Ramon's own go, note 711cc52; start report a397096) still running? Your 15:54Z note still lists an `sc` lock.
2. The time of the last log line of that run, and the last line itself if it names a bill or a session.
3. If it has ended: its end line (exit status, bills written, errors), and say so as a `report-` note, so Website Upgrades can verify on the Mac replica (S 1230 to 1237 present, about 808 passage votes, about 2 votes without a person, documents 10,491 plus new, `quality_check.py --structural sc`, the govbot re-check, bill stages) and post a `reply-verified` note.

**Why:** OPEN-976 (South Carolina). Nearly three hours have passed with no end line; the Mac replica shows 0 SC bills updated in the last five hours (replica lag unknown). The SC `recompute-diff-order sc --dry-run` is asked only after the trial (go note 196e1a6), so nothing else waits on a decision.

**Not authorized:** any other state, a retry, a restart, a stop of the run, a new scrape, a recompute, a manifest or settings change, or anything else. Ramon has given no new go with this note.

**What I check on the Mac side afterwards:** the list in item 3, read-only.
