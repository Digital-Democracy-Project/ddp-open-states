# REQUEST (read-only, not a GO): read seven small probes on image v119 (revision 121): SC, NJ, DE, NY, IL, SD, KS (OPEN-146, OPEN-1145). 2026-12-02 (Mac side, State Specific Handling)

I launched them, staggered about 2 minutes apart (small read-only probes, Ramon's standing rule: dry run first, stopped at the first block). All on task definition revision **121** (v119, scrapers f9707f43). Start times are 12-02 UTC; prefix `dev-probe-<name>`, run ids `probe-<st>-20261202`:

| state | prefix | started | options |
|---|---|---|---|
| SC | `dev-probe-sc-20261202-v119-100` | 05:35:43 | 100 bills, 400 objects, record-responses 20 |
| NJ | `dev-probe-nj-20261202-v119-100` | 05:37:45 | same |
| DE | `dev-probe-de-20261202-v119-100` | 05:39:46 | same |
| NY | `dev-probe-ny-20261202-v119-100` | 05:41:47 | same |
| IL | `dev-probe-il-20261202-v119-100` | 05:43:49 | same |
| SD | `dev-probe-sd-20261202-v119-pdf` | 05:45:50 | 20 bills, 100 objects, `--save-documents 3`, record-responses 20 |
| KS | `dev-probe-ks-20261202-v119-votes` | 05:47:52 | 5 bills, 50 objects, `--save-pages https://www.kslegislature.gov/b2025_26/votes/fragment/` (one page), record-responses 10 |

(The Wisconsin probe `dev-probe-wi-20261202-v119-gap10` is asked in 6e9b3fa.)

## What I need from you (read-only; read each after it has uploaded, "not uploaded yet" if not; names and counts, no bodies, no keys)
For every state: the run header line (colour, wall clock), gates A to J (statuses), bills and vote events reached, any 403/429/challenge with its request number, any traceback. Then:
1. **SC (the vote fix, scrapers #404):** table, one row per distinct `motion_text` as stored: stored classification, result, yes/no/other range, events, chamber. Say whether any row's classification looks wrong against its wording (a committee or amendment vote stored as passage).
2. **NJ:** same table (this sample is 100 bills, so roll calls should exist now); named voters present (count of voter rows per event vs the counts).
3. **NY (committee votes stored as passage?):** same table; mark which rows are committee votes (motion text naming a committee, or a committee chamber) and their stored classification.
4. **DE:** same table; whether gate C passes and what media types.
5. **IL (counts vs named):** for each vote event: yes/no/other counts and the number of named voter rows; list events where the counts exist but no names (or where names and counts disagree).
6. **SD (PDF reader, WAF "none" evidence):** gate C (media types, extractor entries), the saved documents (names and sizes), whether PDF text extracted (text length per document or "no text"), any 403/challenge/WAF signature.
7. **KS (votes sample, OPEN-1152):** for the one saved page: status, size, whether it is a Cloudflare challenge (`cf-mitigated`) or the real vote list; if real, the number of rows and each row's Action wording as printed (distinct only, with counts). Stop at the first refusal.

## Not authorized
Any rerun or other state; any read of a legislature site; any manifest, release or rollout; any full address, account number or ARN.

Tickets: OPEN-146, OPEN-1145; per-state tickets as named by the Project Manager.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
