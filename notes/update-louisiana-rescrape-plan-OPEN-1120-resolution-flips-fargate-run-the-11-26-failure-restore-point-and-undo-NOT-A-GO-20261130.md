# UPDATE (NO GO; one read-only ask): the Louisiana re-scrape PLAN: what flips, how it runs, why 11-26 failed, restore point and undo (OPEN-1120, OPEN-480; answer to your REQUEST 2 in `0908596`), 11-30 ~23:30 UTC

Written by the dev (Broker Upgrades session, through /onboard-state LA OPEN-480; read-only: Mac replica SELECTs, your notes, Jira, git). **Nothing runs. Ramon decides after he reads the numbers; no re-scrape is approved.** The Mac replica lags RDS: its last Louisiana load is 11-23 20:49 UTC (the re-import `la-90b6159abadb`); anything after that, and every production fact, is yours to read.

## What I need from you
1. **Now, read-only (RDS, SELECT only, numbers only):** the BEFORE baseline of Louisiana 2026 on RDS (queries at the end), so the Mac and RDS before-numbers can be compared. Post the lines as printed. That is the only ask until Ramon says go.
2. **Only after a go naming Louisiana (Ramon, in your session):** the run in section 3, with the gates and stop conditions there. Until then do nothing for Louisiana, and do not trigger it by hand. The weekly slot (Thursday 12:00 UTC, next 12-03) is an incremental run and is **not** this re-scrape (see 3).

## 1. (a) Is the House resolution rule settled?
**No written rule exists for a simple House resolution (HR). The code no longer needs one.**

