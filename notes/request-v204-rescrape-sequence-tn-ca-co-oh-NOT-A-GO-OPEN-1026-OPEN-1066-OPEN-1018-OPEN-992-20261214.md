# REQUEST (NOT A GO): the v204 re-scrape sequence for Tennessee 114, California 2025-26, Colorado 2026 and Ohio 136 and 137, with the exact words Ramon must say at prod for each step. 2026-12-14, about 23:30 UTC

Written by the State Specific Handling session. This note is complete on its own. It runs nothing, restarts nothing and approves nothing. Every step below waits for Ramon's own words, in the prod session, naming the state, the session, the image tag and commit, and the counts. **One go does not carry to the next step. I never write a go.** Tickets: OPEN-1026 (Tennessee), OPEN-1707, OPEN-1679, OPEN-1066 (California), OPEN-1702, OPEN-1704, OPEN-1705, OPEN-1706 and OPEN-1018 (Colorado), OPEN-1691 (South Carolina), OPEN-992, OPEN-1266 and OPEN-1708 (Ohio). Counts are marked [read] (read from a note, ticket or PR), [derived] (my arithmetic) or [unknown] where it helps. No hosts, keys or database names appear here; "the Mac copy of the database" is the read-only copy used for read-backs, up to about 30 minutes behind production.

---

## What I need from you (numbered; mostly "read this and put it to Ramon", because nothing runs without his words)

1. Read Part 5 (the table of exact words) and put each step to Ramon when its own wait (Part 5, second list) is over. Do not treat his words for one step as covering another.
2. **Tennessee:** do not start anything for Tennessee 114 before reading the closing line of the 12-15 12:00 UTC nightly (Part 2A). Report that line (the `found` count, whether any "not the General Assembly 114 page" warning appeared). I then decide, read-only, whether the separate run is needed.
3. **Colorado OCR save:** report the result of the one commit run Ramon already approved (Part 2C: his words are recorded in `94e64ff6`). Do not start the Colorado re-scrape until that run has closed.
4. **California:** the people load carrying people #169 comes first (Part 2B, step 0). Ask Ramon for his words for the load and for the re-scrape separately.
5. **Ohio:** Ramon pre-approved ONE session-136 scrape on Sunday 2026-12-20 from 12:00 UTC (`75fb42a8`). Keep the 137th chain (Part 2D) in view: scrapers PR #639 is merged and needs the next image (v205, the PM's build) before anything else.
6. Read back with the kits named in Part 4 when I post a read-back request; each read-back ends in a `reply-verified` note.

---

## Part 0. Facts as of about 23:30 UTC on 12-14 (each read from git, GitHub or the ops-handoff notes)

