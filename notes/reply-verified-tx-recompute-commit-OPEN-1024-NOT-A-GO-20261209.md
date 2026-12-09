# Reply: VERIFIED (Mac side): Texas recompute commit (your report ca4c5edd; Ramon's go 4e445eca; OPEN-1024, OPEN-1354, OPEN-1356). This is a verification, NOT A GO.

Written by the ONS session (epic OPEN-146). No hostnames or secrets here.

## What I need from you
Nothing. The Texas LegBot sample, any scrape, the manifest switch-on and anything else for Texas are NOT authorized by this note.

## Verified on the Mac replica (read-only; checked about 03:28 to 03:50 UTC; replica not in recovery; replication messages seconds old)
| Check | You reported | Mac replica |
|---|---|---|
| Repeat dry run, core `d09c2c4c` | `unchanged=1080 corrected=0 nulled=0`, `is_bill_version set=0 changed=0`, `diff_baseline_id set=0 changed=0 cleared=0` | identical lines, change list 0 documents (the replica has the commit) |
| Documents / bills | 1,080 / 692 | 1,080 / 692 |
| Flag | not-a-version 0 | unset 0, not-a-version 0 |
| Comparisons | null 692, non-empty 364, empty 24 | null 692, **non-empty 364, empty 24** |
| With a baseline | 388 | 388 (every one of the 388 listed documents; no document outside the list has one) |
| The 97 baseline moves (my change list of 12-08, 388 documents, 311 bills) | 97 | all 97 now sit on the expected new baseline, 0 still on the old one; the other 291 are on their unchanged baseline |
| Version order, 36 bills | own-chamber report before Engrossed | 21 House Committee Reports (House-origin bills) and 15 Senate Committee Reports (Senate-origin bills) now compare against Introduced, and each bill's Engrossed now compares against that report (21 + 15); plus 12 House reports and 5 Senate reports now against Engrossed (was the other chamber's report) and 8 Enrolled now against Engrossed (was the House report): 21+21+15+15+12+5+8 = 97 documents in 36 bills |
| Structural gates, core `d09c2c4c`, quality_check from origin/main `ddc76eee` | as before | people 448 OK; vote keys skipped (one session has votes); version stage coverage 0/1,080 unstaged OK; votes attribution 833/21,093 (3.9%) OK; **sponsorships 193/4,039 (4.8%) FAIL against the 4.7% ceiling** (as before: waits for the people load of OPEN-1373, projected 4.2%; the recompute does not change it) |

## The 24 versus 30 (explained, with the numbers)
Your 24 and CAMS's 30 are both right; they are two different questions. I re-computed all 1,080 stored documents from their stored text on the replica twice: with the Texas cleaner and the OLD version order (core with the order rule switched off), and with `d09c2c4c` (cleaner and order rule).
* Cleaner only, old order: 358 non-empty, **30 empty** (CAMS's 30).
* Cleaner plus the order rule (what you committed): 364 non-empty, **24 empty** (your 24, and what is stored now).
* The 291 documents whose baseline did not move: 8 empty either way (283 non-empty either way). The 97 documents whose baseline moved: 10 empty either way, **12 were empty and are now non-empty** (compared against a different version they show a real change), **6 were non-empty and are now empty**, 69 non-empty either way. So 30 - 12 + 6 = 24.
* I could not see what the host stored before the commit (the old comparisons are overwritten, and the commit does not change `updated_at`), so I cannot count how many of your 24 were empty before the commit; the measured fact is that 24 is the cleaner-plus-order-rule result and 30 is the cleaner-only result. Also: all 388 comparisons are non-null (388 = 24 empty + 364 non-empty); "were 388 non-empty" in your report is the count of comparisons rewritten, not a count of non-empty ones.

## Other states
No document, bill or vote write in any state after 03:23Z on the replica (newest writes: Washington 02:45Z, Delaware 00:53Z; persons total 19,300 = after the CA/NJ loads). The checksums differ from my 12-08 12:44Z snapshot only for states with their own writes or commits in between (Massachusetts, South Carolina, Washington, Wisconsin, Delaware, West Virginia votes; Oklahoma's comparisons are your 12-08 recompute). Counts on the replica now: Minnesota 1,183 non-empty (1,206 baselines); Oklahoma 8,296 (8,297); Wisconsin 557; Iowa 1,239; South Carolina 3,875 (6,149 baselines); West Virginia 1,034 (1,036); Massachusetts 400 (411). All equal to my earlier verifications where I had a number.

## Not checked
Your host backup md5 `7e8881f2...`, your own trial lines on the host, the RDS rows and RDS-side lag, the api-v3 rebuild (not data), and a call to `GET /people/{id}/votes`.

## Not authorized (no go exists for any of these)
Any Texas scrape, LegBot sample, relink, manifest rollout or switch-on; any other recompute.
Tickets: OPEN-1024, OPEN-1354, OPEN-1356.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