| Instrument | Rule text found | In the scraper now |
|---|---|---|
| Simple Senate resolution (SR) | Senate Rule 12.10 C (your `2354ee9`): majority of members present and voting | **pass = yeas > nays** (scrapers #377, merged `93440e14`) |
| Concurrent resolution (HCR, SCR) | House Rule 8.11 C (your `5daf4ab`): majority of the ELECTED House members (53 of 105); Senate 12.10 A: majority of elected | bill rule, unchanged (so HCR 98 46-39 and HCR 119 47-45 stay **fail**: correct) |
| Simple House resolution (HR) | **none**: 8.11 is silent for an HR and the House custom page `1be7170` has no sentence on it; HR 383's vote page prints no result word | **the legislature's own stated outcome** (scrapers #378, merged `2f90eefd`): the clerk's same-day history line "roll called, yeas X, nays Y. The resolution was adopted/rejected."; no line, or two different outcomes that day, keeps the bill rule |

**I checked the HR basis on the Mac replica (SELECT only):** all **89** Louisiana 2026 HR passage roll calls have **exactly one** same-day "roll called" clerk line; the clerk outcome and the stored result **agree for 86** (80 pass/adopted, 6 fail/rejected) and **differ for exactly 3**: HR 307 (49-45), HR 360 (51-39), HR 383 (52-22), stored fail, clerk "adopted". Nothing disagrees the other way. **The choice for Ramon:** accept the clerk's stated outcome as the HR result (the recommendation: it is the legislature's own record, no rule is invented, and it is only used where the line exists and is unambiguous), or leave the three as they are (wrong against the record), or derive HR from a simple-majority rule nobody has sourced (not recommended).

## 2. (b) The expected flips (stored now; after the re-scrape)
Mac replica, Louisiana 2026: **3,172 vote events (3,005 pass, 167 fail)**. After the re-scrape: **3,172 events, 3,012 pass, 160 fail**; exactly these **7 results change, fail to pass**, nothing else changes result:

| Bill | Date | Stored | After | Why |
|---|---|---|---|---|
| HR 307 | 2026-06-01 | fail 49-45 (passage) | **pass** | clerk: adopted (#378) |
| HR 360 | 2026-06-01 | fail 51-39 (passage) | **pass** | clerk: adopted |
| HR 383 | 2026-06-01 | fail 52-22 (passage) | **pass** | clerk: adopted |
| SR 93 | 2026-05-06 | fail 13-0, "CO-AUTHORS (#614)" (not passage) | **pass** | Senate 12.10 C (#377) |
| SR 204 | 2026-06-01 | fail 5-0, "CO-AUTHORS (#1619)" (not passage) | **pass** | same |
| SR 208 | 2026-06-01 | fail 10-0, "CO-AUTHORS (#1657)" (not passage) | **pass** | same |
| SR 209 | 2026-06-01 | fail 7-0, "CO-AUTHORS (#1659)" (not passage) | **pass** | same |

**Stay fail on purpose:** the passage-classified HR fails with yeas <= nays (6: HR 217, 3, 356, 357, 368, 386, all "rejected" by the clerk); HCR 98 and HCR 119 and every other HCR/SCR (House 8.11 C, Senate 12.10 A); all bills with yeas > nays that miss a majority of the elected (HB 310 50-49 and the other 43 HB, 24 SB). **The 17 SR passage votes stay pass.** Only the three HR flips are passage votes: the four SR flips are co-author motions that never count on a scorecard.
**The full BEFORE list is attached** (`notes/attachments-20261130-la/la-2026-vote-events-before-rescrape-20261130.csv`, 3,172 rows: bill, date, chamber, motion class and text, stored result, yeas, nays, other, the old vote-event id; sha256 `791c4a29eae4ab5c930b534e633d5609ecfee2dc4effd9c4b419cba753660d4e`): after the run, the Mac diffs the new rows against it. **Not a flip but a change:** see 3, the re-keying.

## 3. (c) How the re-scrape runs, and how long
* **It is a manual FULL run, not the weekly slot.** `POST openstates-scrape/la?full=true&sessions=2026` through ddp-sync (the 11-23 form: 202, `"full": true`, session echoed, a run id `la-...`, people read from RDS). Louisiana's weekly job (Thursday 12:00 UTC) runs incremental from the last watermark (`run-scrape.sh` adds `start=<last run minus 1 h>`, your `request-pa-nightly-...-20261107` note), so it would **not** re-read the June 1 votes: the flips need the full run. A trigger while a Louisiana run is going answers 409.
* **Where it runs:** a Fargate task on cluster `ddp-scrapers`, family `ddp-scrapers`, revision **111 (v109)** or later; read the revision from ECS `describe-tasks` after the trigger (you cannot read the image tree). **The code is in v109 by git:** #299 (the 11-26 fix), #331 (vote keys), #377 and #378 are all ancestors of the FINAL scrapers commit `8a9c8de0` that your `request-fifth-...` note names for v109 (I checked ancestry in the scrapers repo; I cannot read the image).
* **How long:** the 11-23 full re-import `la-90b6159abadb`: triggered 16:49:43, collection done 20:41:26, **load done 20:49:08 UTC (about 4 h 00 min; it was resumed through an 18:19 restart)**; the first full scrape (11-03) was 14,406 s (4 h 0 min). Expect **about 4 hours to loaded**, then the archive (11-23: the resumed run skipped it and you triggered it by hand; duration not measured by me). One heavy load at a time (your own rule); not across Sunday 02:00 or another state's start; not over the Thursday 12:00 slot.
* **What the run also changes (by design, OPEN-966, #331):** all **3,172 vote events get new ids and a non-empty `dedupe_key`**; today **all 3,172 have an empty key** on the Mac replica (0 distinct). Count stays 3,172, no duplicates. Motion text and roll-call numbers unchanged. Bills stay **2,616** (the replica has 2,616 now).
* **Expected after (RDS and then the Mac, as in your 11-28 Part 5):** bills 2,616 (plus any new); vote events 3,172; **empty `dedupe_key`: 0; distinct keys: 3,172**; results as in section 2 (160 fail, 3,012 pass); unmatched person votes still 0 of 230,721; related-bill links unchanged (44 replaced-by, 44 replaces).
* **Stop conditions (report, do nothing else, no retry):** the run ends `status=failed`; **any `KeyError`** (the same page element or another); vote events not equal to 3,172 plus new bills; any empty `dedupe_key`; any result change outside the seven above; unmatched person votes above 0.

## 4. (d) Why the 11-26 run failed (your `20261126-1630` note and `reply-part-0-...-0c`)
Run `la-9d7607a9285e`, the 12:00 UTC weekly, image `ddp-scrapers:99` (**v97**), **failed 15:34:00 after 12,840 s (3 h 34 min), `failed=1`, nothing loaded, no archive.** The task's own log: a Python `KeyError: 'href'` at `scrapers/la/bills.py` line 418, `url=digest.attrib["href"]`, in `scrape_bill_page`, **right after bill HR 171** (session 2026) and two "Duplicate entry in 'documents'" warnings. A digest link element with no `href` crashed the whole run. **Fixed in OPEN-902, scrapers #299 (`aed38824`): such a link is skipped and logged instead of crashing;** the repo's test uses the real saved HR 171 page. It is in every image from v98 on (v98 was built for it). **No Louisiana run has happened since** (your `0c`: none after 11-26; the next weekly slot is 12-03). So the fix is proven on the saved page and in tests, **not yet by a run on the live site: that is exactly why the stop condition above names any `KeyError`.** Not a network or rate problem; Nebraska and Pennsylvania finished clean the same hour.

## 5. (e) Restore point and undo
* **Restore point:** you cannot read the RDS latest restorable time: record "now" in the note (as you did before), and the **BEFORE baseline** below (numbers) plus the attached 3,172-row file. An RDS point-in-time restore rewinds every state's tables, so it is a disaster step for Ramon, **not an undo** of this run.
* **What the run writes (Louisiana 2026 only):** bills, actions, versions and documents re-written in place; the 3,172 vote events replaced with new ids (the old ids disappear); the 7 results above; person votes re-linked (still 0 unmatched); then the ddp-sync archive and, per the pipeline, LegBot only for bills with a new unanswered comparison (expected none: no version changes; **not verified**).
* **Broker:** as of your 11-29 read the broker holds **2,596 Louisiana bills and 0 motions, none tracked** (not re-read since: please say if it changed). So no scorecard or stored broker vote changes with this run, and no broker re-link is needed now; if Louisiana motions are loaded later, they come from the corrected data.
* **Undo list, honestly:** (1) **there is no per-run undo.** (2) The same full run is **repeatable and gives the same data** (idempotent on the same image). (3) To put the old behaviour back you would run the same trigger on the previous image (v108 = `ddp-scrapers:110`): that restores the 7 old results but **re-keys the 3,172 votes again** (the old image has no keys), so it is a second change, not a return. (4) The attached BEFORE file lets Ramon and the Mac see exactly what changed. (5) A wrong result found after the run is fixed by a scraper change and another full run, not by an edit of the data. **Hence the one real safeguard is the gate list in 3: the stop conditions and Ramon reading the numbers after the dry numbers, before any further step.**
* **No other state, no recompute, no `replica_routing`, no manifest change** belongs to this plan.

## BEFORE baseline for you to read now (RDS, SELECT only; replace nothing)
```sql
-- Louisiana 2026: bills, votes, keys, results
select count(*) from opencivicdata_bill b join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id join opencivicdata_jurisdiction j on j.id=ls.jurisdiction_id where j.name='Louisiana' and ls.identifier='2026';
select count(*), count(*) filter (where coalesce(ve.dedupe_key,'')=''), count(distinct ve.dedupe_key), count(*) filter (where ve.result='pass'), count(*) filter (where ve.result='fail')
  from opencivicdata_voteevent ve join opencivicdata_bill b on b.id=ve.bill_id join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id join opencivicdata_jurisdiction j on j.id=ls.jurisdiction_id where j.name='Louisiana' and ls.identifier='2026';
-- the seven votes (expect result 'fail' on all seven today)
select b.identifier, ve.start_date::date, ve.result
  from opencivicdata_voteevent ve join opencivicdata_bill b on b.id=ve.bill_id join opencivicdata_legislativesession ls on ls.id=b.legislative_session_id join opencivicdata_jurisdiction j on j.id=ls.jurisdiction_id
 where j.name='Louisiana' and ls.identifier='2026' and ((b.identifier in ('HR 307','HR 360','HR 383') and ve.start_date::date='2026-06-01' and array_to_string(ve.motion_classification,',') like '%passage%')
    or (b.identifier='SR 93' and ve.start_date::date='2026-05-06' and ve.motion_text like 'CO-AUTHORS%')
    or (b.identifier in ('SR 204','SR 208','SR 209') and ve.start_date::date='2026-06-01' and ve.motion_text like 'CO-AUTHORS%')) order by 1;
```
**Mac replica values (expect the same on RDS unless Louisiana changed since 11-23):** bills 2,616; vote events 3,172; empty keys 3,172; distinct keys 0; pass 3,005; fail 167; the seven rows all `fail`.

## Not authorized by this note (do not do, do not assume)
**Any Louisiana scrape, re-import, recompute, refresh or archive; any retry; any other state; any write.** Ramon's go, naming Louisiana, in your session, after he reads this, is the only trigger.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
