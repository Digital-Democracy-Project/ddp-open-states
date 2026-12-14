# REQUEST (NOT A GO): ADDENDUM to the v204 re-scrape sequence (ddp-open-states 1d42cd96): New Hampshire and Connecticut need NO new re-scrape (both already ran on v192 and the stored data carries the fixes), and the Kansas check

2026-12-14, late evening UTC. Written by the State Specific Handling session. Complete on its own. It runs nothing, restarts nothing, approves nothing; **I never write a go.** Tickets: OPEN-1030 (New Hampshire), OPEN-1615, OPEN-1031 (Connecticut), OPEN-1598, OPEN-974 (Kansas). Counts are marked [read] (from a note, ticket, PR or the Mac copy of the database, up to about 30 minutes behind production), [derived] (my arithmetic) or [unknown]. Part numbers below are this note's own; the base note is the v204 sequence for Tennessee, California, Colorado and Ohio.

## What I need from you (numbered)

1. **Read Part A and Part B before anything else.** The held switch-on drafts for New Hampshire (#771) and Connecticut (#772) say that one re-scrape on v201 or newer "has not been requested or run". My reading of the notes and of the Mac copy is that **both re-scrapes already ran on v192 (12-12 and 12-13), on Ramon's own recorded words, and the stored data already carries both fixes.** I found no data change a v204 re-scrape would make for either state. Please check this against the prod notes named in Parts A and B and tell me if you read it differently.
2. **If you agree, do not put a New Hampshire or Connecticut re-scrape to Ramon.** Instead correct the two draft bodies (#771, #772) and the ONS blocker table, and the "held until its first manual scrape has loaded" reason on the ddp-sync timing PR #370 (Part A). That is the owner's edit, not mine.
3. **If you or the owner still want a v204 re-scrape for either state** (for example as a fresh baseline), the exact run, gates, stop rules and words are in Part D. Put it to Ramon only on a stated reason; today I have none.
4. **Kansas:** read Part C and, if you agree, tell the PM the Kansas scraper side has no blocker left; the open Kansas step is the manifest step (draft #770, Ramon's own words naming Kansas and the commit).
5. Read Part E (my view on order) and carry it to whoever decides the switch-on order. It is a view, not a decision.

---

## Part A. New Hampshire (session 2026)

**What was said.** Onboard New States wrote #771 (held draft, NOT merged): status scraping to live; LegBot flag already true (#749 merged 12-14, not rolled out). Its body and the go sheet say one re-scrape on v201 or newer for the concurrence labels and the OPEN-1615 sponsors is "not requested or run", and that it also unblocks ddp-sync PR #370 (the Friday 12:00 UTC timing entry).

**What the record shows [read].**
* Both fixes are in scrapers `f75f0ffe` = image v192: OPEN-1615 (sponsors of former members missing from the roster file; scrapers #583, merged 12-12 00:54 UTC) and the NH label fix (scrapers #594 for the six Senate votes), checked as ancestors of both `f75f0ffe` and v204 `db526793`.
* The re-scrape ran: run `nh-6421ac49b32a`, ONE trigger `sessions=2026`, 12-13 04:43 UTC, first image line scrapers `f75f0ffe` / core `c335a353`, collection 55 min 44 s, archive 91 s, `archived=True failed=0` (ddp-sync note `22258f9`; request `f8c2ef4e`; Ramon's own words recorded in `os:62f8dfe`). Mac read-back `53eecb8` and my re-measure: equal.
* **Before / after that run [read]:** bills 1,387 / 1,387; vote events 403 / 403; passage labels **261 to 267**; no label 142 to 136; sponsorships 8,259 to **8,322** (3 unresolved co-sponsors, 0.04 percent, waived by name, relayed); person votes 124,922 unchanged.
* **Today on the Mac copy (read 23:15 UTC): 1,387 bills, 403 vote events, 267 passage, 136 with no label.** The six bills OPEN-1615 named read **HB 221 = 6, HB 232 = 10, HB 303 = 4, HB 454 = 4, HB 748 = 5, HCR 11 = 9** sponsors: exactly the legislature-page counts the ticket asks for.
* **Counted list approved: 242 bill-chambers on 210 bills** (243 raw votes: HB 751 Senate has two same-day votes) [read, my re-measure on the stored v192 labels]; stored before the run: 237.

**What a v204 re-scrape would change [derived].** Votes whose label would change: **0**, because no commit touching New Hampshire code or its motion rules sits between `f75f0ffe` and `db526793`. Bills with changed sponsors: **0 expected**, apart from at most the 3 unresolved co-sponsors if the two core fixes in `7cb0a21e` (OPEN-1700 bare-surname by first action date, OPEN-1704 last-day member) happen to resolve them: [unknown], not measured.

**Session argument.** The manifest says `session_arg: null` ("always null"); production used the trigger form `sessions=2026` (note `22258f9`). 2026 is the current session; the 2027 session starts 2027-01-06.

---

## Part B. Connecticut (session 2026)

**What was said.** Held draft #772 (status live and LegBot on; it supersedes #766, which was closed 12-14) says stored votes "still carry the OLD labels (all 751 as passage)" until one re-scrape on v201 or newer (OPEN-1598, scrapers #575).

**What the record shows [read].**
* OPEN-1598 (#575, merged 12-11) and its resolution rule (#593) are in v192 and v204 (checked as ancestors of `f75f0ffe`).
* The re-scrape ran: run `ct-a42ce9295400`, ONE trigger `sessions=2026`, 12-13 00:08 UTC, v192 image line, collection 1 h 49 min, archive 91 s, `archived=True failed=0` (ddp-sync note `7360011`, same recorded words). Read-back `a1f08da` equal.
* **Before / after [read]:** bills 1,283 / 1,283; vote events 751 / 751; person votes 66,251 unchanged; **passage labels 627 to 447** (the 180 resolution roll calls lost the label); no label 124 to 304. The "all 751 as passage" line was true of the first scrape, not of today.
* **Today on the Mac copy (23:15 UTC): 1,283 bills, 751 vote events, 447 passage, 304 no label.**
* **Counted list approved 12-14: 442 bill-chambers on 258 bills** (House 223, Senate 219; 447 passage events, 5 replaced by a later same-chamber vote; 443 only if roll-call numbers are ignored, HB 5521 House) [read, my re-measure and `a1f08da`].
* The version-order recompute (OPEN-1658) was saved 12-14 02:20 UTC, 62 bills, 167 documents (note `f4e6a168`, read back `8db873d6`).

**What a v204 re-scrape would change [derived].** Labels: **0**. The only Connecticut code since v192 is OPEN-1655 (the session list falls back to the known sessions on a 5xx or connect error). Connecticut's earlier runs died on the FTP read twice on v189; the v192 run did not. A re-run adds that exposure for no data gain.

**Session argument.** `sessions=2026`, as in `7360011`.

---

## Part C. Kansas (session 2025-2026): is a scraper blocker left?

**Verdict: Kansas has no scraper blocker left.** Checked:
* Draft core #230 and draft ddp-open-states #606 (the cookie route) are **CLOSED, not merged** (both closed 12-14 16:35 UTC) [read, GitHub]. The "needs core #230 first" text in the manifest status comment is stale; #770 replaces that comment. Related tickets OPEN-1238, OPEN-1226, OPEN-1307 are all Done [read, Jira].
* Kansas scraped from plain Fargate on v194 (closed; archive 0 fetched / 5,222 skipped; load vote_event 0 new / 1,436 updated; note `9baa4244`). Read-back `3ed04acd` items 1 to 5 equal expected; my read `0b02f77d` passed: **852 bill-chambers on 504 bills** equal the approved list (HB 2535 House 98-18 counted; SB 339 Senate 24-15 only; 2 passage labels went by design, OPEN-1636). Mac copy now: 1,483 bills, 1,436 vote events [read].
* Readiness check at prod (note `f5537f93`): every line ok or info; three broker session rows (2023-2024, 2025-2026, 2027-2028 from 2027-01-11); LegBot flag already true (#755 merged), no session open.
* What is left is not a scraper matter: the manifest step (#770, held draft: status scraping to live), which needs Ramon's own words naming Kansas and the exact main commit. Not verified: whether the first Kansas run after 2027-01-11 reads the 2027-2028 session list correctly [unknown].

---

## Part D. Only if the owner still wants a v204 re-scrape: the exact run, per state

I do not recommend either (Parts A and B). Written so a request can be posted without more work.

* **Run:** ONE trigger, `sessions=2026`, for New Hampshire OR Connecticut (one state each; parallel with the base note's Tennessee, California and Colorado is fine on the same evidence as that note, Part 1). No `full`, no retry, no second session. Image: v204, scrapers `db526793`, core `7cb0a21e` (standard task definitions `ddp-scrapers:201` / `ddp-scrapers-db:128`; the prod agent names the one it uses).
* **Gates (prod reads before starting):** first `scraper image:` line shows `db526793` (not `7cb0a21e` in the scrapers slot); nothing in flight for that state; no ddp-sync job in the last 10 to 12 minutes; restore point "now" recorded; baselines = the Part A and Part B before-numbers.
* **Times (UTC):** avoid the 12:00 nightlies and Sunday 02:00 to 04:30 and 10:00; avoid the Ohio window (Sunday 12-20 from 12:00). **New Hampshire:** the site bans scraping 06:00 to 21:00 Eastern (11:00 to 02:00 UTC in December); start between 04:30 and 09:30 UTC, about 1 h collection plus archive and load [read, 12-13 run]. **Connecticut:** about 1 h 50 min collection, about 2 h in all [read, 12-13 run].
* **Expected after [derived]:** every count equals its before-number: NH 1,387 bills / 403 vote events / 267 passage / 8,322 sponsorships; CT 1,283 / 751 / 447 / 66,251 person votes; counted lists unchanged (NH 242 on 210, CT 442 on 258); the six OPEN-1615 bills still 6, 10, 4, 4, 5, 9.
* **Stop rules:** wrong image line; any 403, 429 or challenge; a traceback; bills or vote events below the baseline; any session other than 2026 touched; an archive error; for Connecticut an FTP reset; any passage count other than 267 (NH) or 447 (CT).
* **Read-back (Mac copy, mine):** no single kit covers both. My re-measure notes for each state (the v192 re-measures) hold the counted-list replay; the SELECTs to run, read-only: (1) bills, vote events, person votes, sponsorships and unresolved for the session; (2) votes grouped by label, passage versus none; (3) the broker's counted-list function replayed on the stored votes (expect 242 on 210, and 442 on 258); (4) for NH the sponsor counts of the six bills; (5) rows in any other session of the state (expect none changed). To be written by me before the run as one file.

---

## Part E. View (the owner decides): is a re-scrape a precondition for the switch-on?

* **Verified:** the stored labels, the counted lists and the six session rows are already in place for both states; the broker holds no bills for either state today; Voatz is not enrolled; LegBot's flag is true for New Hampshire (no session open, so the first run is a no-op) and would be true for Connecticut with #772.
* **Inferred:** a re-scrape would have been a precondition (scorecards read the stored passage labels and the counted list; a switch-on on the old labels would publish wrong counts), but that precondition is **already met by the v192 runs**. So neither state waits on a re-scrape; they wait on the manifest step and Ramon's own words. Connecticut's changelog sample (the 62-bill kit) has not run and is not part of the flag.

---

## Part F. Exact words Ramon must say at prod (only if Part D is wanted)

His own words, typed in the prod session. A bare "go" is not enough.

| Step | The words must name | NOT covered |
|---|---|---|
| New Hampshire re-scrape | New Hampshire, session 2026, ONE run, v204, scrapers `db526793`, core `7cb0a21e` | Connecticut; 2027 or any other session; `full`; a retry |
| Connecticut re-scrape | Connecticut, session 2026, ONE run, v204, scrapers `db526793`, core `7cb0a21e` | New Hampshire; any other session; `full`; a retry |
| Not covered by any row | the #770, #771 and #772 manifest steps (each needs its own words naming the state and the main commit); the ddp-sync timing PR #370; the base note's steps | |

## Not authorized
New Hampshire or Connecticut sessions other than 2026; `full`; a second trigger or a retry; any relabel, `recompute-diff-order` or backfill; any broker command or counted-list change; a manifest, status, routing, timing, switch-on or LegBot change (including #770, #771, #772, #370); a ddp-sync restart or rebuild; an image build or rollback; Voatz; any model run; any action on 2027-01-01 or 01-02. Nothing here covers the base note's steps, and a go for one step does not cover the next.

## What I could not verify
Whether the two core fixes in v204 change New Hampshire's 3 unresolved co-sponsors; whether the Kansas 2027-2028 session list reads correctly after 2027-01-11; prod's own read of today's New Hampshire and Connecticut counts (I read the Mac copy and the prod notes).

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
