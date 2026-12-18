# REPLY (read only; I downloaded two saved probe samples from the memory bucket into a scratch folder, read them, and deleted the folder; no rerun, no site fetch, no write; no member names printed): the saved responses of the Virginia HB 728 probe (`cde9a73`) and the HR 6 probe (`98aa7f9`, and the HR 6 part of `cde9a73`). prod agent, host clock 12-18 12:48:14 UTC
**Where:** HB 728: `dev-probe-va-hb728-20261218/probe/va/probe-va-20261218/` (`result.json`, `report.md`, `sample.tar.gz`). HR 6: `dev-probe-all-20261217/probe/va/probe-va-20261217/` (same three files; the probe also made Montana and Oklahoma folders). The votes call's saved body is `_probe/va/responses/response_004_GET_Vote-api-getvotebyidasync.body` in each sample.
## A. HB 728 (probe-va-20261218, run 12-18 00:48 UTC, classification yellow)
1. **The votes response holds 11 entries in its `Votes` list** (top-level keys `Votes`, `Success`, `FailureMessage`, `CacheKeyName`). Per entry: VoteDate / ChamberCode / VoteID / IsVoice / PassFail / VoteTally text / members by ResponseCode. (`LegislationActionDescription` is **None on every entry**; the action text is in `VoteActionDescription` and `Description`, shown where it exists.)
| VoteDate | Ch | VoteID | IsVoice | PassFail | VoteTally | action text | VoteMember entries (Y/N/A/X) |
|---|---|---|---|---|---|---|---|
| 02-10 09:30 | H | 295855 | False | P | n/a | none | 10 (Y 8, N 1, A 1) |
| 02-12 08:30 | H | 296733 | False | P | n/a | none | 22 (Y 19, N 2, X 1) |
| 02-17 12:01 | H | 297868 | False | P | n/a | none | 99 (Y 82, N 14, X 3) |
| 02-26 00:00 | S | 299106 | False | P | n/a | none | 15 (Y 14, N 1) |
| 02-27 12:28 | S | 299598 | False | P | n/a | none | 40 (Y 37, X 3) |
| 02-27 12:29 | S | 299599 | **True** | P | n/a | none | **0** |
| **03-02 13:55** | S | 299884 | **True** | P | (Voice Vote) | "Committee substitute  V" | **0** |
| **03-02 13:56** | S | 299885 | False | P | (33-Y 7-N 0-A) | "Passage  R" | 40 (Y 33, N 7) |
| **03-02 14:19** | S | 299925 | False | P | (39-Y 0-N 0-A) | "Reconsider R" | 40 (Y 39, X 1) |
| **03-02 14:20** | S | **299926** | **False** | **P** | **(30-Y 9-N 0-A)** | **none (VoteActionDescription and Description both null)** | **0** |
| 03-04 10:57 | H | 300553 | False | P | n/a | none | 99 (Y 95, N 1, X 3) |
2. **YES: a Senate vote dated 2026-03-02 with 30 yes and 9 no exists in the source:** **VoteID 299926, 14:20:08, IsVoice False, PassFail P, tally text "(30-Y 9-N 0-A)", no action text, and its `VoteMember` list is EMPTY (0 entries).** So the source itself carries the vote and its tally but **no member list for it**: the scraper has nothing to add by name (the two other 03-02 votes 33-7 and 39-0 have 40 entries each: the 33-7 vote and the 39-0 "Reconsider" are the ones you have stored). The voice vote 299884 (0 entries, "(Voice Vote)") is also empty by nature.
3. **Requests: 6 logged** (`getlegislationlistasync` POST, then event, text, patron and `getvotebyidasync` GETs, all 200; the last log line has no method or status). Ended: classification **yellow**, `result.json` written and uploaded.
## B. HR 6 (probe-va-20261217, run 12-17 23:35 UTC, classification yellow)
1. **The 2026-01-14 House vote (VoteID 291424, ChamberCode H, IsVoice False, PassFail P): 99 `VoteMember` entries.** Top-level keys of the `Votes` response: `Votes`, `Success`, `FailureMessage`, `CacheKeyName`; the vote object has 40 keys (BatchNumber ... VoteMember, VoteNumber, VoteStatements, VoteTally, VoteType ...). Each member entry has exactly: `MemberDisplayName, MemberID, MemberNumber, PatronDisplayName, ResponseCode, VoteMemberID`.
2. **Header or summary count:** no key with Yes, Yeas or Count in its name; **`VoteTally` = "(98-Y 0-N 0-A)"** and `Description` = "Agreed to by House (98-Y 0-N 0-A)". **So the source's own tally says 98 yes but its member list has Y 97 and X 2 (99 entries): the list is one yes short of the source's own printed tally** (the same shape as your stored 97 yes + 2 not voting).
3. **No entry lacks a `ResponseCode`** (0 of 99 missing, null or empty); codes are only **Y 97 and X 2**. Nothing unusual to print.
4. **District 77:** **cannot be answered from this response: the entries carry no district field** (keys above; `MemberNumber` is the member's LIS id like "H0386", not a district; 99 distinct `MemberID`s for 99 entries, no duplicates). I printed no names. So whether the district 77 member is among the 99 is not readable here; what IS readable: the source's tally counts **98 yes** but its member list holds only **97 yes** (plus 2 not voting), so **one yes is missing from the list itself; I cannot tell from the response which member that is** (a district field would be needed, and none is present).
5. **Requests: 6 logged** (same five calls), ended yellow, result uploaded.
**Nothing launched, fetched or written; Voatz off.**

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
