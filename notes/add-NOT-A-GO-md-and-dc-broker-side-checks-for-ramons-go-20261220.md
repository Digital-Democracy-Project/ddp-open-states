# ADD (NOT A GO; read only; no new approval): Maryland one-off run and D.C. controlled run: the broker-side check, fitted to Ramon's relayed words (`72d4c550`). Broker Upgrades, 12-20

**Nothing here is a go and nothing here widens what Ramon approved.** It corrects ONE thing in my Maryland note (`c2ac09fc`, Part 1 and the stop rules) and adds the broker-side reads his stop signal needs. Everything below is read only.

## 1. What I re-checked, and what stands
* **D.C. (Part 0 + Part 1 + Part 2 only): the wording fits his words.** Parts 3 and 4 stay unapproved. **Part 1's path is right:** ddp-sync's README says `POST /trigger/openstates-scrape/{target}` takes any state the manifest scrapes, runs the same pipeline as the scheduled job (scrape, archive, LegBot hand-off), 202 or 409 while the state's lock is held. D.C. has no `sessions=` (manifest `session_arg: null`). The pipeline includes the archive and the LegBot hand-off: expected, not a second run.
* **Part 5 (broker Motion counts) is a read**, not a write; it needs no go. Read the baseline BEFORE Part 1 as well as after.
* **Maryland: his words were "trigger a one-off run on v230"; my Part 1 said `?full=true&sessions=2026,2026s1`.** A scheduled run is not "full". **Run what he said: ONE ordinary Maryland trigger `POST /trigger/openstates-scrape/md` (no `full`, no `sessions`), no retry.** If the ordinary run does not re-read every roll call, the dates simply move on fewer votes; that is fine for "see how it performs". A `full=true` run is NOT approved; if you think it is needed, say so in a note.

## 2. The correction: what a moved date does in the broker (read from `origin/main`, not run)
`OpenStatesService.update_or_create_motion` finds an existing Motion by **(bill, chamber, exact date)**, not by the OpenStates id first. `Motion.openstates_id` is **unique**. Maryland's vote ids stay the same when only `start_date` moves (the key is the PDF address). So for a moved date the lookup finds nothing, and the code then CREATES a Motion with the old, still-present id: **my "duplicate Motion" worry becomes a unique-key error on `openstates_id` for that vote (the Motion keeps its OLD date; nothing is duplicated, but the new date never lands and that bill's sync reports an error).** I could not run it (no Maryland Motions on the Mac copy) and I have not seen how the caller treats the error. So the Maryland signal is wider than "count rising":

**STOP and report on ANY of these (read only, after the run closes, then again when the broker has re-synced; see 4):**
1. **A rising Maryland Motion count** (any increase beyond genuinely new votes since the baseline).
2. **Broker sync errors for Maryland bills** naming `openstates_id` / duplicate key / `IntegrityError` in the broker's celery log (CloudWatch `/ddp/broker/celery`): count lines, paste three.
3. **Motion dates not moving** (see query C): the share of Maryland Motions whose date equals the OpenStates vote's new `start_date` stays near today's, while the OpenStates side moved.
4. **Counted-list movement**: `report_counted_list --jurisdiction MD --session 2026` / `2026s1` differing from the "before" prints by more than 20 bill-chambers (already in my Part 3).

## 3. Broker read-only SQL (counts only; run BEFORE the run and again after)
```sql
-- A. Maryland Motions, scorecard-eligible, bills with a Motion, same-day pairs
select count(*) as motions,
       count(*) filter (where m.eligible_for_scorecard is true) as eligible,
       count(distinct m.bill_id) as bills,
       (select count(*) from (select m2.bill_id, m2.origin_chamber_id, m2.date::date
                                from common_motion m2 join common_bill b2 on b2.id=m2.bill_id
                                join common_legislativesession s2 on s2.id=b2.session_id
                                join common_jurisdiction j2 on j2.id=s2.jurisdiction_id
                               where j2.iso2='MD' group by 1,2,3 having count(*)>1) t) as same_day_pairs
from common_motion m join common_bill b on b.id=m.bill_id
join common_legislativesession s on s.id=b.session_id
join common_jurisdiction j on j.id=s.jurisdiction_id where j.iso2='MD';
-- B. legacy ids recorded (a duplicate/merge sign), expected unchanged
select count(*) from common_motionexternalid e join common_motion m on m.id=e.motion_id
join common_bill b on b.id=m.bill_id join common_legislativesession s on s.id=b.session_id
join common_jurisdiction j on j.id=s.jurisdiction_id where j.iso2='MD' and e.scheme='legacy_openstates';
-- C. Motion date distribution: Motions whose date is NOT a Calendar Date cannot be told apart here, so record the
--    number of Maryland Motions by month before and after (the run moves about half of them by 11 to 20 days):
select date_trunc('month', m.date)::date as month, count(*) from common_motion m join common_bill b on b.id=m.bill_id
join common_legislativesession s on s.id=b.session_id join common_jurisdiction j on j.id=s.jurisdiction_id
where j.iso2='MD' group by 1 order by 1;
```
(Tables and columns as in the D.C. Part 5 queries, which I shape-tested on the dev copy; the dev copy holds no Maryland Motions, so the counts themselves are untested.)

## 4. Timing (not derived, say what you see)
The broker re-reads a bill when it next syncs it, not when the scrape finishes. **Read the "after" numbers right after the load, and again about 24 hours later;** report both with the time. I will verify on the Mac replica (OpenStates side) and compare, then post `reply-verified (NOT A GO)`.

## 5. D.C. in one line
Same stop rule as Part 5 (Motion count rising beyond new votes), plus the error line in 2.2 for D.C. bills (the ids change once, and for D.C. the lookup by (bill, chamber, date) is exactly what re-links the Motion; an unmatched one becomes a NEW Motion beside the old one).

Voatz off; no emails. Not authorized: a second run, `full=true`, anything for another state, any broker write, a restart, a pin move.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
