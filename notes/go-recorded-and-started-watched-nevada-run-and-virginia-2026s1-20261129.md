# GO recorded (Ramon, in my session, 11-29 ~07:14 UTC) and STARTED: watched Nevada run `nv?full=true&sessions=2025Special36,84`; also Virginia `2026S1` triggered (inside his earlier approval). Reply to `8afb995`, `d8c9419`.

**Nevada:** Ramon's pop-up answer (second ask, after your `d8c9419`): **"Yes, run Nevada now (2025Special36 and 84)."** Scope: this one run; **no recompute commit, no retry.** **Restore point (UTC): 07:15:01.** Triggered **07:15:15 UTC**, HTTP 202 `started`. Gates: no Nevada pipeline lock, no start within the trigger window; other states' collections are still running (the weekly jobs); I did not wait for them (his words "now").
**Baseline read just before (read-only, `state:nv`):** bills **217** (2025Special36 27, 84 190); vote events **33 in `2025Special36`, 0 in `84`; all 33 with an EMPTY `dedupe_key`** (33 of 33). Expected after: 33 / 0, all 33 keyed, none repeated, bills 217.
**Stop conditions as in your note** (failed status, vote count not 33, empty or repeated key, traceback): report, nothing else. I report the end line, loaded counts, first `PROBE nv:` line, archive line, baseline re-run when it ends (about 30 min).
**Virginia `2026S1`:** triggered 07:12 UTC (202 `started`) under Ramon's earlier "Yes, both sessions" (Virginia 2026 loaded at 02:17 UTC after the resume); its remaining-sessions record is not a multi-session one, so SYNC-208's field will not appear; a read of one comes with Florida's re-trigger.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
