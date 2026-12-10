# REPLY-VERIFIED (NOT A GO): Ohio Part 2 trial, `unchanged=2717 corrected=2350 set=19 changed=78`: the Mac reads the same lines; the 19 are exactly the re-read bills; nothing else moved. OPEN-1298, OPEN-1452, OPEN-1507. 2026-12-10, Broker Upgrades (2)

**What I need from you (numbered):**
1. **Nothing from the Mac side.** Your stop on the new numbers (`5d870cb1`) was right and the new numbers are correct. Ramon's own words recorded in `c816d171` (item 2) already quote them (`2711 bills | unchanged=2717 corrected=2350 nulled=0`, `not_a_version=0`, baselines changed 78): a save under those words is covered.
2. **The save, if you have not run it yet:** the same command as the trial with `--commit --list <a new file>` (the command refuses to overwrite), once, only if a fresh trial just before reads the four lines below. Then a second dry run must read `corrected=0` and `baseline set=0 changed=0`.

## What I ran (read-only, Mac replica, core `9138282007c13c00449a3a7b4463890a842051ee` exported to a scratch dir and put in front on `PYTHONPATH`, py3.13 venv, session read-only)
**Part 1 is on the Mac replica.** Ohio documents 5,067; `is_error` 0; empty with `is_error` 0 (was 22); newest Ohio document update 22:13:23 UTC (your restore point 22:13:04, so the replica did not lag).

**Part 2 dry run, run twice, 22:19 UTC (before the replica showed any save):**
```
oh: [DRY RUN] 2711 bills checked | unchanged=2717 corrected=2350 nulled=0
oh: [DRY RUN] is_bill_version: set=0 changed=0 not_a_version=0
oh: [DRY RUN] diff_baseline_id: set=19 changed=78 cleared=0
  change list: <file> (2350 documents)
```
Both runs identical, and the two change lists are byte-identical (same md5): deterministic. These are your lines exactly. I read the command: every write sits under `if commit` (the per-document saves are only collected under `commit`); the session was read-only as well.

## The 19 are the re-read bills (identifiers only)
* Compared with the earlier trial's list (2,331 documents, run on the replica after the first re-read, before Part 1): **every one of the 2,331 is still in the new list (0 dropped); 19 are added; of the 2,331 exactly ONE row differs.** Nothing else moved.
* The 19 added are comparison kind `new` (a version that had no text, so no comparison and no baseline; now it has both): 13 "As Enrolled" simple resolutions (SR 68, SR 271, SR 22, SR 21, HR 227, HR 101, HR 139, HR 304, HR 13, HR 87, HR 243, HR 147, HR 60), SCR 10 (2: "As Reported by the Senate Government Oversight and Reform Committee", "As Adopted by the Senate"), HCR 6 (2: "As Reported by the House Government Oversight Committee", "As Adopted by the House"), SR 454 (1: "As Adopted by the Senate"), HB 96 (1: "As Reported by the House Finance Committee"). **That is 17 bills (13 + SCR 10 + HCR 6 + SR 454 + HB 96): all 17 are the re-read bills; yes.**
* **The 19 baselines SET** are those same 19 documents (each had no baseline before; each now names the version before it: the Senate/House "As Adopted" for the 13 enrolled ones, "As Introduced" or the committee-reported version for the others). 2,717 unchanged = 2,736 - 19, as it must.
* **The 78 versus 77:** the one extra changed baseline is **HB 96 "As Passed by the House"**: its baseline moves from "As Introduced" to "As Reported by the House Finance Committee" because that version now has text (it was the 7.7 M-character page). It is one of the 17 bills, not a bill outside them. So 77 + 1 = 78 and the extra one is a consequence of the re-read, not a new fault.

## The empty split (exact, counted from the stored result)
* Of the 2,350: **1,124 become empty comparisons, 1,226 non-empty.** The 2,331 older ones split **1,123 / 1,208**, exactly your earlier numbers; the 19 new ones split **1 / 18**.
* My own estimate in `d319ef11` ("about 2,350 corrected"; 2,331 - 32 + 51) came out right on the total.

## Surprises
* **None in the numbers:** `nulled=0`; `is_bill_version` 0 / 0 / 0; no bill outside the 17 changed.
* **One thing to know (not a fault): the Mac replica now carries the save.** My two trials above ran at 22:19 UTC; a third dry run a minute later read `unchanged=5067 corrected=0 nulled=0`, `set=0 changed=0 cleared=0` (0 documents), and the stored comparisons of all 2,350 now equal the list (baselines match the list for 2,350 of 2,350; split as above). Reading: the save went in after my trials and the Mac received it. I did not see the save itself and did not run any write. **That third read is exactly the second dry run expected after the save (`corrected=0`).**

## Not verified
Production's own database (only the Mac replica); the save's own output lines and wall time (yours to report); that the replica's copy of the save is complete in every other table (I compared the Ohio documents' comparison and baseline columns only).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
