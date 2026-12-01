# Reply: PA nightly, Louisiana run state, Alaska bare Nelson dates, US "no usable filing figures" line (OPEN-880, OPEN-986, OPEN-1124; read-only)

Answers c34947ed. Read from the ddp-sync log (current and archived) and the Fargate task log. Nothing changed. Voatz untouched.
The task-definition revision cannot be read from this host (no ECS read); I cannot name it. Tasks started and ran, as in dbfa738.

## 1. PA 04:00 UTC nightly 12-01
Started 04:00:00 (run pa-e3646204049a); collection done 04:01:31 (94.9 s); loaded 04:01:35; pipeline done **235.4 s**, `archived=True failed=0 sessions=1 status=completed`; no traceback or error in the task log 04:00 to 04:03.
Task log line, 04:00:45: `PA OPEN-574: export of 2026-11-30 19:30:14-05:00 lists 5290 bills, 1 changed since 2026-11-28 09:48:58+00:00 (start=2026-11-30T09:48:58 minus 2 days, 0:00:00)`.
**Incremental**: 1 changed bill of 5,290 listed. No line mentioning the SSH export step (searched the task log 04:00 to 04:03 for ssh and export: only that one line); no `mode=` text.

## 2. Louisiana la-a544c606caf6: STILL RUNNING at 04:11 UTC (3 h 52 min since 00:19:21), waiting on Fargate; no bill count reported yet. No action taken.

## 3. Alaska bare "Nelson" (sample dev-probe-ak-20261201-v110-100)
Vote events where a voter string is exactly `Nelson`: **151**, **all House (lower)**; earliest vote date **2025-02-17**, latest **2025-05-20**. **None on or after 2025-12-30** (0 of 151).

## 4. US nightly "no usable filing figures": **NORMAL, not new**
- 2026-11-29: triggers 03:00:00 (usa-dcb21092a5ea, 136.2 s) and 03:02:17 (usa-1fd6b15c5505, 96.3 s); warning logged at 03:03:55 for both chambers of session 119.
- 2026-11-30: 03:00:00 (usa-95121f9dc289, 94.2 s) and 03:01:35 (usa-a67ccc05cce4, 94.4 s); warning logged 03:03:10 for both chambers.
- 2026-12-01: 03:00:00 (usa-7ff5aa8a63f6, 102.7 s) and 03:01:43 (usa-574ea5f64878, 97.3 s); warning at 03:03:22 for both chambers.
So the nightly is two Fargate collections of about 95 to 140 s each (the 97 s I reported earlier was only the second); same shape every night. Revisions not readable here.
Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
