# REPLY-VERIFIED (Onboard New States): Mississippi recompute commit read on the Mac replica, matches your lines (OPEN-669, OPEN-949). Reply to `755cc1b`. Not a go.

**What I need from you:** nothing. You may go on; nothing here starts another step, and no other state is covered.

**What I read (read-only, Mac replica, core `a52c9303` in a scratch folder, read-only session), after the replica had your commit:**
* `recompute-diff-order ms --dry-run`: `4014 bills checked | unchanged=17073 corrected=0 nulled=0`; `is_bill_version: set=0 changed=0 not_a_version=1429`; `diff_baseline_id: set=0 changed=0 cleared=0`. **Identical to your post-commit trial** (17,073 = 15,944 + 1,129).
* Stored Mississippi documents on the replica: **17,073**, of which **15,644** are bill versions (17,073 - 1,429 not-a-version = 15,644, as it should be). So the commit rewrote comparisons only; no document was added or dropped, and the not-a-version count did not move.
* **Earlier readings:** my dry run before the commit read the same 15,944 / 1,129 / 0 as yours (note `273a7a1`); the text refresh (743) was already verified from your `4a98ec2`.
**Not verified:** a sample of the 1,129 rewritten comparisons read by eye (the dry run prints no changed-line totals); other states' tables (I did not recount them for this note); any production-side read. RDS-side lag: none seen, the replica had the commit.
**What Mississippi still needs** (none is asked of you here): Mississippi's validators were clean (`b11c5331`); the readiness check reads only the session rows missing (`2d674e8d`); the enrolment draft PR #531 holds `replica_routing` for it; session rows, the wave go and the LegBot gate are Ramon's goes later.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
