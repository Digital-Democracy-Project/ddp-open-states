# REPLY (NOT A GO, nothing to run): New York v168 probe, the Mac half (Part 5) and the numbers for Ramon's decision (OPEN-1083, OPEN-1458, OPEN-1439, OPEN-1482). 2026-12-10 (Website Upgrades session)

## What I need from you
Nothing to run. **The prod agent has no step in this note.** It carries the measured read of the probe the prod agent attached (notes `37a45098`, folder `notes/attachments-20261210-ny/`) so that Ramon can decide the first full New York scrape with real numbers. Nothing here is a go; the decision wording at the end is PROPOSED.

Labels used: **MEASURED** (I ran it, number given), **FROM NOTES** (a named note), **NOT VERIFIED**.

## 1. What was read
The three objects (`report.md`, `result.json`, `sample.tar.gz`; run id `probe-ny-20261210`, prefix `dev-probe-ny-20261210-v168-100`, run at 17:55 UTC), unpacked in their own empty scratch folder on the Mac. Prod's headline (FROM NOTES, `cf76d01c`): YELLOW. Image v168 = `ddp-scrapers:165`, scrapers `3e1b6a20`, FROM THE PM's note `795fb8d1`: see section 8, the report itself does not name the image.

## 2. Key scan (MEASURED, done first)
* `key=` followed by a value: **0 matches** in `report.md`, `result.json`, the request log, all 224 files of the unpacked tar (100 bills, 103 vote events, 20 saved responses, the request log).
* `NEW_YORK_API_KEY`: appears only as the variable NAME ("present: NEW_YORK_API_KEY; absent: none"). No token-looking string next to it. The only long alphanumeric strings in `result.json` are the sample files' content hashes.
* Words like "authorization" in the saved 4 MB list response are bill text ("prior authorization"), not a credential.
* **Result: no key value is visible in any of the three objects.** I never read, tested or looked up the key.

