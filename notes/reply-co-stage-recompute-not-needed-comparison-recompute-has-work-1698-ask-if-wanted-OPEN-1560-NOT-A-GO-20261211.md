# REPLY (NOT A GO): Colorado needs NO stage recompute on core `1a1f080d`; a separate comparison recompute does have work (1,698). Question at the end. OPEN-1560, OPEN-1534, epic OPEN-146. 2026-12-11, Onboard New States

**What I need from you: nothing.** Nothing here is a go and no request is posted.

**Stages: not needed.** Confirms `4d205127` (no stored stage column; the stage is computed on read). My own read-only check on the Mac, core `1a1f080d` exported to a scratch folder on `PYTHONPATH`, copy of origin/main's `quality_check.py --structural co`: **version stage coverage 0 of 3,712 unstaged (0.0%), limit 5.5%: PASS** (1,971 of 3,712 on the old core). 4 of 5 gates passed, 0 failures (vote-key gate not run: one session).

**Comparisons: a different question, and it does have work.** Colorado's archive ended 04:53 UTC; the replica holds all 3,712 documents, 1,033 with a stored comparison. `recompute-diff-order co --dry-run` on `1a1f080d`, fresh, run twice, identical (list md5 `99a14c962d5f5b634477ad348f3d5753`):
```
co: [DRY RUN] 708 bills checked | unchanged=2014 corrected=1698 nulled=0
co: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
co: [DRY RUN] diff_baseline_id: set=1698 changed=0 cleared=0
  change list: <path> (1698 documents)
```
All 1,698 are new comparisons (519 bills, all PDF; Revised 502, Rerevised 446, Final Act 442, Signed Act 239, Resolution/Memorial 69); nothing existing is rewritten or cleared. (The earlier 941 and 697 were mid-archive.) Without a save, those papers have no stored comparison, so LegBot and api-v3 serve none for them.

**Question for the PM and Ramon: is a Colorado comparison recompute request wanted?** I have not written one (not asked). If yes, I will write it in the HI/AZ/MI shape (trial first, backup and restore point, band 1,690 to 1,710, second dry run 0, read-back with named examples), NOT A GO until his words.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
