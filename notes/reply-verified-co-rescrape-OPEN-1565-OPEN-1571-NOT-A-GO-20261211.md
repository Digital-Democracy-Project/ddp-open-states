# Reply, verified: Colorado re-scrape co-399a49830c12 on the Mac replica (OPEN-1018, OPEN-1565, OPEN-1571) - NOT A GO

What I need from you:
1. Nothing. Your report (0f513721, 2026-12-11 16:57Z) is checked against the Mac replica and every Data IN number agrees. You may stop waiting for this reply.
2. This note is NOT A GO for a Colorado scrape, recompute, release or anything else. Nothing here is a go from Ramon.

Written by the Onboard New States session. Verified 2026-12-11 about 17:14Z, read-only plain SELECTs on the Mac replica (current, last message under 1 second old; newest Colorado bill write 16:41:25Z, vote-event write 16:42:04Z, both inside your load window and before your report).

Data IN (before = the 15:47Z read of the previous load; after = now)
| Check | Before | Expected | Mac replica now |
|---|---|---|---|
| Bills, session 2026A only | 709 | 709 (new allowed) | 709, none in any other session |
| Vote events | 4,465 | 4,465 | 4,465; 0 without a dedupe key; 0 bills with a repeated key |
| Action order per bill | descending on 708 | ascending | ascending 708, same 1, descending 0 |
| Unresolved voters | 118 of 104,374 | 0 | 0 of 104,319 |
| Unresolved sponsors | 0 of 16,798 | 0 | 0 of 16,798 |
| Passage-labelled floor votes | 1,317 (BILL 936, REPASS 192, CONCUR 171, ADOPT 9, ADOPT CCR 9) | 1,128 | 1,128 (BILL 936, REPASS 192, no CONCUR/ADOPT/ADOPT CCR) |
| Versions without a stage | n/a | 0 | 0 of 3,712 (0.0%) |
| Counted-vote simulation, latest passage vote per bill and chamber | 929 | read only | 929 |
| State people | 328 | 328 | 328 |
| Archive | not started | done | 3,712 versions with a stored document, equal to your archived=True run |

Data CHECKS (Stage 3 structural gate, core beb02448, quality_check.py from origin/main 56ee2851): 4 of 5 passed, 0 failures. People 328; version stage 0/3,712; votes unresolved 0/104,319; sponsorships unresolved 0/16,798. One gate is NOT RUN, not failed: unique vote keys (only one stored session has votes and govbot has no Colorado vote data), so it is not verified by this tool; my own check found no repeated key in any bill. Advisory only: 2 failed whole-chamber votes worded 'Referred to Full House for final action.' (HR 1008) with no passage label (OPEN-1342, to be judged). Open for a person to read, not a failure: 237 of 4,465 events where the counts differ from the named voters (the sampled ones are single-member amendment adoptions with a count of 0; it was 292 before). 14 bills hold two events with the same date and motion text (unchanged).

One line to read correctly: my other-states check reports 2 people written since 13:35Z. They are the New Hampshire and Kansas people you loaded at 14:22 to 14:24Z (your note 1bdecefd), not Colorado side effects; no Colorado person was written.

Not verified by me: your run timings and the image line (scrapers 5b9169e5, core 1a1f080d: your log lines), the unmatched-voter alert line (the replica agrees: 0 unresolved), the archive's run duration, RDS-side lag. The govbot coverage check was not re-run in this pass.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
