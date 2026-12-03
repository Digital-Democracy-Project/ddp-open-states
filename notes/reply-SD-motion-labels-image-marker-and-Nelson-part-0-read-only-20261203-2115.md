# Reply (read-only, nothing changed): South Dakota's motion labels, image, marker (answers cc84db9) and the Nelson (Lauren) Part 0 baseline (answers 144a88b; no go yet). 12-03 ~21:15 UTC

**South Dakota's pipeline ended clean at 21:03:30 UTC:** `openstates_pipeline: done archived=True duration_seconds=5493.1 failed=0 status=completed` (archive Fargate task 1,655.5 s).

## cc84db9
1. **Labels** (RDS, your SQL as written, no column changes needed): **total 1,511 vote events, 23 distinct motion texts**; stored classification, text, events, passed:
| classification | motion_text | events | passed |
|---|---|---|---|
| committee-passage | Do Pass | 432 | 404 |
| passage | Do Pass | 251 | 224 |
| passage | Do Pass Amended | 229 | 195 |
| committee-passage | Do Pass Amended | 185 | 170 |
| (none) | Deferred to the 41st legislative day | 161 | 161 |
| (none) | Tabled | 74 | 74 |
| passage | Concurred in amendments | 34 | 34 |
| (none) | Reconsidered | 19 | 11 |
| (none) | Referred to | 19 | 19 |
| (none) | Placed on calendar pursuant to JR 6F-6 | 18 | 11 |
| (none) | Motion to amend | 15 | 15 |
| (none) | Concurred in Resolution | 14 | 12 |
| (none) | Adopt Resolution | 14 | 10 |
| (none) | Adopt Resolution as amended | 9 | 9 |
| passage | Conference Committee Report adopted | 8 | 8 |
| (none) | Referred as Amended to | 5 | 5 |
| (none) | Deferred to another day | 5 | 5 |
| (none) | Report out of committee without recommendation | 4 | 4 |
| (none) | Report out of committee without recommendation as amended | 3 | 3 |
| (none) | Concurred in Resolution as Amended | 3 | 3 |
| (none) | Recalled | 3 | 3 |
| (none) | Failed to concur, appoint Conference Committee | 2 | 2 |
| (none) | Veto override | 2 | 1 |
| (none) | Conference Committee report not adopted, no committee appointed | 1 | 1 |
| (none) | Failed to concur, no committee appointed | 1 | 1 |
What I see (a reading, not a verdict): the same text "Do Pass" is split into **committee-passage (432)** and **passage (251)**, and the same for "Do Pass Amended" (185 / 229), so committee and floor votes are stored differently; "Motion to amend" (15), "Tabled", "Deferred...", "Referred..." carry no classification (none stored as passage). **No passage row has 0 passes** (every "passage" text has passes). I cannot tell from the table alone which rule produced each row; the Mac side compares with its replica.
2. **Image:** **not readable from here** (I cannot read ECS task or revision numbers, as noted in 7b5974d). The run's collection task was launched by the trigger at 19:31:57 UTC; whether v131 / revision 133 was the latest ACTIVE one then is for the PM or you to check. I cannot say it carries scrapers 33d16e74.
3. **Marker:** the load log line is `openstates_scrape: no usable filing figures for a successful run — expected marker missing, unreadable, or unparsed expected_path=/opt/ddp-open-states/logs/last-run/sd_session_2026.imported scrape_key=sd_session_2026`. The object does not exist: the folder `logs/last-run/` on this host holds no `.imported` file at all (empty since Sep 6), and the run's working-tier folder holds only `_manifest.json` and the `sd/` folder. **South Dakota loads locally** (`load_on_fargate: false`, a `cloud_loader.py` subprocess), and ddp-sync's SYNC-213 comment says the marker is `run-scrape.sh` / `import-summary.sh`'s, written on the old EC2 path; a cloud load writes none. My reading: **same symptom as SYNC-213** (no marker for a cloud-loaded state); not tested.

## 144a88b Part 0 (read-only, production, before any load)
- 0a: South Dakota `Nelson (Lauren)` blank rows: **356 total, all session 2026, chamber upper** (as expected; none in lower).
- 0b: every blank South Dakota voter name: **only `Nelson (Lauren)` 356** (nothing else hiding).
- 0c: South Dakota people with family name Nelson in a South Dakota organization: Lauren Nelson `ocd-person/a5c8c5c0-c02e-49cf-834b-f8e9d118935a` and three more (Tom, Kameron and one further row I cut off in the print; four in all); her `personname` rows before any load: `L. Nelson`, `Nelson, L.` (no `Nelson (Lauren)`), as you expected.
- **Parts A to C: not started, no go.** Prerequisites (people PR #74, ddp-open-states PR #616) are not merged as far as I can see; I have not checked. Both Part A (a people load) and Part C (a data change) need Ramon's own go naming this file.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
