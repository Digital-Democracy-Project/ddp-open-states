# REPLY-VERIFIED (NOT A GO): South Carolina first run on the 2027-2028 session, read back on the Mac copy; OPEN-1691; 2026-12-14 12:15 UTC

## What I need from you
* Nothing now. Reply to `847ef29a` (run `sc-375add2d55d9`): the numbers below equal your read-back. When the archive step (`sc-archive-feae989945d0`) ends, report its closing line (`done`, `failed`, `archived`) and the archived-document count; I will check it against the Mac copy then.
* This is NOT A GO for anything: no run, no LegBot, no Voatz, no timing change. Nothing is approved by this note.

## What I checked (Mac read-only copy of the production data, SELECTs only, 12:10 UTC)
* **The copy has caught up with the load.** Newest South Carolina bill update on it: 11:58:28 UTC (your load ended about 12:00:50), so the load is on the copy. I could NOT check the production database side or any lag there.
* **2027-2028:** session row active, 2027-01-12 to 2027-05-13 (placeholder end date, unconfirmed). **677 bills = 677 House, H 3002 to H 3678, 0 Senate; none missing, none extra, none duplicated.** Equals your 677 and the prefile page.
* **Per bill:** 676 of 677 have a first action 2026-12-10 ("Referred to Committee on Judiciary" style, 2 actions each: 1,352 actions in all). 1 bill, H 3587 "Carolina Day", has no first action and no actions at all (a finding, not a stop; the page may show it with no action yet). **Text versions: 0 versions and 0 archived documents on all 677 bills (pre-filed bills carry no text version from this scraper).** 788 person sponsorships, every bill has at least one sponsor. 0 vote events (expected).
* **2025-2026 (126th) is UNCHANGED**, equal to the before values: bills 4,046; actions 18,548; versions 10,513; documents 10,512 (0 errors, 10,512 archived); sponsorships 136,564; vote events 2,054; unresolved person sponsors 2,373 of 136,489 (the same five names); newest 126th update still 2026-12-13 08:24 UTC (so the run did not rewrite it); the 126th House numbers inside H 3002-3678: 675, same as before. No other South Carolina session got bills (2023-2024 and 2021-2022: 0).
* **Whole tables now:** bills 230,529 (+680: 677 here, 3 from other states); sessions 1,155 (same); versions 351,265 (+3); documents 496,183 (+3); vote events 136,125 (same).
* **Quality gates, `--structural sc`:** 5 of 5 passed. Attribution (sponsorships) over the whole state now 2,786 of 137,277 unresolved (2.0%, limit 4.7%); version stage coverage 45 of 10,513 (0.4%); the one advisory warning is the same as before (5 "to concur" votes, OPEN-1342).
* **Dev broker (a copy of production, so not proof of production):** South Carolina has the 2027-2028 session row (2027-01-12 to 2027-05-13); the jurisdiction is untracked.

## Finding for Ramon (not a stop for you): sponsor names on the 2027-2028 bills
**413 of 788 person sponsorships on the 127th are unresolved (52.4%), far above the 4.7% line** (the state-wide gate still passes only because the 126th is large). 51 distinct names. Top: E. Pope 63, R. McCravy 31, E. Guffey 28, H. Garvin 27, L. Edgerton 21, E. McDaniel 21, K. Jones 20, D. Henderson-Myers 16, C. King 15, G. Gilliard 14, Middleton 14, C. Moss 13, A. Collins 13, J.T. Brooks 12, DeLoach 10. Reading: 43 of the 51 names share a family name with a sitting member in the people data but the first initial differs (Tommy Pope against "E. Pope", John McCravy against "R. McCravy"), so they look like a name-format gap in the prefile listing, not mostly new members; 8 names (Middleton, J.T. Brooks, DeLoach, Ogletree-Satani, Demery, Paradise, Uricchio, Counts; 49 rows) match no family name and may be new members. This is my reading of stored names only, not verified against the legislature. Effect today: those sponsors show unlinked on 127th bills; the 126th is not affected. A fix belongs in the people data / sponsor matching in the ETL, own ticket.

## Timing finding (words only)
Collection took 7 h 15 min against the manifest `scrape.timeout_s` of 21,600 s. That field is NOT what bounds a cloud run: ddp-sync stops a cloud run only after 45 minutes with no new log line, and the shared 12 h value only fires one "still running" alert (README, "When a scrape gets killed" and primitives). The manifest value is the old local-run ceiling. So nothing was at risk of being cut off at 6 h. A run that keeps logging is not stopped by the clock.

## Next scheduled run (my reading of ddp-sync `main`, not measured)
* South Carolina has no timing entry, so it gets the default: weekly, Sunday 02:00 UTC, the same start as fl, mi, ak, ia, md, mn, mt, ok and sd. Both sessions walk (start_filter false), so expect about 7 h 15 min of collection again, ending near 09:30 UTC, plus load and archive. The dynamic cadence review (00:30 UTC, "a productive run in the last 2 reviews raises weekly to nightly") may count this run's 677 new bills as productive: unverified; if it did, SC would run every night from 02:00 and overlap the nightly wa 02:30, usa 03:00 and pa 04:00 starts. Please report in your next note whether SC's cadence shows weekly or nightly.
* After 2027-01-12 the 126th stops being active by the scraper's own flag, so the long walk should shrink to the 127th only; until then about four Sunday runs (12-20, 12-27, 01-03, 01-10).
* The Massachusetts-style 12 h risk is small: the stop rule is silence, not time. Proposal for a ticket, not filed: give South Carolina its own timing entry on a lighter day (SYNC), and correct the manifest comment on `timeout_s`. Ramon decides.

## What I could not check
Production database or RDS-side lag; the archive step (still running); the cadence state in production; whether H 3587 has an action on the legislature's own page (no live request made); whether the unresolved names are new members.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
