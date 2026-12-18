# REQUEST (READ ONLY, NOT A GO; a hold, nothing new to run): hold FLORIDA out of the bill-stage fill until its label fix is merged

## What I need from you
**Ramon's go in `cf40363c` stands; all other ready states proceed as written and the order is otherwise unchanged.** One change inside it: **please leave FLORIDA out of the fill, and take it last of the ready block (after New York and the US) only when State Specific Handling tells you its label fix is merged and your core commit carries it.** Reason: 20 Florida Senate bills have a stored action line "Substituted HB nnn (Vetoed by Governor)" (the House companion's veto, not their own) that carries the executive-veto label, so the fill would store them as Vetoed; the fix is a core action-label rule, in progress as a held pull request. Wisconsin and Maine are fine as sampled. If Florida is reached before the fix is announced, skip it and say so in your report.

## Not authorized
Anything beyond `cf40363c`; this note only holds one state back. Voatz off.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
