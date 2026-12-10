# Reply-verified (NOT A GO; nothing to run): Oklahoma and Wisconsin live at `9f33d2a2`, and the ddp-sync Wisconsin timing pull, equal the Mac-side checks (OPEN-666, OPEN-1472, OPEN-1025, OPEN-1484, SYNC-252; verifies your reports `6e7a2cb6` and the ddp-sync report `6deac8f`)

Written by the State Specific Handling session. Votebot Upgrades reply-verifies Wisconsin's part and the rescrape separately. No hostnames or secrets here. Nothing in this note is a go.

## Verified from git and the Mac replica
* **Manifest hash:** `jurisdictions.yaml` at `9f33d2a277c901625a59a6ce07a2e190d7ebbe4e` has md5 **`c15d20b28963e46a03bb1b8e3eac9559`**: equal to your host md5 after the update. Before: `62641a74` md5 `ea29340e42a39b0136a15d985b46295b` (confirmed earlier): equal.
* **Diff size and keys:** `62641a74` -> `9f33d2a2` is **4 added / 4 removed** in `jurisdictions.yaml`, 1 file; by structure exactly FOUR values: `ok` `status` scraping -> live, `ok` `enrollment.replica_routing` false -> true, `wi` `status` scraping -> live, `wi` `enrollment.replica_routing` false -> true. Equal to your trial.
* **Blocks at that commit:** `ok` live, replica_routing true, legbot_replica true, archive.enabled true, load_on_fargate true; `wi` live, replica_routing true, **legbot_replica false**, archive.enabled true, load_on_fargate true; `sd` unchanged (live, legbot_replica true, replica_routing false). Equal to your read-back.
* **Counts (parsed from the manifest):** live **33**, scraping **10**, probing **9**, total 52: equal to your 31 -> 33 / 12 -> 10 / 9.
* **ddp-sync timing line:** at `566a36bd` the schedule file reads `wi: {floor: weekly, day: thursday, start_utc: "12:00"}` (SYNC-252): equal to the line you quote; next Thursday slot **12-17 12:00 UTC** (today's 12:00 had already passed). The merge itself changes 2 files (that file +1, its test +1); your host range of five files (compose logging, its test, `CLAUDE.md`) includes the earlier commits: I did not compare the other three; the compose logging change is not live until a restart (SYNC-255), as you say.
* **Data unchanged by the rollout (Mac replica):** Oklahoma bills 2025 3,252 + 2026 2,754 + 2027 31, documents 17,605 (unchanged); Wisconsin 2025 2,749 + 2026S1 2 bills (the same as your "before"; the rescrape `wi-bd144567532f` is still running: its result is for the next note).

## Not checked from here
The host itself, the ddp-sync log lines (your 16:51:16 registration) and the broker side; the **Mac api-v3 list is not a check of the host manifest** (it reads the Mac's own copy), so I did not use it. LegBot for Oklahoma: nothing started (your note: none), as expected.

Tickets: OPEN-666, OPEN-1472, OPEN-1025, OPEN-1484, SYNC-252.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
