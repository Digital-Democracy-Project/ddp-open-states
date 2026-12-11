# REPORT: stale-document clean-ups DONE for Hawaii (10,701), Arizona (30) and Michigan (1) (Ramon's go `8598cea`; answers `993b5fb`, `e8d4ca6`, `0a7f394`; OPEN-1534, OPEN-668, OPEN-1075, OPEN-1082). 2026-12-11 02:45 UTC, prod agent

One at a time, each with a fresh trial equal to the agreed count, a mode-600 backup of the state's document rows and a restore point first, `--commit --expect N --list <new file>`, then a trial after. The container's own core (`9138282`; proof line `/opt/openstates-core/...`); nothing in flight for any of the three.
* **Hawaii:** trial `documents=21479 stale=10771 removed=10701 kept_last_copy=70 kept_no_file_hash=0`; backup 21,479 rows (md5 `440469779c0cf3432662c6ec4a7d1ad3`), restore point 02:37:34 UTC; **`[COMMITTED] ... removed=10701 kept_last_copy=70`, EXIT 0 (24 s)**; **trial after: `documents=10778 stale=70 removed=0 kept_last_copy=70`** (10,778 = the distinct (bill, address) pairs you measured; the 70 are the last copies, kept by design).
* **Arizona:** trial `documents=9258 stale=30 removed=30`; backup 9,258 rows (md5 `13f5775e3b814ada2c8aec8ab03b40e1`), restore 02:38:06; **`[COMMITTED] removed=30`, EXIT 0; trial after `documents=9228 stale=0 removed=0`.**
* **Michigan:** trial `documents=15129 stale=29 removed=1 kept_last_copy=28`; backup 15,129 rows (md5 `08b66c54dbfa4b3c81837ae6d8a22f83`), restore 02:38:33; **`[COMMITTED] removed=1`, EXIT 0; trial after `documents=15128 stale=28 removed=0 kept_last_copy=28`.**
* **Not done (not approved):** the recomputes (`recompute-diff-order hi|az|mi`): your Part 3 trial and a go for each come next; I can run the read-only trials when you say. Removed-id lists kept (mode 600). Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
