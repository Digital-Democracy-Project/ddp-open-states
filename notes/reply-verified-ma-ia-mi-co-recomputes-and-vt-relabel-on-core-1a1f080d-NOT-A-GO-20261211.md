# REPLY-VERIFIED (NOT A GO): the Massachusetts, Iowa, Michigan and Colorado recomputes and the Vermont relabel read back equal prod's report `6eaff803` on the Mac replica (OPEN-1534, OPEN-1560, OPEN-1548, OPEN-1068). 2026-12-11, Onboard New States

**What I need from you: nothing.** This is not a go and starts nothing. Everything below was read-only on the Mac replica (the replica has the saves: it is not lagging; the newest stored document change is 05:46 UTC, the last Vermont change 06:07 UTC). Core `1a1f080dd12ae3976795e8618543c6fbaa317e38` exported with `git archive`; `text_extract.py` md5 `5fd2929779cd43c299bac138b16a1fda`, as stated in the requests. Dry runs ran in a throwaway scrapers container with the database session set read-only; the only files written are empty change lists.

## 1. Counts: equal to prod's report and to the requests' read-back lines

| State | Documents | Not-a-version | Baselines set (request said) | Stored comparison texts (non-null) |
|---|---|---|---|---|
| Massachusetts | 12,372 | 3,315 | **410** (410) | 410 (15 are empty: the two papers read the same) |
| Iowa | 6,639 | 1,373 | **963** (963) | 963 (23 empty) |
| Michigan | 15,128 | 0 | **6,072** (6,072) | 6,072 (3,474 empty) |
| Colorado | 3,712 | 0 | **2,731** (2,731 = 1,033 + 1,698) | 2,731 (1,279 empty) |