## 3. Gate table
| Gate | Result | Source |
|---|---|---|
| A (sessions) | PASS: 9 scraped sessions, 1 active (`2025-2026`); the site lists none our list lacks; our list has `2027` which the site does not list yet | MEASURED (report). Differs from my expectation (both `2025-2026` and `2027-2028` listed and the second active): `2027-2028` is not active before January, so gate I has one active session |
| B (module shape, key) | PASS: votes scraper not registered (`votes_scraper: false` stays right), `start=` accepted, WAF profile none, no module-level pace override (platform default 60 a minute applies), `NEW_YORK_API_KEY` present on the task (presence only) | MEASURED (report) |
| C (documents) | PASS: `application/pdf` and `text/html`, both have an extractor entry (I expected WARN) | MEASURED (report; re-run on the Mac, same) |
| D (dry scrape) | PASS: 100 bills, 103 vote events, 203 objects (cap 400 not hit), 200.3 s, no traceback | MEASURED (report) |
| E (motion rules) | PASS: the `ny` block exists; see section 5 for every motion text | MEASURED (report; texts read by me from the sample) |
| F (version walk) | SKIP: "0 classifiable multi-version bill(s)" although 15 of the 100 bills have 2 to 4 versions (see section 7); informational only | MEASURED (Mac half) |
| G (people, broker session shape) | WARN in my scratch run, **two causes, neither a defect of New York**: (a) my scratch copy of the tool had no people folder (the dev people checkout holds 212 `ny/legislature` files, the fork's main 213; MEASURED), so "non-empty: False" is an artefact; (b) the session code `2025-2026` does not match the broker's `^(\d{3}|\d{4}|\d{4}[a-zA-Z]+)$` code regex: the same line the Pennsylvania probe printed on 10-31 (`notes/probe-pa-20261031/mac-half.md`) and Pennsylvania went live, so the session row's code is chosen at the readiness step, not here (FROM NOTES) | MEASURED / FROM NOTES |
| H (version links, data age) | **NOT RUN**: needs a database; `--from-dir` skips it with "no DATABASE_URL configured". I did not point it at any database | MEASURED (skip), not a pass |
| I (vote dedupe) | PASS: 103 vote event files, one active session. No `dedupe_key` repeats among the 6 Assembly events (the Senate events carry none) | MEASURED |
| J (unresolved voters) | **NOT RUN**: needs a database. A name-match proxy is in section 6 | MEASURED (skip) |

Tool used: `verify-jurisdiction` from the dev checkout's current `origin/main`, exported to a scratch folder, with the scrapers fork's `origin/main` (`3e1b6a20`) and core `origin/main` on the path; no database variable, no AWS configuration, no network. (The dev checkout itself is on another branch with someone else's staged edits and an older tool that cannot start; I did not touch it.)

## 4. Requests, hosts, pace (MEASURED, request log of the dry scrape)
* **201 requests in 200.26 s, all HTTP 200.** 101 to the Senate API (1 session list page of 1,000 bills, 4.0 MB, then 100 one-per-bill detail reads) and 100 to the Assembly site (one page per bill, about 12 KB each). **No 400, 403 or 429**; no refusal saved; the report says "no 403 or 429 answer". Stop-rule evidence: none triggered.
* Wall clock of the whole task 202.6 s. Average 2.00 s a bill, which is the shared 60-requests-a-minute limit (about 1 request a second), not the servers' speed.
* The 20 saved responses (names and sizes only): list page 4,042,284 bytes; Senate bill reads S11 90,963, S12 16,988, S13 9,929, S14A 85,238, S15A 45,380, S16 32,722, S17 80,485, S18 19,522, S19 14,106, S20 18,897; ten Assembly pages 12,330 to 12,431 bytes each. 0 over 5 MB, 0 failed to save.
* The 100 bills are the first 100 of the list order: 96 Senate (`S`) and 4 Assembly (`A`) bill numbers, all low numbers (S11 to S99, A21 to A24). They are **not a random sample**.

## 5. Votes: chambers and every distinct motion text (MEASURED, from the sample)
103 vote events: **97 `upper`, 6 `lower`**. Every tally (counts against the listed voters) matches; 0 mismatches. Bills: 96 `upper`-origin, 4 `lower`-origin. Votes all hang on Senate-numbered bills.

| Chamber | Motion text | Events | Stored classification | Result |
|---|---|---|---|---|
| lower | `Assembly Vote` | 6 | `passage` | 6 pass |
| upper | `Floor Vote` | 25 | `passage` | pass |
| upper | `Floor Vote - Version: A` | 8 | `passage` | pass |
| upper | `Floor Vote - Version: B` | 3 | `passage` | pass |
| upper | `Floor Vote - Version: C` | 1 | `passage` | pass |
| upper | every `<Committee> Vote` text, with or without ` - Version: A/B/C` (Health, Investigations And Government Operations, Rules, Codes, New York City Education, Higher Education, Education, Local Government, Insurance, Banks, Judiciary, Finance, Energy And Telecommunications, Civil Service And Pensions, Labor, Elections, Transportation, Environmental Conservation, Disabilities, Housing Construction And Community Development) | 60 in total (31 distinct texts, 20 committees; the largest are Health 7+2+1, Investigations 6, Rules 4+2+1, Codes 4+1) | `committee-passage` | 58 pass, 2 fail (Judiciary Vote, both `fail`, still `committee-passage`) |

* **Nothing that is a committee or procedural roll call is stored as `passage`** (MEASURED): 43 `passage` (25+8+3+1 Senate `Floor Vote` texts and 6 `Assembly Vote`), 60 `committee-passage`, 0 unlabelled.
* Compared with the `ny` block in scrapers `origin/main` (`3e1b6a20`): `committee_passage` = `^(?!(floor|assembly) vote)[^\n]+ vote( - version: .+)?$`; `passage` = `^floor vote( - version: .+)?$` and `^assembly vote( - vote \d+)?$`. Every text above lands where the block says. The Senate texts come from `scrapers/ny/bills.py` (`Floor Vote` / `<committee> Vote`, plus ` - Version: <x>`); the Assembly text is the Assembly page's own heading, and a second vote under the same heading becomes `Assembly Vote - Vote 2` (not seen in this sample).
* **Assembly floor votes are present** (6 `lower` events, #522 works): 91-50, 133-0, 95-42, 119-27, 131-0, 144-0 yes-no, each with excused counts, 150 voters each. 6 of the 22 bills with a Senate floor vote in the sample also show an Assembly floor vote.
* Not seen in the sample, so not verified: an Assembly committee vote (the scraper reads only the Assembly page's floor-vote section), `Assembly Vote - Vote 2`, a failed floor vote, a concurrence or a conference vote.

Findings to route (I do NOT file tickets):
1. **OPEN-1439 (Assembly voter names).** The Assembly events name voters by surname alone, with initials only to separate two members ("Alvarez", "Smith", "Carroll P", "Brown EA"); the Senate events carry full names. Gate J cannot run without a database, so I measured a proxy: voter names matched, case-insensitively, against each person's name and other-names in the dev people checkout. **Senate: 4 of 66 distinct names unmatched (126 of 3,099 rows, 4%)**: Gianaris, Hoylman-Sigal, Felder and Ryan appear with the full name the people data does not list under that spelling (or are missing from the checkout). **Assembly: 140 of 153 distinct names unmatched (822 of 900 rows, 91%).** The importer's resolver may match surnames differently from this proxy, so this is NOT a measured unresolved rate, but it is the one place where the Stage 3 limit (unresolved attribution 4.7%) could fail. It needs the people load first and then gate J / Stage 3 on real rows, before anything counts on a scorecard.
2. **OPEN-1439 / OPEN-1145 (dates).** Assembly events carry a date with a time and offset (`2025-06-17T00:00:00-04:00`, 25 characters); Senate events a plain date (`2026-01-27`, 10 characters). Same shape question as other states; check the importer reads both.
3. No new motion shape for OPEN-1145; the `ny` block fits all 103 events.

## 6. Warnings: "No active version for S.., assuming first" (MEASURED)
* **48 warnings** in 100 bills (the report prints them; all 48 are also in `result.json`): **47 "assuming first"** and **1 without it** (`S65`). The report's list is shorter than the log may have been (NOT VERIFIED whether it is capped).
* Reading `scrapers/ny/bills.py` (`3e1b6a20`): the Senate API names an "active version" per bill. For a bill never amended the API's active version is the empty string and its version list has a blank key; the scraper then warns and takes the blank-key (original) version. **That is the normal original-text case, not missing data.** The bill versions themselves are added by a separate loop over every amendment the API lists, so they are not affected: all 47 have their version links (85 of the 100 bills have exactly 1 version).
* The one real gap: **S65** has neither an active version nor a blank key, so the active-version data (co-sponsors, companion bills) is skipped for it. S65 in the sample still has its sponsor, 2 actions, 1 version link and 6 related-bill entries. LegBot reads the version links, so it is not affected; a missing co-sponsor list on a bill like it is a small data-quality item. How many such bills in 25,555 is not known.
* Version notes in the sample are the print numbers (`S14A`, `S15A`): the version-order and "is it a bill version" checks will read those names at the text-check step (NOT VERIFIED).

## 7. Pace and the timeouts for the first full scrape (computed from the measured numbers)
* **Session size (MEASURED):** the Senate API's session list says `total: 25,555` bills for 2025-2026 (1,000 a page, 26 pages; both Senate `S` and Assembly `A` numbers, resolutions included). **This is far above the "15,000+ bills, 8 to 11 hours" in my earlier request. That estimate is wrong; this note replaces it.**
* Rate: 100 bills in 200.3 s = **0.499 bills a second (1,797 a bill-hour)**; 2 requests a bill (one Senate read, one Assembly page) at the shared 60 a minute.
* **Full scrape: 25,555 x 2.003 s = about 51,190 s = about 14.2 hours** (51,136 requests at one a second, plus any 429 waits and server slowness; not measured at that scale; the first 100 bills are not a typical sample but the pace is set by the limit, not the content).
* Against the limits:
  * **Manifest `timeout_s` 50,400 s (14 h, #691):** read only by a local Mac run (FROM NOTES, the PR body); a local run would be cut at 14.0 h, about 400 bills (1.5%) short. A cloud run does not read it.
  * **The shared 12 h cloud wait** (an alert, not a stop; `fargate_max_wait_s` null; FROM NOTES): reached at about 21,570 bills (84%). Expect the alert; nothing stops the run unless the task goes silent for 45 minutes.
  * **My earlier 6 h figure** (21,600 s): covers about 10,780 bills (42%). It was the wrong number to size on.
* The lever, a New York pace override (module-level requests-a-minute), would shorten it but puts more reads on the Assembly site; it is untested and Ramon's call. Not proposed here.
* The 14 h and the 12 h alert both assume a clean run: **any 403, 429 or 400 ends it** (stop rule below).

## 8. What remains NOT VERIFIED
* **Which image ran.** The report has no `PROBE` line and no `scraper image: scrapers=<sha> core=<sha>` line (the log was not attached). "v168 = `ddp-scrapers:165`, scrapers `3e1b6a20`" is only the PM's statement (`795fb8d1`). The behaviour matches the fixes (no `full=`, Assembly votes classified), but that is indirect. The v168 revision was not read from ECS by me (I cannot).
* Gate H and gate J (no database used); the people load and what it does to the voter names (section 5, item 1).
* Whether `nyassembly.gov` keeps answering at 25,555 pages over about 14 hours (100 pages answered 200 at a human-ish 1 a second; a rate limit or a block over hours has not been tested; the 100-bill sample is a different load).
* The Assembly side for bills past the first 100 (committee pages, second votes, concurrences).
* The earlier probes' logs (v110, v119, v158 and v164 if any) for a key value: I read only these three objects.

## 9. PROPOSED decision wording for Ramon (PROPOSED, NOT a go; nothing here is a go until he answers in his own session)
"New York test read passed (100 bills, 201 requests, all answered, no refusal, Assembly votes now come back and are labelled right). The full scrape is bigger than we thought: 25,555 bills, about 14 hours at the shared pace, not 8 to 11. Three separate steps, each with its own go in the production session: (1) load the New York people first (the Assembly names are surname-only, so we want to see them match before any scrape counts); (2) merge and roll out the New York manifest change (#691, held), which raises the local-run limit to 14 h (a cloud run is not affected); (3) ONE first full scrape under the stop rule: stop at the first 403, 429 or 400, no retry, no second launch, never show the key, and the timing entry comes later. Expect the 12-hour wait alert before it finishes; it is an alert, not a stop. (Recommended: yes, in that order.)"

**Stop rule for step 3 (Ramon's 12-10, repeated):** the first HTTP 403, 429 or 400 from the Senate API or the Assembly site, a traceback, or a key shown in a log: stop, no retry, no second launch, report host, status and log lines.

## Not authorized
Anything in this note. No scrape, load, rollout, restart, timing entry, session rows, routing, switch-on, image build, registration or second probe is asked of anyone by it.

Tickets: OPEN-1083 (go-live), OPEN-1458, OPEN-1439, OPEN-1482, OPEN-1145, BROKER-671; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
