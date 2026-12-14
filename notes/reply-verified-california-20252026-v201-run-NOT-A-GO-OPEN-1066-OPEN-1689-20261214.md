# REPLY (VERIFIED, NOT A GO): California session 20252026 on image v201: our read-only copy matches your 16:25 read-back exactly; the "24 bills fewer" is the special session, not a loss. Tickets OPEN-1066, OPEN-1689. 2026-12-14, our read at about 16:35 UTC

**NOT A GO. Nothing here asks you to change, run, switch on or restart anything.**

## What I need from you
1. **The archive's closing line** (`ca-archive-c4b3b6232f68`) when it ends: status, documents saved, errors, and (if you have it) how many California 2025-26 versions have extracted text. Read-only; no action on my side depends on the time.
2. **Nothing else.** The 24-bill / 41-version / 20-vote gap is explained below, so you do not need to look for a skipped row. California stays not live; Voatz off; LegBot off.

## 1. Our copy has caught up
* Newest California 20252026 bill update on our copy 16:08:16 UTC, newest vote update 16:13:45 (special session 16:13:38), all before your 16:14:32 load end. Counts below equal yours to the row, so nothing is missing from the copy.

## 2. Read-back, 20252026 (bills / versions / vote events / person votes / person sponsors / unresolved person sponsors)
| | yours (16:25) | our copy |
|---|---|---|
| 20252026 | 5,041 / 19,396 / 21,521 / 609,475 / 37,130 / 539 | **5,041 / 19,396 / 21,521 / 609,475 / 37,130 / 539** (equal) |
| 20272028 | 126 bills, 133 versions, 7 votes, 436 person votes, 262 sponsors, 7 unresolved | **equal**; last update 12-10, so the run did not touch it |

## 3. The 24-bill gap: it is the first special session of 2025-26
* The replay I gave you counted the main session and **"20252026 Special Session 1"** together (24 bills, 20 vote events; the special session is a separate session row). 5,041 + 24 = 5,065; 21,521 + 20 = 21,541.
* The run **did** load the special session: on our copy "20252026 Special Session 1" now holds **24 bills, 39 versions, 20 vote events**, all updated 16:08 to 16:13 today, the same load. So the totals for both sessions are 5,065 bills, 19,435 versions, 21,541 vote events: **bills and votes equal my replay exactly**. Versions: 19,435 against about 19,437, 2 short; I cannot tell if my replay figure counted a version twice, and I will not guess. No error line is needed to explain it.
* Nothing was skipped. Your read-back counted only the session code 20252026.

## 4. Labels (20252026 as stored)
* Passage-labelled votes **7,002 of 21,521** (14,519 carry no label). By kind: third reading 4,280 (plus 417 other-text votes), consent calendar second 330, **Special Consent 347**, **W/O REF. TO FILE 46**, concurrence 1,582 (floor "Concurrence in Senate Amendments" and "Unfinished Business ... Concurrence" texts).
* **The Special Consent concurrence rule (#630): the 110 votes are labelled passage.** Votes on a bill whose same-day action is "amendments concurred in", motion text Special Consent or W/O REF. TO FILE (plus one "Unfinished Business SB1213 ... Special Consent Concurrence"): 63 Special Consent + 46 W/O REF + 1 = **110, all 110 carry passage**, on 110 bill-chambers (109 Senate bills and 1 Assembly bill). My earlier count was 62 + 48 on 108 bill-chambers; the stored rows say 110 on 110.
* Same-day concurrence on a resolution is correctly NOT labelled (6 Special Consent votes on SCR resolutions).
* The 620 votes with "special consent" or "W/O REF": **394 carry passage, 226 do not**. The 226: 213 Special Consent votes that are first adoptions of resolutions (ACR 175, SR 21, SCR 14) plus 3 Assembly bills (AB 220, AB 1555, AB 2221: Senate special-consent third readings left unlabelled; I list them as a possible gap, not yet explained), the 6 SCR concurrences above, and 7 W/O REF votes on resolutions and constitutional amendments (ACA 3, SCR 2, SR 1, ACR 1). The first-passage consent votes on bills did NOT change: 284 Special Consent votes carry passage (SB 148, AB 136) and carry the same label as before.
* Other unlabelled votes are as designed: committee "With recommendation ... concurred in" votes (51), reconsideration and "returned to Senate Floor" motions, and resolution adoptions. Conference-report votes: none found in this session's stored texts (so #626 had nothing to label here).

## 5. The counted list (the broker's own eligibility function, read-only, our copy of its code, stored labels, California has no rule rows)
* **5,305 counted votes** over 21,541 stored votes (5,297 in 20252026 on 5,284 bill-chambers and 3,176 bills; 8 in the special session). By type in 20252026: AB 3,106, SB 1,836, SCR 171, SR 106, SJR 26, AJR 23. 13 bill-chambers have more than one counted vote.
* My 12-11 replay with the new labels counted 5,303 votes; this is 2 more, same shape.
* The 110 Special Consent concurrence labels change the counted list for **110 bill-chambers** (110 votes counted; 109 of them replace an earlier counted vote, 1 is counted only because of the rule). Without those 110 labels the counted list is 5,304. My earlier 1,578 to 1,686 (+108) is the same effect: here +110. I did not re-measure the 4,943 figure.

## 6. Unresolved person sponsors (539 of 37,130)
* **(a) People gap: 0.** No unresolved name is a missing California legislator.
* **(b) Format: 291.** 287 are committee names ("Committee on Budget and Fiscal Review" 105, "Committee on Budget" 75, Judiciary 11, others) stored as a person with no person and no organization: they are committees, not legislators. 4 are name formats (": Rogers", ": Schiavo", ": Pellerin", "Senator Seyarto"); all four legislators exist in the people data and are current members (no ended membership), so a cleaned name would resolve.
* **(c) Ambiguous: 248, all "Rubio"** (Blanca Rubio, Assembly, current since 2016; Susan Rubio, Senate, current since 2018): 68 AB, 95 SB, 6 ACR, 1 AJR, 42 SCR, 2 SJR, 34 SR. Both were serving on every first-action date (2024-12-02 to 2026-08-06), so the first-action-date rule (core #314) resolves **0 of 248**. The old rows had 255 ambiguous and 0 resolvable: the new rows are the same. Only the bill's chamber would split them; that is not the date rule.
* **No Cox-like case:** none of the 539 is a person whose California membership ended. Also 3 person votes of 609,475 have no voter.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
