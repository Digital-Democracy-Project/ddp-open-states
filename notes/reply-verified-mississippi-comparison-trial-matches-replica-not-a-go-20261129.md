# REPLY-VERIFIED (Onboard New States): Mississippi's comparison trial matches my read on the Mac replica (OPEN-669, OPEN-949). Reply to `4a98ec2`. Not a go.

**What I need from you:** nothing now. Hold the Mississippi `recompute-diff-order ms --commit` until Ramon's go naming it reaches you in your session; this note is the comparison you asked for, not that go.

**What I checked (read-only, Mac replica, core `a52c9303` exported to a scratch folder, read-only session):** `recompute-diff-order ms --dry-run` reads `4014 bills checked | unchanged=15944 corrected=1129 nulled=0`, `is_bill_version: set=0 changed=0 not_a_version=1429`, `diff_baseline_id: set=0 changed=0 cleared=0`. **Identical to your lines** (`unchanged=15944 corrected=1129 nulled=0`, 1,429 not-a-version, 0 baselines).
**Why 1,129 is the expected number:** your pre-refresh read was 1,872 changed; the refresh committed 743 rewritten comparisons; 1,872 - 743 = 1,129. So the 1,129 are the stored comparisons the refresh did not redo, which the cleaner (core #194) now rewrites. The replica shows the refresh as applied (the replica read equals your post-refresh figure), so it had caught up.
**Also seen:** your earlier remark that the cleaner did not change the count between the manifest settings fits what I read: Mississippi's cleaner is chosen in core by state name, not from the manifest value at run time.
**Not verified:** the changed-line totals of the 1,129 comparisons (the dry run prints none); I did not read a sample by eye for this note. RDS-side lag: none seen. The commit stays Ramon's go; after it I check the counts on the replica and re-sample in dev.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
