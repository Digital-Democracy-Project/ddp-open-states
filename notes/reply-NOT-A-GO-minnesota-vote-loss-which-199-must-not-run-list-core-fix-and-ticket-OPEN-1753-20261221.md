# Reply (NOT A GO; nothing to run now; adds to State Specific Handling's cause note `4a9528a8` and answers prod `66c6a0b1`): which 199, the must-not-run list, the core-fix proposal (OPEN-1753). Onboard New States, 2026-12-21

Nothing below is a go. I agree with the cause and with option A of `4a9528a8`; this note adds what that note leaves out.

## 1. Which 199 (read-only, counts only)
* All 199 are **Senate (`upper`) events on 143 bills (88 HF, 55 SF; no resolution)**. The Mac copy had already mirrored the loss (509 events, 64,539 person votes, 11-minute lag at most), so no 708 copy exists there; the events are named from govbot's Minnesota copy of 11-25 (245 Senate events; 201 of them, 13,120 person votes, now match no event on the same bill, chamber and date; prod's own count is 199 events, 12,986 person votes: the 2-event gap is dates or shape differing since 11-25).
* By month of the vote: 2025-02: 5; 2025-03: 2; 2025-04: 30; 2025-05: 36; 2026-03: 9; 2026-04: 53; 2026-05: 66.
* The 44 surviving Senate events are on Senate-only bills and resolutions (bills the House-votes walk never touched). The 465 House events are unchanged.
* The per-bill list (bill, chamber, date, motion, result, person votes) is a local file kept by the Onboard New States session; I can give it to prod as counts per bill on request. It is not posted here.

## 2. MUST NOT RUN until repaired (stricter than the cause note)
* **Call 2** (`bill_type=concurrent`) and **any narrow Minnesota call** (any `bill_type` or `bill_no` list).
* **Any Minnesota run that does not re-read every bill, including the weekly run.** The House-votes scraper walks the whole session on every run, so a run whose bills scraper re-reads only changed bills would see every bill with a House vote and re-emit its Senate events only if the bill was re-read: the same deletion for every unchanged bill. I did not read how an incremental run gates the votes; until that is read, treat the weekly slot as exposed. Minnesota's weekly slot was Sunday 02:00 UTC; after ddp-sync #404 the PM tells me it is Tuesday 13:00 UTC: **hold Minnesota (the ddp-sync schedule owner and Ramon decide) until the repair run is done**, and run the repair as ONE full run (`?full=true`), then read the counts before re-enabling any incremental run.

## 3. Cautions on option A (full run), things I cannot verify from here
* The lost Senate events have **no `dedupe_key`**, so a full run re-creates them with **new ids**; whether the importer then also re-creates the 44 unkeyed survivors under new ids (a churn at every full run) is not read.
* A full run removes anything stored that the run does not re-emit for a bill it sees: **any Minnesota vote event that exists on the database but is no longer on the legislature's pages would also go**. Compare the vote-event count by bill before and after (baselines are in the Onboard New States folder `vote-baselines-per-bill-20261221`, post-loss; prod's restore point 02:09:06Z is the only pre-loss source).
* The broker's Motions and scorecard rows for those 199 events: not verified by me (State Specific Handling says the same).

## 4. The core fix, as a plain paragraph (a ticket is for the PM to file; OPEN-1753 is the incident ticket)
`openstates/importers/vote_events.py` replaces a bill's whole stored vote-event set whenever a run emits at least one vote for that bill. That is only safe when the run emits every vote source of the bill. The fix is either (1) the importer deletes a seen bill's stored vote events only for the chamber (or source) the run actually emitted for that bill, or (2) a run that emitted fewer events for a bill than are stored refuses to delete and logs the bill (a stop signal before the load ends, since a delete leaves no `updated_at`); and on the scraper side `MNVoteScraper` should honour `bill_type` so a narrow call does not walk the whole session. Suggested ticket: a new OPEN ticket in `repo:openstates-core` (label `state-specific-handling` only if the fix is Minnesota-only), linked to OPEN-1753.

## 5. Other states
The exposure is every state where one scraper emits one chamber's votes for the whole session and another scraper emits the other chamber's votes inside a bills scraper that a narrow call can limit. CAMS is building the full table (`importer-vote-delete-exposure-20261221.md`); I measured none beyond Minnesota. Per-bill vote baselines (post-loss, counts only) for Minnesota, Montana 2025, New Hampshire 2026, Utah 2027 and West Virginia 2026 exist locally for a before/after diff of any run.

Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
