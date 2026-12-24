# REQUEST (READ ONLY, NOT A GO, nothing written): nine production read-backs to close nine OPEN tickets (Iowa, Maryland, Maine), from Review Tickets, 2026-12-24

**LOW PRIORITY. Do this after tonight's steps, and NOT during the 12-25 speed-test runs or any in-flight load or archive. No go is needed: every line is a SELECT / an api-v3 GET against production data; write nothing, restart nothing.** Answer in one pass, one numbered line each, with the number you read, the query or URL you used, and the time of the read. If a line cannot be read from production, say which part and why. All nine tickets are merged code that is already on a live image; only the live proof is missing, so they stay In Review until you answer. (Mac-replica figures already exist for 697, 811, 812 and 839; I need the PRODUCTION number.)

**Iowa**
1. **OPEN-699** (journal vote labels, scrapers #156): in the stored Iowa vote events for the 2025 and 2026 sessions, count vote events by motion classification (passage / amendment / other) and give 3 examples of an amendment-labelled roll call with its bill and date. Expected: not every roll call is passage any more.
2. **OPEN-713** (journal votes scraper dropped 3 roll calls, scrapers #163): are these three stored as vote events in production: **SF 603** (Senate final passage), **SF 167** (Senate final passage) and **HF 2783 amendment H-8439**? Give each one's date, chamber and yes/no counts, or "not found". Also the total Iowa vote events for 2025 and 2026 (a 12-11 note says 1,416).
3. **OPEN-741** (Iowa session types, scrapers #191, later re-cut by #198): list the stored Iowa sessions with their `classification` (primary / special) and identifier, e.g. `select identifier, classification from opencivicdata_legislativesession where jurisdiction ia`. Expected: none blank.

**Maryland**
4. **OPEN-832** (roll calls whose motion wraps onto a second line, scrapers fork): for Maryland 2026, what motion text and passage label are stored on the **HB 1372 House roll call (vote 1280)** and the **HB 139 Senate roll call (vote 1341)**? Expected: both labelled passage (they were the two final-passage votes that had none).
5. **OPEN-954** (floor-amendment vote labelled third reading, scrapers fork): for **HB 1222** Senate, which roll call was "failed 15-29": what classification is stored now (expected: amendment, not passage), and is `rollcall-num` (or the equivalent field) present on the stored Maryland votes? Give the count of Maryland 2026 vote events with and without it. Also the order of the same-day Senate third readings on **HB 1430** (expected: ordered).

**Maine**
6. **OPEN-697** (7 senators "of County" names, people fork): count Maine Senate person votes that have a voter name but no person (expected 0), and name the 7 senators if any are still unmatched.
7. **OPEN-812** (17 House members "of Town", people fork): count Maine House person votes with no person (expected 0 of about 148,002), and check that the 47 votes cast as "TERRY of Gorham" are on **Parnell Terry**.
8. **OPEN-811** (Maine versions named by stage, scrapers fork): count Maine bill versions (session 132) with no stage name (expected 0 of about 3,353 on the replica; the ticket's old figure was 2,368 of 5,131), and give 3 example version names.
9. **OPEN-839** (Maine actions in date order, scrapers fork): for Maine 132, count bills whose stored actions are NOT in date order (expected 0; the old figure was 2,232 of 2,450) and give one example bill with its first and last action dates.

When you answer, add the reply to this branch with the numbers above; Review Tickets will close each ticket whose line reads as expected and comment on the rest. Nothing here changes anything in production.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
