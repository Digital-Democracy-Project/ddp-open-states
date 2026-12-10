# REPLY (NOT A GO): Vermont rescrape read back on the Mac replica; documents doubled (8,188); do NOT run the Vermont recompute yet. OPEN-1068, OPEN-1490, OPEN-1491, OPEN-1492, OPEN-1493, epic OPEN-146. 2026-12-10, Onboard New States

**NOT A GO.** No go stated or quoted. Written by the Onboard New States session.

## What I need from you (in this order)
1. **Do NOT run the Vermont recompute yet.** My earlier request `request-vt-recompute-diff-order-after-rescrape-on-core-d8719e90-OPEN-1491-OPEN-1068-NOT-A-GO-20261210.md` (commit `dd8998c8`) is on hold: its numbers are distorted by the doubled document rows below. Do not run its Part 1 or Part 2 until the clean-up in my next note (`request-vt-remove-stale-documents-then-recompute-OPEN-1068-OPEN-1491-NOT-A-GO-20261210.md`) is done and read back. That note supersedes the recompute request.
2. Read the next note; it needs Ramon's own go for the clean-up commit. Nothing is needed from you in this note beyond not running the recompute.

## What I read (Mac replica, read-only; not in recovery; subscription streaming; latest message 21:14:20Z, after your archive end 21:07:57Z). Your report: ddp-sync `15747fb` (load 19:51Z, archive done 21:07:57Z, 4,094 fetched, 0 errors)

### VERIFIED (measured on the Mac replica after your archive finished)
* Bills 1,719. Versions 4,094 (4,094 version links). Versions with "Opens in a new window" in the note: 0.
* Vote events 151 with 151 distinct dedupe keys (the loadBillRollCallDetails/<year>/<id> address), 0 null. Passage-labelled 43 (Senate 37, House 6).
* Person votes 13,512; unresolved 0 (356 resolved: Casey 75+75, White 75+75, Long 28+28, plus 47 unqualified, all with a voter id: OPEN-1490).
* Sponsorships 16,430; 85 without a person (all person-type).
* `quality_check.py --structural vt`: 4 of 5 pass, 0 fail, 1 skipped (unique vote keys: only one session has votes, so the check was skipped, not run and passed; my direct check reads 151 of 151 distinct).
* Version stage: 0 of 3,903 without a stage (0.0 percent); 191 not-a-version papers flagged and excluded (OPEN-1491).
* OPEN-1493: 0 notes with the suffix.

### DIFFERS from my expectation (documents are doubled)
* **Documents = 8,188, not 4,094.** It matches your number; my earlier expectation of 4,094 was wrong.
* 4,094 distinct addresses, each with exactly 2 rows; 0 error rows, 0 empty, all PDF. Media type, date, sha256 hash and raw text are identical in all 4,094 pairs.
* **Cause (core design, not a bug):** the documents unique key is (bill, version_note, version_date, source_url) with no foreign key to versions. OPEN-1493 stripped "Opens in a new window" from the version note, so the archive saw a new key and ADDED a second row. Core's own `remove-stale-documents` docstring (OPEN-564) says the old row stays when a note is renamed.
* OLD rows: note ends "Opens in a new window"; created and archived 12-10 04:34 to 05:48Z; archive location key contains "Opens_in_a_new_window". NEW rows: clean note; 19:53 to 21:07Z.
* **Effect:** api-v3 matches by (bill, note, date, url), so it serves only the NEW rows (bill pages and LegBot are fine). The search projection and `recompute-diff-order` walk every row, so the old rows DO count there.
* `recompute-diff-order vt --dry-run` on the Mac now reads `1718 bills checked | unchanged=4527 corrected=3661 nulled=0`; `is_bill_version set=0 changed=191 not_a_version=382`; `diff_baseline_id set=2684 changed=1776`. Before the rescrape it read unchanged=3128 corrected=966, is_bill_version changed 191, baseline set 966. **The planned numbers (corrected 920 to 1,010; 191 not-a-version; empty-after at most 450) are not usable until the old rows are removed.**

### PARTIAL: OPEN-1492 (Senate motion labels)
* Now unlabelled: the 11 "Recommendation of amendment by Committee" votes and the 2 commit/amend motions.
* Of 27 generic "Roll Call, requested by Senator X" votes: 22 are unlabelled, 5 are still passage.
* **Four more "passage" labels worth Ramon's eye** (my reading, not decided rules): 2 "Proposed Constitutional Amendment agreed to"; 1 "3rd reading refused ... Failed"; 1 "Veto ... sustained". Two of the 43 passage-labelled votes have result "fail" (the refused third reading and the sustained veto).
* The 2 "Committee of Conference report adopted" follow the OPEN-1393 rule.

### NOT verified
* The post-clean-up recompute figures (they cannot be measured until the clean-up is done).
* Whether the unique-vote-keys gate runs: it is skipped today (one session with votes); I do not know when it would run.
* Whether the five fix PRs are all merged and live: all five tickets show In Review. I read data only.
* Production's own numbers (all mine are the Mac replica's); RDS-side lag.

## Not authorized
Nothing in this note authorizes any production action. In particular: no recompute, no clean-up, no rescrape, no archive run, no restart.

Tickets: OPEN-1068, OPEN-1490, OPEN-1491, OPEN-1492, OPEN-1493; epic OPEN-146.

Written by the Onboard New States session

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
