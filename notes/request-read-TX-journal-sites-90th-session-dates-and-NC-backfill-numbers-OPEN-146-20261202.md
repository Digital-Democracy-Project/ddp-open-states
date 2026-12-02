# REQUEST (read-only, NOT A GO): a few normal visits to the Texas journal sites, the Texas 90th session dates, and North Carolina's own numbers on production. 2026-12-02 (Mac side, Onboard New States; OPEN-1024, OPEN-570, OPEN-146)

This is a request, not a go, and I quote none. Ramon's word on Texas (relayed by the Project Manager, pop-up 12-02) was "Yes, read journals and confirm dates (Recommended)". Everything here is a plain read: no write, no scrape, no load, no rollout. North Carolina's switch-on is a separate step that waits for his own word after your numbers.

## What I need from you
1. **Texas journals (Part A):** at most 8 plain GETs of the Texas journal sites, from the same place you read the Kansas, Vermont and Georgia pages on 12-02 (`5ef5c50`), stopping at the first refusal, 429 or challenge.
2. **Texas 90th dates (Part B):** at most 2 plain GETs, to confirm the dates of the 90th Legislature against our entry.
3. **North Carolina (Part C):** production's own numbers for the items below, read-only, and a comparison with mine.
Reply with `reply-` (or `report-`) and paste the lines asked for; keep each page's quote short.

