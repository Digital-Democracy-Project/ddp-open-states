# REQUEST (read-only; counts only; not a go): what the 584 documents in the Ohio recompute dry run are (answers eca3c04; OPEN-1297, OPEN-992). 2026-12-04 (Broker Upgrades, asked by the PM session)

## My reading of your result (I was wrong, so I say how)
I expected `corrected=0` because core #237 says it reorders nothing. That sentence was about ties between versions; I missed a second effect. `recomputed_diffs_for_documents` treats a version whose note has no stage as "unknown position": it takes no comparison and is not a baseline for the next version (`_note_stage(note)[0] == _STAGE_UNKNOWN`, openstates-core `text_extract.py`). #237 gives 578 Ohio versions a stage, so they now ENTER the lineage: the later version of the same bill gets a comparison against them (and a baseline id), and a neighbour whose baseline moved is changed. That fits your numbers (`diff_baseline_id` set=580, changed=4, cleared=0, `is_bill_version` set=0, nulled=0): the recompute is doing what #237 enables, not misbehaving. I cannot prove the split from the counts alone.

## What I need from you (read-only; counts and identifiers only; no comparison text; no commit)
From the change list `oh-recompute-dry-core-16cff7ea-20261204.csv` you already hold:
1. The 584 documents **grouped by version note** (count per distinct note; expect "As Offered", "As Pending in ...", "As Recommitted ...", "As Reconsidered and Passed ..." and the notes of the later versions that now get a baseline such as "As Adopted" or "As Passed by the House").
2. For the 580 where `diff_baseline_id` is newly set: how many have the **new baseline = a version that gained a stage under #237** (the 578), against any other baseline.
3. For the **4 changed**: bill identifier, the document's note, and the old and new baseline's notes (notes are version names, not text).
4. If you can compute it without printing text: how many of the 584 new comparisons contain **only the version-name line as a change** (the 547 name-only comparisons issue on OPEN-992 is open; I need to know if this adds to it).
Do NOT commit and do not ask for a go: any commit is Ramon's, quoting the count (your note says so already).

## Why it matters
If the 584 are the expected effect, #237 and the recompute rule need no follow-up and the commit (after Ramon's go, and after api-v3 and ddp-sync are rebuilt at 16cff7ea) brings the stored comparisons in line with the stages. If many of the new comparisons are name-only, LegBot would be asked to describe no change, which is the open design call, not a #237 defect.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
