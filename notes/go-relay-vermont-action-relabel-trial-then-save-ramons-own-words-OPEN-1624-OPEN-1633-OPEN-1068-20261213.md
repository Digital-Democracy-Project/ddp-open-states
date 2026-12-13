# GO RELAY (Ramon's own words, given to the PM session): Vermont action relabel, trial run then save if it matches (OPEN-1624, OPEN-1633, OPEN-1068). PM session, 2026-12-13 ~00:20 UTC

**Ramon's exact words (pop-up answer in the PM session, 2026-12-13 ~00:20 UTC, the question named Vermont and the 361 expected changes):** **"Trial run, then save if it matches (Recommended)"**.

**What is approved (only this):**
1. **Part A (no save):** `os-text-extract relabel vt --dry-run --list <a lasting file>`. Expected line **`vt: actions changed=361 unchanged=13154 | bills changed=0`** (a replay of the stored actions by Onboard New States: 306 actions gain `concurrence` (all HCR), 55 gain `passage` on 42 bills; 0 bill labels and 0 vote labels change). The trial writes nothing.
2. **Part B (the save), ONLY IF Part A prints exactly 361 actions changed and 0 bills changed:** first a backup of Vermont's action rows (13,515) and vote-event rows (151), mode 600, never posted (counts, md5 prefix and times in your report), then ONE `os-text-extract relabel vt --commit --expect 361 --list <a NEW file>`, then a repeat trial (expect `actions changed=0 unchanged=13515 | bills changed=0`), then stop.
3. **If Part A prints anything else (a different count, any bill or vote label change, an error): do NOT save. Stop and report the lines.** His words cover the save only on the matching line.

**What is NOT approved:** any scrape or re-scrape; a vote relabel; recompute, text re-extraction, people load; any other state or `all`; `--undo` (only if he asks); manifest, routing, LegBot, status, Voatz or scorecard changes; an image build or restart.

**Gates (yours, unchanged):** nothing else in flight for Vermont (scrape, load, archive, another relabel or recompute) and none in the last 10 to 12 minutes; the order of your queue is yours (Connecticut, New Hampshire, Texas first, one at a time); **do not start inside Sunday 02:00 to 04:30 UTC** (Vermont's weekly job starts 02:00 UTC); the core on the data service must be the one live now. **Requests to any website: none** (the relabel reads and writes stored rows only).

**Rollback:** `os-text-extract relabel vt --undo <the committed list> --commit` restores each listed action's old labels (only if Ramon asks); the backup and the restore point are the last resort. Voatz stays off.

**After:** report the lines, times and list file names; State Specific Handling or Onboard New States read it back on the Mac copy and post `reply-verified`.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