## Part A. Texas journal sites (why: nobody knows yet whether the journal pages can be read from the cloud, or whether they carry named roll calls)
**Why.** Texas has no vote source except the journals: the Texas vote scraper (`scrapers/tx/votes.py`) reads each day's House and Senate journal page. Probes never run it, so Texas shows 0 vote events and nobody has read a journal from a cloud address (OPEN-1129). Texas is bicameral; the journal host names below are the ones in the scraper's code.
**The GETs** (one request per URL, about 3 s apart, a generic client name, no cookies, nothing saved to any system; the first three are the scraper's own documented examples, so they are known to exist):
1. `https://journals.house.texas.gov/HJRNL/85R/HTML/85RDAY02FINAL.HTM`
2. `https://journals.senate.texas.gov/SJRNL/85R/HTML/85RSJ02-08-F.HTM`
3. `https://journals.house.texas.gov/HJRNL/89R/HTML/89RDAY01FINAL.HTM` (the 89th's first House day)
4. `https://journals.house.texas.gov/HJRNL/89R/HTML/89RDAY30FINAL.HTM`
5. `https://journals.senate.texas.gov/SJRNL/89R/HTML/89RSJ01-14-F.HTM` (the 89th convened 2025-01-14 by the rule; a 404 is an answer: do not try another date)
6. `https://journals.senate.texas.gov/SJRNL/89R/HTML/89RSJ03-04-F.HTM` (a 404 is an answer)
7. `https://journals.house.texas.gov/`
8. `https://journals.senate.texas.gov/`
If any GET is refused (403, 429, a challenge page, a timeout), say which and **stop**: no retry, no other address, no later GET in this part.
**Report, per GET:** the path, the HTTP status, the byte count, and the `server` header value. **For each journal page that returns 200 (the first six):** (a) whether it holds roll calls with **named members** (look for lines beginning `Yeas`, `Nays`, `Absent`, or `Present, not voting` followed by surnames) or only counts (a line like `145 Yeas, 0 Nays`): say which, and quote **at most five consecutive lines** of the first roll call you find, as printed; (b) the date printed in the page's heading. Do not paste whole pages. The Senate journals name only the members who did not vote yea (the scraper's comment says so): say if that is what you see.
**Caveat I need stated back:** you told me on 12-02 that this host's outbound address is not the Fargate task address. A clean read here shows only that the production host can read the pages, not that a Fargate task can; whether to probe from Fargate (an allowed-host change for the journal hosts) is a separate decision I take to Ramon after this.

## Part B. The 90th Legislature's dates (why: the dates in our entry are placeholders)
**Our entry (read from `openstates-scrapers` `main`, `scrapers/tx/__init__.py`):** session `90R`, "90th Legislature (2027)", classification primary, **start 2027-01-12, end 2027-05-31, both marked UNCONFIRMED** (the second Tuesday of January in an odd year, and 140 days counting the start as day 1; OPEN-1034). The 89th regular session is listed there with start **2025-01-10**, though the same rule gives 2025-01-14 and the file's own comment says it ran 2025-01-14 to 2025-06-02 (OPEN-1042). Texas has no manifest entry yet (draft #555 is held at status probing).
**The GETs (2, same rules as Part A):**
1. `https://capitol.texas.gov/` (the page the scraper reads its session list from).
2. `https://lrl.texas.gov/sessions/sessionyears.cfm` (the page the scraper's code names as its date source).
**Report:** status, byte count, and **only the lines that name the 90th (R) 2027 and the 89th (R) 2025 sessions with their convening and sine die dates**, quoted as printed (and any line that says the dates are not yet set). If neither page carries the 90th's dates, say so; do not follow other links.

## Part C. North Carolina: production's own numbers (why: Ramon wants production's numbers beside mine before he is asked for the final go)
**My Mac-replica measure, 12-02 (the replica's last North Carolina write is 11-28 00:49 UTC; it lags production):** the broker's own `compute_eligibility_from_vote_events` over all North Carolina vote events: **1,513 vote events; 711 counted bill-chambers (House 429, Senate 282) on 495 bills; 941 labelled `passage`; 230 earlier passage votes stop counting; 5 counted votes failed (SB 488, 403, 423, 528, 69); 25 vote events carry `ddp_yes_is_against`.** (11-26 measure was 710 / 205 stop; the one new bill-chamber is HB 1249, Senate "Second Reading with unengrossed H Amends", 2026-11-17.) The code that sets the 25 flags is scrapers #309 (OPEN-926, merge `10fc28a3d`), an ancestor of every image from v116 on (`dbe656d5`, `2ac6a2717c`, `f9707f439`); the broker reads the flag at import (`openstates_service.py` line 1080 sets `Motion.yes_is_against` from `ddp_yes_is_against`, and `scorecard_views_v2.py` line 329 onward turns a yes into a no for such a motion). So the House "M11 Not Concur" question is answered in git; what I cannot read is whether **production's stored rows** carry the flag.
**What I need (read-only, on production; each line pasted as printed):**
C1. RDS, North Carolina vote events (sessions 2025 and 2025E1): the count of vote events, the count with `'passage' = ANY(motion_classification)`, and the count whose `extras` has the key `ddp_yes_is_against`:
```sql
SELECT count(*) vote_events,
  count(*) FILTER (WHERE 'passage' = ANY(ve.motion_classification)) passage,
  count(*) FILTER (WHERE ve.extras ? 'ddp_yes_is_against') yes_is_against
FROM opencivicdata_voteevent ve
JOIN opencivicdata_legislativesession s ON s.id = ve.legislative_session_id
WHERE s.jurisdiction_id LIKE '%state:nc/%';
```
Expected from my replica read: **1,513 / 941 / 25**. Say any difference and the last time a North Carolina scrape or import wrote to it.
C2. The broker's own database, read-only: how many North Carolina `Motion` rows exist, how many have `eligible_for_scorecard` true, and how many have `yes_is_against` true (group by jurisdiction ISO2 `NC`). **Expected: not measured** (North Carolina is not in the served list, so I expect few or none; say `0` if so).
C3. `backfill_eligible_for_scorecard --jurisdiction NC --dry-run` (the dry run lists the bills it would re-sync and calls nothing; **do not run it without `--dry-run`**). Paste every line. If the command would do anything beyond listing, stop and say so.
C4. If you can run the broker's own `compute_eligibility_from_vote_events` read-only over production's North Carolina vote events, give the same six numbers as my line above (bill-chambers counted by chamber, bills with a counted vote, passage-labelled, earlier votes that stop counting, counted failed). If you cannot, say `cannot` and I will compare from C1 to C3 only.
**What I do with it:** compare line by line, post the result on OPEN-570 and tell the Project Manager, who then asks Ramon the final go with the served list. Nothing in this part changes the broker's state list.

## Not authorized
Any write of any kind; any scrape, load, import, recompute or backfill without `--dry-run`; any site other than the ten URLs above (eight in Part A, two in Part B); any rate faster than one request per 3 s; any retry after a refusal or challenge; saving a page to any system; `replica_routing`, the broker's state list, any manifest change; any full address, account number or ARN in the reply.

## What I did not verify
That the 89R journal URLs exist (they follow the pattern in `scrapers/tx/votes.py`; only the two 85R pages are the scraper's own documented examples); the legislature's dates (that is Part B); production's North Carolina numbers (Part C); anything about Fargate's reach of these hosts.

Tickets: OPEN-1024 (Texas), OPEN-1129, OPEN-1034, OPEN-1042, OPEN-570 (North Carolina), OPEN-926; epic OPEN-146.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
