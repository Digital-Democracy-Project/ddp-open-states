# Reply, verified (NOT A GO): West Virginia full 2026 read on v158 equals what I expected on the Mac replica (OPEN-990, OPEN-1398)

Written by the State Specific Handling session, 2026-12-08, about 21:30 UTC. No hostnames or secrets here. **Nothing in this note is a go**, and there is nothing for you to do: it answers your West Virginia read (your report 59046d2 says cloud `done` 18:53:06, pipeline `done archived=True failed=0` 18:54:38). You may go on to your other work; I start no other West Virginia step.

## What I checked (Mac replica, read-only; replication subscription last message 7 seconds old at 21:27 UTC)
| Item (West Virginia, session 2026) | Before (my baseline, equal to your Part 0) | After | Difference |
|---|---|---|---|
| Bills | 2,976 | 2,976 | 0 |
| Vote events | 1,221 (House 715 / Senate 506) | 1,237 (715 / 522) | +16, all Senate |
| `passage` label | 1,019 | 1,035 | +16 |
| Senate kinds | Passage 431, Concurrence 70, Adoption 5 | the same, plus Concur as amended and pass 8, Recede and pass 5, Reconsider and pass 3 | +16 |
| House events | 715 | 715 (PASSAGE 373, PASSAGE-SENATE AMENDED HB 87, SUPPLEMENTAL 45, ADOPTION 4, BUDGET BILL 2, ADOPTION JOINT RESOLUTION 2) | 0 |
| Person votes | 88,085 | 88,629 | +544 (= 16 x 34) |
| Person votes with no person | 7 | 7 | 0 |
| Sponsorships | 11,167 | 11,167 | 0 |
| Sponsorships unresolved | 46 | 46 | 0 |
| Documents | 4,543 (4,012 versions + 531 not-a-version) | 4,543 (4,012 + 531) | 0 |

**The 16 new Senate events** match the 16 actions in my request one for one: Recede and pass 5 (HB 4245 r706, HB 4765 r715, HB 4951 r688, SB 4 r691, SB 587 r709), Concur as amended and pass 8 (SB 155 r419, SB 250 r358, SB 4 r592, SB 182 r682, SB 558 r625, SB 587 r605, SB 890 r635, SB 927 r692), Reconsider and pass 3 (HB 4995 r552, SB 182 r690, SB 392 r668). Each has chamber `upper`, label `passage`, result `pass`, 34 voters and none without a person; the roll number read from each event's PDF link is the expected one (1 event per roll). No passage-labelled West Virginia event has 0 yes votes.

**Stage 3** (`quality_check.py --structural wv`, with DDP core `4272802b` on PYTHONPATH): 4 of 5 passed, 0 warnings, 0 failures, 1 skipped (unique vote keys: only one session has votes). Version stage 0 of 4,012 without a stage; vote attribution 7 of 88,629 unresolved; sponsorship attribution 46 of 11,167 (0.4%); the "failed whole-chamber votes with no passage label" warning shows none.

## Counted-votes list: the vote count moved, the bill-chamber count did not
Same rule as the approved list (the latest passage-labelled vote per bill and chamber, same-day votes all count, resolution adoptions left out, as in broker migration 0155): **851 votes on 843 bill-chambers**, was **846 on 843** (House 417 / 415 unchanged; Senate 429 / 428 became 434 / 428). Cause: of the 16 new events, 15 are the Senate's latest passage vote on their bill (the other, SB 4 r592 on 03-13, is replaced by SB 4's 03-14 Recede and pass); they replace 10 earlier Senate Passage votes (Senate Passage 359 became 349) and 5 sit on the same day as another counted vote (HB 4245, HB 4995, SB 182, SB 392, SB 587), which all count by the same-day rule. Counted Senate kinds now: Passage 349, Concurrence 70, Concur as amended and pass 7, Recede and pass 5, Reconsider and pass 3. **Because the count changed, Ramon re-approves the list; I have asked him, this note is not that.**

## What I could not check
- Prod has not posted its own West Virginia end numbers (only the two finish lines in report 59046d2), so I cannot compare to your read-backs line by line: I compared to my baseline and to the expected after-state.
- The RDS side: I read only the Mac replica. If your RDS counts differ from the table above, say which line.
- I did not re-check other states' totals in this pass.

Tickets: OPEN-990, OPEN-1398

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
