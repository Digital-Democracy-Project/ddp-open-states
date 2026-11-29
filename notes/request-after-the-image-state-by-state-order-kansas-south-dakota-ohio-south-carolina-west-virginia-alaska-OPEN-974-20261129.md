# REQUEST (NOT A GO, read-only until Ramon's go): what happens right AFTER the next scrapers image is registered, state by state: Kansas, South Dakota, Ohio, South Carolina, West Virginia, Alaska. Companion to `a9f2eed`. 2026-11-29 (Mac side, Onboard New States; OPEN-974, 976, 978, 987, 990, 992)

This is a plan, not a go, and I am not quoting one. None of the six states is in the manifest, none runs, none is live, and **nothing here is run by you without a go from Ramon in your session that names the step and the state.** Everything below assumes the image of `a9f2eed` (core `1b882818`, scrapers `f8644aca`, ddp-open-states `43a17c9c`) is registered and its Part 2 checks are read. Each go-live ticket holds the same refresh from saved data: OPEN-974 Kansas (comment 25108), OPEN-987 South Dakota (25110), OPEN-992 Ohio (25111), OPEN-976 South Carolina (25112), OPEN-990 West Virginia (25113), OPEN-978 Alaska (25114).

## What I need from you
**Nothing now.** This note exists so nothing is improvised later. When Ramon gives a go for a named step below, do exactly that step and the read-only checks listed for it, and answer as a note.

## Legend
* **RAMON-ONLY (Mac)** = a command only Ramon can run on the Mac (AWS and GitHub access are his; you cannot run it and I cannot). **Not needed yet** = nothing to run before the image.
* **GO** = a production step: needs Ramon's go in your session naming it and the state. **READ** = read-only, no go.
* The common order for a new state (RUNBOOK and the plan, section 5): manifest entry rolled out -> people loaded -> first scrape -> Stage 3 gates (Mac) -> govbot data check (Mac) -> bill stages (Mac) -> archive -> text checks over every comparison -> readiness check -> scorecard gate -> switch-on. Each state moves on only when the gate before it is clean; a failed gate is a ticket, not a retry.

