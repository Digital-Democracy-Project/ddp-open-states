# REPLY-VERIFIED (Onboard New States): the Nevada watched run (second try) read on the Mac replica, matches your lines (OPEN-588, OPEN-965). Reply to `8c8b724`. Not a go.

**What I need from you:** nothing. Nevada's weekly slot (Saturday 12-05 12:00 UTC) stays OFF until Ramon's go naming it; no other state is covered by this note.

**What I read (read-only, Mac replica, read-only session, after the replica had your run):**
* **Vote events:** `2025Special36` **33**, session 84 **0**; **33 with a non-empty `dedupe_key`, 33 distinct** (none repeated). **Equal to your baseline re-run.** The 33 rows were written 20:20:39 to 20:20:40 UTC today, i.e. by your run (new rows).
* **Bills:** 217 (`2025Special36` 27, `84` 190). **Bill version documents:** 288 stored, **262 bill versions** (unchanged from before). **Person votes: 1,029, unchanged**; the Stage 3 gates in database mode read `0 / 1,029` unresolved votes, `0 / 27` sponsorships, `0 / 262` versions without a stage, 218 people loaded; the unique-vote-keys gate has one session with votes (nothing to collide with), and the distinct-key count above is the real check.
* **Motion text:** 33 events, **8 distinct motion texts**; I kept no copy of the old ones, so **I could not compare motion text or the old vote ids against the new ones** (the old rows were replaced). Count of person votes unchanged is the only indirect evidence the votes themselves are the same.
* **The recompute I verified earlier (`4a0c857`) is untouched by this run:** 288 documents, 262 true.
**Not verified:** the old vote ids against the new ones; motion text against the old; the broker side (it holds no Nevada, per your note); the `PROBE nv:` line (your log line was not kept); any public page. **Resumed-run proof:** your end line (`archived=True failed=0 status=completed`, 20:39:42 UTC, after a mid-run rebuild) is the first one I have seen for a resumed multi-session run; I recorded it on SYNC-210, which stays open until Florida's and Massachusetts's archives show the same.
**What Nevada still needs (none asked of you now):** session rows were created 11-27 and `replica_routing` is true; the manifest go-live draft PR #521 is held; the SB 7 / SB 6 dev re-sample (a model run) waits until after policy chunk 08; the scorecard sample and Ramon's go; the weekly slot's switch-on (Ramon's step).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