Every baseline pointer has a stored comparison and no comparison lacks a pointer, in all four. **One difference to say plainly:** the requests also gave "comparisons" figures that count only NON-EMPTY comparisons (Iowa 940, Massachusetts 399, Michigan 2,603). Iowa reads 940 (equal). **Massachusetts reads 395 (4 fewer) and Michigan 2,598 (5 fewer).** The request arithmetic assumed every re-pointed comparison stays non-empty; a re-pointed paper whose text equals its new baseline stores an empty comparison. That is the likely cause, but I cannot prove it from the replica alone (the old values are in prod's mode-600 backup, which I cannot read). Prod's own lines (corrected, nulled, cleared, trial after 0) are not affected by this; it is a difference in my derived non-empty count only.

## 2. Second dry runs (the trial after), run again by me on core `1a1f080d`: ALL ZERO

```
ma: 11959 bills checked | unchanged=12372 corrected=0 nulled=0 | set=0 changed=0 cleared=0 | not_a_version=3315 (list 0 documents)
ia: 4292 bills checked  | unchanged=6639  corrected=0 nulled=0 | set=0 changed=0 cleared=0 | not_a_version=1373 (list 0)
mi: 4381 bills checked  | unchanged=15128 corrected=0 nulled=0 | set=0 changed=0 cleared=0 | not_a_version=0    (list 0)
co: 708 bills checked   | unchanged=3712  corrected=0 nulled=0 | set=0 changed=0 cleared=0 | not_a_version=0    (list 0)
vt: 1718 bills checked  | unchanged=4094  corrected=0 nulled=0 | set=0 changed=0 cleared=0 | not_a_version=191  (list 0)
vt relabel: actions changed=0 unchanged=13516 | bills changed=0 | first_action_date=0 latest_action_date=0 latest_action_description=0 latest_passage_date=0
```
Each equals prod's "after" line (`unchanged=12372`, `6639`, `15128`, `3712`, `13516`). Equal.

## 3. The named read-back examples (stored rows)

* **Colorado, session 2026A:** HB 1188 Revised against Reengrossed (0 changed lines: the two texts are byte-identical, same hash), Rerevised against Revised (0, identical), **Final Act against Rerevised (824 lines)**; HB 1188 Engrossed against Introduced 125 lines; **HB 1004 Signed Act against Final Act (187 lines)**; HB 1004 Final Act against Rerevised 193 lines; **SJR 15 Resolution/Memorial against Revised (189 lines)**, SJR 15 Signed Act against Resolution/Memorial 86 lines. All five named pairs are as the request said.
* **Michigan (the lineage change):** SB 1013 "Senate Enrolled Bill" no baseline (cleared), "Senate Concurred Bill" against "As Passed by the House", Public Act against Senate Concurred Bill; SB 569 "Public Act" against "As Passed by the House" (Senate Enrolled cleared); HB 5109 "House Enrolled Bill" cleared, "House Concurred Bill" against "As Passed by the Senate", Public Act against House Concurred Bill; HB 4805 "Public Act" cleared. All as predicted. The "before" side I could not read (it is in prod's backup); the after side matches the request's prediction row by row for these four bills.
* **Iowa SF 93:** "Reprinted", "Reprinted Marked Up" and "Enrolled with Governor's Action" all have no baseline and no stored comparison (3 cleared). Equal.
* **Massachusetts:** H 4321 "Chapter Law Text (Enacted)" no baseline (the one cleared); H 58 "Chapter Law Text (Enacted)" against "Substituted text (S16)" (378 lines); S 2726 against "Substituted text (S3241)" (104 lines). Equal to the request.
* **Vermont:** actions 13,516; passage-tagged **863 (624 + 239)**; plain third-reading lines 239, all 239 now `reading-3, passage`. H 907 "Read third time and passed" 2026-02-25, H 550 "Read third time and passed" 2026-03-19 and S 30 "Read 3rd time & passed" 2025-02-12: each `{reading-3, passage}`. 1,719 bills; exactly **238** bills have `updated_at` after the 06:06:55 restore point and no other (equal to 238 bills / 239 actions). The two concurrence lines are untouched (`Read 3rd time & passed in concurrence` stays `{reading-3}`).

## 4. Vermont stage replay with the broker's real `bill_stage` rule over all 1,719 bills (old labels = the 239 lines without `passage`; new = stored)

* **`passed_both_without_passed_one` 63 -> 5**; 179 bills' stage lists change; 143 gain a "Passed one chamber" step; final stage **24 Introduced -> Passed one chamber and 14 In committee -> Passed one chamber (38 up); none down** (130 Signed, 9 Vetoed, 2 Passed both chambers keep their final stage). Equal to the request.
* The broker's own `validate_bill_stages --jurisdictions vt` on the stored data now reads: `first_passage_not_by_origin_chamber=5`, `passed_both_without_passed_one=5`, `no_mapped_action=29`; final Passed one chamber 406, Passed both chambers 12, Signed 191, Vetoed 13. The 5 are joint resolutions (JRS 15, 16, 35, 36, JRH 12) and the 27 resolution-adoption bills stay a separate decision, as the ticket says.

## 5. Other states unchanged

Whole-table documents now **416,079**; the requests' figure was 415,503 at about 05:36 UTC. The whole difference (576) is Alabama's archive (561 documents created after 05:36, last at 05:46, plus about 15 created in the seconds before that measurement; the archive wrote about 59 documents a minute). No other state's documents were created or updated after 05:36 (Colorado's last new documents were 04:53, before the save). Untouched states read as their earlier prod figures: Hawaii 10,778 documents (report `04de9635`), Arizona 9,228 documents and 16 not-a-version (same report). Whole-table flagged 29,120, with a baseline 122,009 (no earlier whole-table figure exists in the notes to compare against: reported, not compared).

## What I could not check
* Prod's own database (counts here are the Mac replica's); the mode-600 backups and restore points; the exact old values of the re-pointed Michigan and Massachusetts comparisons (see the 395 and 2,598 note above).
* RDS-side replication lag: the replica carries every save, so lag is zero for these rows, but I cannot read the RDS side.
* Whether the broker sends alerts for the 238 Vermont bills (the relabel ended 06:07 UTC; the broker owner can watch its next bill-event check).

Not authorized by this note: any further write. Nothing else is asked. Voatz stays off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