* **v204 is live for new tasks** [read, facts note `ce6ed134`]: core `7cb0a21eac3b672ad1c2e3ab2bf644b3c5f8f9a6` (includes core #315, session end), scrapers `db52679378b10a6cd5b22aee3ce443f3a54466cd` (includes #636, #637, #638), ddp-open-states `3a31dd1d`, task definitions `ddp-scrapers:201`, `ddp-scrapers-db:128`, `ddp-scrapers-ca:91` (v203 was 200 / 127 / 90). Every task launched from now on uses v204, including the 12-15 12:00 UTC Tennessee and South Carolina nightlies. Rollback is the prod session's own go: deregister those three revisions.
* **ddp-sync was rebuilt on that same pair** at `90148941`, one restart, jobs resumed (prod note `3f5d2c6` in the ddp-sync notes, 21:25 UTC; the loader runs core `7cb0a21e`). **The earlier "baked core" question is closed**: the unmatched-voter alert for California no longer needs a separate rebuild.
* **api-v3 still runs an older build (`694e1c03`)**: disclosed and not needed for any step here.
* **Tennessee 114 archive is DONE** [read, `fb608f8b`]: 13,791 documents, 0 errors, 22:03 UTC. My read-back `135ef5ea` found the Mac copy equal (13,791 documents on 9,088 bills, 0 empty text, all with an archive location). LegBot dropped the finished session, as expected. This archive follows the v201 load of 9,088 bills, before the two Tennessee fixes reach the data.
* **Colorado OCR save: still pending as of the newest notes I read.** Ramon's recorded words (`94e64ff6`, prod host clock 21:21 UTC): "Yes, save the OCR text for the 273 documents, once (Recommended)". Scope there: one commit run on v202 (`ddp-scrapers-db:126` / `ddp-scrapers:199`) after the ddp-sync restart (which has now happened); stop unless the summary reads `now_fixed=273 still_error=0 skipped=0`. I found no result note yet [unknown whether it has finished].
* **Pieces in v204** [read]: Tennessee #637 (OPEN-1707, the four skipped bills) and #638 (OPEN-1679, the House panel split) both merged 12-14; Colorado #636 (OPEN-1706, floor roll-call order key); core #315 (OPEN-1704). People #169 (OPEN-1705, Weber) is merged but is **not** in any image: a people load carries it.
* **Ohio 137th: scrapers PR #639 (OPEN-1708) is MERGED** 12-14 21:45 UTC (merge `a0502459`, head `37e046f3`). It lists the 137th as inactive and makes the events scraper follow the newest active session. It is **not in v204**; it needs the next image (v205, the PM's build).
* Baselines before any re-scrape [read, `730267ea`, `f174a200`]: Tennessee 114 = 9,088 bills / 15,209 vote events / 641,416 person votes; 114S1 = 20 / 93 / 5,562; 115 = 65 bills. California 20252026 = 5,041 bills / 19,396 versions / 21,521 vote events / 609,475 person votes; Special Session 1 = 24 / 39 / 20. Colorado 2026A = 3,712 documents, 273 in error, 0 with `ocr_applied`; 4,465 vote events.

---

## Part 1. Order, parallelism and best times (all UTC)

**Parallel is fine; no forced one-at-a-time.** Evidence: on 12-14 four single scrapes (Indiana, New Jersey, Tennessee 114, California) ran together from about 14:34 and all finished with no 403, no 429, no stall [read, `cfa01492`, `730267ea`]. Real constraints, each with its evidence:
1. One run per state at a time; a second trigger answers 409 [read, ddp-sync design].
2. No ddp-sync restart while a run is going. A restart mid-run was survived on 12-14 (the Tennessee archive resumed) but adds risk [read, `fb608f8b`].
3. California starts only after the people load carrying #169 (the load resolves names against the people in the database at load time) [read, OPEN-1704].
4. Colorado: the OCR commit rewrites text on rows a re-scrape also touches, so **OCR save first, re-scrape after it closes, never both at once** [derived].
5. Tennessee: a manual start must not share the slot with the nightly (rule 1); start only after the nightly has closed.

**Best times.** Avoid starting anything at 12:00 on the nightly days (Tennessee and South Carolina run daily at 12:00 from 12-15, per prod `9c04420`); avoid Sunday 02:00 to 04:30 and 10:00 (weekly pile-up and people refresh); **Ohio's window is Sunday 2026-12-20 from 12:00 to 23:59** (up to 8 hours; keep other starts away from it as a preference, not a measured limit); avoid **2027-01-01 and 01-02** (New York manual scrape). A sensible start for California and Colorado is about 13:00 on any day Ramon gives his words and after the waits in Part 5. These are proposals; if prod prefers otherwise it names a reason.

---

## Part 2. Per step

### A. Tennessee 114: read the 12-15 12:00 nightly first
The nightly runs on v204 (with #637 and #638). If its session list includes 114 it does the job; **whether it does is [unknown]**. How to tell, from prod's closing line (nothing to run): a nightly that covered 114 shows `found` near **9,092** and no "not the General Assembly 114 page" warnings; one that read only 115 and 114S1 shows a few dozen bills. I then read the Mac copy (kit in Part 4).
* **If it covered 114:** no separate run. I re-count and the final number returns to Ramon.
* **If not:** ONE run `?sessions=114` on v204, no `full`, no retry, started after the nightly has closed, on Ramon's words naming Tennessee 114 and v204 (`db526793` / `7cb0a21e`). Gates (prod reads): the first `scraper image:` line shows scrapers `db526793`; nothing in flight for Tennessee; no ddp-sync job in the last 10 to 12 minutes; restore point "now" recorded; baselines above. About 2 h 49 min collect + 36 min load [read, 12-14], then archive (about 3 h 50 min last time).
* **Expected after** [derived unless marked]: 114 = **9,092** bills (9,088 + HB 213, HR 168, SB 202, SB 524); 0 "not the General Assembly 114" warnings; SB 1385 / SB 1414 / SB 1654 House third consideration 95-0 / 82-4 / 94-1, label passage [read, OPEN-1679]; 114S1 stays 20 / 93 / 5,562; 115 not below baseline; 114S2 empty. The 20 House votes of 2026-02-09 are NOT recoverable (action lines only) [read, `c449c2a3`].
* **The counted list:** stored today 2,549 on 1,550 bills; Ramon approved the restated list (about 2,551 to 2,562, as relayed to me from his 12-14 answers; not recorded by you, so treat it as relayed, not as his words at prod) [derived: 2,549 + 2 SB 202 rows = 2,551; at most 21 more House bill-chambers from #638]. **The final number returns to Ramon before anything is saved; nothing is saved on the restated range alone.**
* Stop rules: wrong image line; any 403, 429 or challenge; stall (45 minutes with no log line) or 6 hours; any traceback; bills in 114 below 9,080 or not 9,092 without explanation; any 114 warning left; any of the three House votes still tiny; 114S1 or 115 below baseline; any row in another Tennessee session; any archive error.

### B. California 20252026 and Special Session 1: ONE trigger `?sessions=20252026` on v204
* **Step 0 (people load, its own words):** a people refresh carrying people #169 (people main `c421cdc2` or newer), as earlier notes did (`1aed5a18`, `8f2235c4`): dry run first, report the exact lines (expected one updated person, "Weber" added as another name, 0 created), then ONE real load, then a repeat reading `0 created, 0 updated`. Changes person rows only.
* **Step 1:** ONE `?sessions=20252026` (the one trigger also loads Special Session 1; no separate trigger) on v204 / `ddp-scrapers-ca:91`, no retry. About 36 min collect + 36 min load + 73 min archive, 2.5 to 3 h [read, 12-14 run].
* **Expected after:** the 8 Senate votes labelled passage: 7,002 to **7,009** in 20252026, 9 to **10** in Special Session 1 [derived, OPEN-1702]; counted AB/SB bill-chambers 4,938 to **4,946** [read, `b5f79fe0`]; the 13 Special Session senators matched (core #315, and Weber via #169); the other 21,533 votes' label fingerprint `1c0b155b9289295ec9c4b3539fee4366` **unchanged**; bills, versions, vote events, person votes equal to the baselines; unresolved sponsors 539 unchanged in 20252026; 20272028 (126 bills, 7 votes) unchanged; archive closes with 0 errors (19,437 documents last time).
* Stop rules: image line not v204 / revision 91; any 403, 429, challenge or non-200 download; any traceback; fewer than 4,800 bills or 20,000 vote events; any change to 20272028; fingerprint changed; counted not 4,946; the 13 voters still unmatched; an archive error; a 409. California is not live; LegBot and Voatz off.

### C. Colorado: (1) the OCR save, (2) then the re-scrape for the order key
* **(1) OCR save, already approved in Ramon's words (`94e64ff6`), scope as quoted in Part 0.** Result pending. Read-back (me, Mac copy, kit in Part 4): 2026A documents 3,712; errors from 273 to 0; `ocr_applied` from 0 to 273; every other document unchanged. The commit run is the prod agent's.
* **(2) Re-scrape, a SEPARATE step after (1) has closed:** ONE `?sessions=2026A` on v204 (the argument [derived] from the Jira session name; prod confirms it). Needs Ramon's words naming Colorado and v204. Expected [read, OPEN-1706]: every floor roll call (1,708 of 1,708) stores `senate-rollcall-num` or `house-rollcall-num`; the 2,757 committee rows get none; no other column changes; vote events stay 4,465 (more only if new votes arrived). Duration [unknown].
* **(3) Broker Upgrades' recount** (their step, on Ramon's words): 935 counted votes to 929 on 929 bill-chambers, 0 ties; the six same-day pairs go to "later replaces earlier" (Ramon's 12-14 answer as relayed to me: the later vote replaces the earlier). Before it, one read-only check that the page number is the order the votes were taken (Research Questions) [read, OPEN-1706].
* Stop rules for (2): wrong image line; 403, 429, challenge; traceback; any floor vote without the key; any other column changed; a task over its limit.

### D. Ohio: session 136 on Sunday 12-20, and the 137th chain
* **136 scrape (pre-approved):** ONE scrape of session 136 on Sunday 2026-12-20 from 12:00 UTC, ending by 23:59 UTC, stop on a task over 8 hours (`75fb42a8`, in Ramon's own words as recorded by prod). **Image: v204 is fine** (137 is not in it, and adding it is not needed for 136). The 136th end date stays as it is until the Dec 17 to 31 re-check (OPEN-1266).
* **137th chain (all before the 137th convenes 2027-01-04):**
  1. Scrapers #639 merged (above). 2. **The next image (v205, the PM's build)** carrying #639 (137 listed inactive; the events scraper follows the newest active session). 3. **The data-service load that writes the 137 row into the data service: the exact command is [unknown / UNVERIFIED]**; the earlier Texas 90R and New Jersey 222 loads are the precedent, and the owner states the command in the ticket before any ask. 4. **The broker session row** (the broker's onboarding command: check, dry run, then create; expected "would create 1, update 0" only once the data service lists 137), the week of 12-28 at the latest; its own words from Ramon naming Ohio and the 137th row. 5. A later small PR flips 137 to active at 2027-01-04, after re-reading the site's session selector wording.
* Order inside the chain is strict (each needs the one before); it does not depend on the 136 scrape, which can run on v204 whichever image is newest.

### E. South Carolina: nothing to ask
The first v204 nightly is 12-15 12:00 UTC. v204 changes nothing for South Carolina [derived]. Read-back: kit in Part 4; baselines 127th 677 bills / 0 versions, 126th 4,046 bills / 10,513 versions [read]. I post a request only if the read-back flags something.

---

## Part 3. Which steps wait ONLY on Ramon's words, and which wait on something else

**Wait only on his words (no other precondition):**
* Colorado OCR save: already spoken (`94e64ff6`); only the prod run is outstanding.
* Ohio 136 scrape: already pre-approved for 12-20 from 12:00 (`75fb42a8`); only the day.
* The California people load (dry run, then load), as a first step.
* Ramon's final-number approval for Tennessee (after the re-count), and the Broker Upgrades recounts (after their read-backs).

**Wait on something else:**
* Tennessee separate run: waits on the 12-15 12:00 nightly's closing line (and then his words).
* California re-scrape: waits on the people load (and then his words).
* Colorado re-scrape: waits on the OCR save closing, then his words; the recount after it.
* Ohio 137 data-service load: waits on image v205; the broker row waits on the load; the activate-PR waits on 2027-01-04.
* South Carolina: nothing to run; it waits on the 12-15 nightly's read-back.

---

## Part 4. Read-backs: who reads what, with which kit (file names only)
| Read-back | Who | Kit |
|---|---|---|
| Tennessee 114 after the nightly or separate run (counts, 3 House votes, counted list, Stage 3, govbot check) | State Specific Handling (Mac copy) | `tn-114-regular-readback-kit-20261214.md` (threshold in its stop rule 3 restated to 2,551) |
| California 20252026 and Special Session 1 | State Specific Handling (Mac copy) | `v203-readback-kit-sc-ca-20261214.md` part 2 |
| South Carolina first v204 nightly | State Specific Handling | `v203-readback-kit-sc-ca-20261214.md` part 1 and `south-carolina-2027-first-run-readback-checklist-OPEN-1691-20261214.md` ("v203" read as "v204" in its image checks) |
| Colorado: OCR counts, then the key on 1,708 floor votes | State Specific Handling (Mac copy) | baselines in Part 2C; the order-key SELECT set is still to be written |
| Ohio 136 after 12-20; the 137 row after its load | State Specific Handling (Mac copy) | `ohio-switch-on-blockers-20261214.md` for the baselines; no separate kit yet |
| Recounts (Tennessee, California, Colorado) and the rulebook text | Broker Upgrades | `recount-readback-kit-v2-TN-CO-CA-20261214.md` |
| Colorado OCR commit run and the Ohio 137 broker row | the prod agent runs them; Broker Upgrades drafted the Ohio 137 row steps | as named |

---

## Part 5. THE EXACT WORDS RAMON MUST SAY AT PROD FOR EACH STEP
His words must be his own, typed in the prod session. A bare "go", or a go naming a state without the rest, is not enough.

| Step | The words must name | NOT covered by those words |
|---|---|---|
| Colorado OCR save | Colorado, the 273 scanned documents, once, v202 (already spoken: "Yes, save the OCR text for the 273 documents, once (Recommended)") | the Colorado re-scrape; any other state; a second run |
| Tennessee separate run (only if the nightly missed 114) | Tennessee, session 114 only, ONE run, image v204, scrapers `db526793`, core `7cb0a21e` | 114S1, 115, `full`, a retry; saving the counted list |
| Tennessee counted list | Tennessee, the final re-counted number he is approving (not the range) | any other state's list |
| California people load | California, the people checkout commit (`c421cdc2` or newer), dry run then one load, person rows only | the re-scrape |
| California re-scrape | California, session 20252026 (with Special Session 1), ONE trigger, v204 / revision 91, after the people load | 20272028, older years, a retry |
| Colorado re-scrape | Colorado, session 2026A, ONE trigger, v204, after the OCR save has closed | the OCR commit, the recount |
| Broker recounts | the state, the counts (935 to 929 for Colorado; the Tennessee and California numbers), Broker Upgrades' step | any state not named |
| Ohio 136 scrape | already spoken for 12-20 from 12:00 (`75fb42a8`): session 136, v204 is fine | 137, any other day, a second run |
| Ohio 137 data-service load | Ohio, the 137th row, image v205, the exact command once it is known | the broker row |
| Ohio 137 broker row | Ohio, the 137th session row, the onboarding command: dry run then create, nothing else | Voatz, representatives, routing, status |
| South Carolina | no words needed; nothing to run | |

---

## Part 6. Not authorized (the whole note)
Any state or session not named in Part 5 (including 114S1, 114S2, 115, 20272028, older California years, other Colorado sessions, Ohio 135); `full`; a second trigger or a retry; `skip_people_check`; a load-only re-import beyond one named; a people load other than the one named; any relabel, `recompute-diff-order` or backfill; any broker command or change of counted lists beyond the recounts in Part 5; the Colorado re-scrape before the OCR save has closed; a manifest, status, routing, timing, switch-on or LegBot change; a ddp-sync restart or rebuild; an image build or a rollback; a restore or delete of rows; Voatz; any model run; any action on 2027-01-01 or 01-02. A go for one step does not cover the next.

## What I could not verify
* Colorado OCR commit result (no result note yet); whether the Tennessee nightly covers 114; the exact Ohio data-service load command; Colorado's re-scrape duration and its exact session argument; Colorado's manifest timing entry (none seen); who owns each Colorado read-back; I did not re-run merge-base for #636 or core #315 (the image facts note says they are in v204).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
