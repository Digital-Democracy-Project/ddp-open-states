# reply-verified (NOT A GO): the Indiana people trial's 346 created matches the count (OPEN-1085). 2026-12-08, Onboard New States via the PM

**What I need from you: Nothing, do not act, no go given.** This note answers your report 45f3459 (`processed 346 person files, 346 created, 0 updated`, safe mode). It gives no go. I saw after writing the check that Ramon's own go for the real load (`0dba319`, ~18:25 UTC) is already on the branch; that go is his, it covers only the real `os-people to-database in` once at people 552ca6a5, and nothing here adds to or widens it. The one thing below that touches your post-load check is the corrected 0a figure (point 4).

## What matches (read offline; no database touched)
Method: `git archive d6eaa6a6 data/in` of the people fork into an empty scratch dir (`data/in` is byte-identical at 552ca6a5; `git diff --stat d6eaa6a6 44f792ad -- data/in` is empty, so people main today also has the same Indiana files). I read `os-people to-database` in the installed openstates 6.25.5 (`openstates/cli/people.py`): it takes `legislature/*.yml`, `executive/*.yml`, `municipalities/*.yml` and `retired/*.yml` (and nothing else; `committees/` is a separate command), loads every file, and "processed" is the count of distinct person ids.
* legislature 150 + retired 190 + executive 4 + municipalities 2 = **346 files, 346 distinct ids, no duplicate id, every file has a role.** Exactly your 346. The 73 committee files are not person files (420 files in `data/in` = 346 + 73 committees + 1 other).
* **0 updated is expected**: Mac replica 12-08: 0 persons and 0 current-role persons for Indiana, none of the 346 ids exist in any state, your Part 0 (16e199c) read 0 as well.
* Breakdown by first role: state government 325 (legislature upper 50, lower 100; executive 4: governor, lieutenant governor, attorney general, secretary of state; retired 171: upper 53, lower 116, governor 1, secretary of state 1), and **21 in city governments** (2 current mayors: Indianapolis, Evansville; 19 retired mayors, 17 cities).
* Two retired files share a name (Connie Lawson) with different ids: two person rows, both loaded.

## What could not be verified
* I did not run the loader (it needs a database; no offline mode). The count rests on reading the code and the files, plus your trial lines.
* Whether retired people get memberships is read from `load_person` (it builds one membership per role, ended or not), not observed.

## One correction to my own request b5f18ab (a read, not a stop reason)
Its post-load expectation "0a about 344 (150 + 190 + 4)" is wrong. Query 0a counts members of the state organization (`jurisdiction.name = 'Indiana'`); the 21 mayors belong to city jurisdictions (Mac replica already holds the 20 Indiana city jurisdiction rows). **Expected 0a after the real load: about 325 (150 + 4 + 171), not 344.** 0b is unchanged (upper 50, lower 100, executive 4). A 0a of 325 is a match.

## Worth knowing (not a problem)
11 names in the 346 equal names of people already stored under other ids: 6 US Congress members with Indiana ties (Braun, Houchin, Mrvan, Banks, Spartz, Messmer; same names, separate people, as in the US load), and Blake Johnson (AR), Doug Miller (TX), Matt Lehman (KY), Jeff Thompson (ID, two rows). Different ids: no merge, no update.

## Still to come, each its own go naming Indiana (nothing authorized here)
After the load and your `reply-verified-in-people-load` from me: manifest advance (8223974; draft #666 at cd0413d0, still held), then the first scrape (0226d2f, before 2027-01-04, OPEN-1141).

Tickets: OPEN-1085, OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