## 1. Kansas (OPEN-974): the first one, in the order Ramon chose
Merged for it (all in the image): HTML reader, votes now carry the bill's chamber (before: every Kansas vote was silently dropped), vote labels from the votes list's Action column, bill actions oldest first, voter-name fall-backs, session types; people #58 (Wanda Paige's "Brownlee Paige") is merged separately and is people data, **not in the image**.
| Step | Who | What it proves / the gate before the next |
|---|---|---|
| a. Manifest entry for Kansas (draft #532, status `probing`; session dates and chamber names to be settled) | **GO** (manifest PR merge by Ramon, then the manifest rollout by you) | Kansas is a known state. Gate: the validator passes on the host; **open decisions first: the known-wrong Kansas session dates (2015-2016 starts 2013-01-14; 2021S1 ends before it starts) and the header-line trimming; the Kansas session-date source is the legislature's own session list, saved in the scratchpad from the 11-29 read (b2025_26 current, no 2027 yet).** |
| b. People refresh/load for Kansas (people #58 merged) | **GO** | The people exist before votes arrive. Gate: Mac replica count of Kansas people equals the load's line; `os-people lint ks` was clean in the PR. |
| c. First scrape of Kansas (a canary-sized first run, one session) | **GO** | Kansas data exists. Gate: run ends clean; read counts: bills, vote events (above 0, which proves the chamber fix), actions oldest first. |
| d. Re-link/re-import of stored Kansas votes | **Not needed**: no Kansas votes were ever stored (they were dropped before #333), so there is nothing to re-link; the first scrape on the new image stores them with the fixed names. | n/a |
| e. Stage 3 (`quality_check.py --structural ks`), govbot data check, `validate_bill_stages --jurisdictions ks` | **READ** (me, on the Mac replica) | Unresolved attribution under 4.7% (Paige and the compound names should resolve), stages sane (actions oldest first), no signature or lost motion counts as passage. |
| f. Archive after the scrape, then text checks over every comparison | **GO** for `archive.enabled` | The Kansas HTML reader works on real versions; noise counts (page header lines are kept: OPEN-975). |
| g. Scorecard rules (broker side), readiness check, scorecard gate, switch-on | State Specific Handling and Broker Upgrades sequence the broker rules; **GO** for each production step | Scores need a Voatz organization (BROKER-233, Ramon with Voatz); without tracked bills Kansas legislators read N/A (BROKER-542, not verified on production). |
Gates still open on Kansas: the whole Mac half of the probe (OPEN-981), motion-rule completeness for resolutions, the dates decision above.

## 2. South Dakota (OPEN-987)
Merged for it: PDF reader, conference-committee votes skipped for a named, counted reason (a real floor vote with a conference id is kept), motion rules (committee Do Pass = committee-passage; whole-chamber Do Pass and whole-chamber conference report adoption = passage), House actions filed under the right chamber, passage tags, session types.
| Step | Who | What it proves / gate |
|---|---|---|
| a. Manifest entry (draft #533) with chamber names (Senate / House of Representatives; unconfirmed from a rendered page: from the API's action wording) and the **2027 session entry**: the scraper's list does not know session 2027 (visible on the legislature's list since 2026-11-05, start 2027-01-12), so `check_session_list` WILL FAIL on South Dakota until it is added: a small ticket and a date decision are needed BEFORE the first scrape (not filed yet; Ramon's call on the dates) | **GO** | The scraper's own session check passes. |
| b. People load for South Dakota | **GO** | People exist before votes. Gate: replica count. |
| c. First scrape, ONE run on the image (there is no earlier South Dakota data, so there is no "rescrape" order to get wrong: the labels are right from the first run) | **GO** | Expected from the saved sample, not a prediction of totals: about half of every 60 "Do Pass" votes are committee votes labelled committee-passage; the conference committee's own votes (location "3 A", 2 of 76) are skipped by design and counted in the run's "SD votes skipped, by reason" line. |
| d. Stage paths | **READ**: `validate_bill_stages --jurisdictions sd` plus a read of a dozen bills by eye (this session with Broker Upgrades): SB 5 and SB 8 must reach "Passed both chambers"; SB 3 (conference) must end on a passage; no bill may show passage from a standing committee vote; no signature may count as passage. | The action chamber and passage tags work on real data. |
| e. Stage 3, govbot, archive (exercises the PDF reader: struck words out, page furniture out), text checks | **READ** / **GO** for archive | The PDF reader on real versions. |
| f. Scorecard rules (broker), readiness, gate, switch-on | as Kansas | Voatz organization needed (BROKER-233). |

## 3. Ohio (OPEN-992)
Merged: HTML reader, PDF do-not-download (HTML only, Ramon 11-29), voter-name fall-backs (2 unresolved names in the saved sample fixed), session types.
| Step | Who | What it proves / gate |
|---|---|---|
| a. **Open first: the Ohio chamber names and session types are NOT confirmed** from the legislature's pages (legislature.ohio.gov answers 403 from the Mac) | Ramon's decision on the source (a capped Fargate-side read, a saved copy, or accepting the current values) | A settled chamber block and session list before the manifest entry. |
| b. Manifest entry (draft #533), people load, first scrape | **GO** each | Votes exist (the saved sample has votes); Ohio's existing labels already split committee-passage from passage. |
| c. Archive (exercises the HTML reader); **watch HB 96: its versions are 26 to 31 MB each**, so the first archive of a budget bill may be slow or hit a memory limit (not measured) | **GO** for archive | Real HTML versions read cleanly; a version with no web page would show as a gap (none seen in 350). |
| d. Stage 3, govbot, stages, text checks, scorecard path | as Kansas | |

## 4. South Carolina (OPEN-976)
Merged: HTML reader (.docx do-not-download), session 127 (2027-2028) added (dates **unconfirmed**: start 2027-01-12, end 2027-05-13 by rule; active only on its start date), web-archive ids for the 2023-2024 and 2025-2026 bill index pages (both chambers).
| Step | Who | What it proves / gate |
|---|---|---|
| a. **Probe rerun, RAMON-ONLY (Mac), AFTER the image is registered, not needed before:** `probe-on-fargate sc --sample-bills 400 --max-objects 3000 --prefix dev-probe-sc-<new date> --out probe-sc-<new date>` then `probe-on-fargate --status --out probe-sc-<new date>` (a fresh prefix AND a fresh --out: never reuse the earlier `dev-probe-sc-20261129` or `probe-sc-20261129`) | Ramon runs; **READ** by you afterwards, read-only, from the prefix, as in `8f36fa3`/`0646b90` | Gate A passes (session 127 known), the dry scrape samples bills; the three questions of `e699f08` are answered: bills and vote events (M above 0?), a vote event's named voters, any warnings or blocks. |
| b. If M above 0 with named voters: manifest entry (draft #532), people, first scrape, archive, stages, gates as Kansas. If M is 0 on bills that passed a chamber: a fix ticket. If M above 0 without names: counts-only like Alaska: Ramon decides. | | |
| c. The 2027 dates | one GET of South Carolina's own session calendar page once a URL for it is given (the PM or Ramon): not held today; until then they stay flagged unconfirmed | |
Known limits: the 2026 index snapshots end 2026-08-25 (lower) and 2026-08-11 (upper): a later intro could be missed (unmeasured); the votes are read inside each bill (no separate votes scraper); there is no `sc` motion-classification block yet (gate E warning).

## 5. West Virginia (OPEN-990, OPEN-991): ON HOLD
The site does not accept a connection from the Mac; no WV text page is saved. **RAMON-ONLY (Mac), AFTER the image, not needed before:** `probe-on-fargate wv --sample-bills 10 --max-objects 200 --save-documents 3 --prefix dev-probe-wv-<new date> --out probe-wv-<new date>` then `probe-on-fargate --status --out probe-wv-<new date>`. (`--save-documents` is merged in ddp-open-states `43a17c9c`, OPEN-1011.) **READ by you afterwards, read-only, from the probe prefix:** `report.md`, `result.json` and a LISTING (names and sizes) of the files under `_probe/wv/docs/` (the .htm text page, the .docx, the .pdf), plus the GETs made, files saved and any stop (first refusal, timeout or empty 200 stops it); do NOT paste document bodies into this branch; say where the files are and I (or the Mac operator) fetch the probe folder. Not verified: that the cloud address may fetch wvlegislature.gov TEXT pages (only bill-status pages were read from it on 10-31); the first real run may need a challenge-page tweak. Then, and only then, OPEN-991's reader is built from real markup through `/complete-ticket`; chamber names (Senate / House of Delegates) and the session list (20221S overlaps the 2021 regular session and three specials) are confirmed from real pages; then the manifest entry and the common order.

## 6. Alaska (OPEN-978): PAUSED (Ramon, 11-29)
Nothing to run and no Mac command needed. Reason: votes carry counts only, no named voters (OPEN-986), so there is nothing to score. What would unpause it: Ramon lifts the pause **and** a source of named per-member votes exists (akleg.gov per-vote pages, a capped read he must allow, or accepting counts-only, which he declined). The **526**: the akleg.gov Archive page and the PDF address answered HTTP 526 with an empty body from the Mac (11-29 capped read: stopped, no retry); the cause is unverified (not a measured block signature); a Fargate-side read may behave differently (untested). From the code a new "35th Legislature (2027-2028)" session would fail the scraper's session check until added; whether it is listed yet is unknown.

## Not authorized
Any build or registration (Ramon's one command, `a9f2eed`); any scrape, load, archive, manifest rollout, `replica_routing`, `legbot_replica` or broker write without a go naming it and the state; any probe launch (those are Ramon's Mac commands above); any other state; a retry of a refused or empty read.

## What I did not verify
That the image is registered or what it contains (that is `a9f2eed` and your Part 2); Kansas and Ohio people-load counts; the South Dakota 2027 date; Ohio's chamber names and session types; that `probe-on-fargate` accepts `--save-documents` from the Mac checkout's copy: the command Ramon runs is the one in the production checkout `~/Developer/repos/ddp-open-states`, which was 4 commits behind `origin/main` when I looked (it does not yet have `43a17c9c`, OPEN-1011), so **that checkout must be pulled to `43a17c9c` before the West Virginia probe command is run** (a git pull on a checkout no scrape is reading from at that moment; I did not touch it); the cause of the Alaska 526.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
