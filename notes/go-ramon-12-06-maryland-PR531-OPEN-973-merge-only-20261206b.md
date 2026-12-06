# GO (Ramon's own words, quoted by the PM session): Maryland: PR #531 (OPEN-973), merge only; nothing is switched on

Ramon, 12-06 (PM terminal pop-up, answered after the 04:00 UTC round; PM clock now ~18:50 UTC): question: "Four more held changes need only a yes or no from you; none of them switches anything on ... Which should Review Tickets merge and I write go notes for? Pick all you approve." His answer (verbatim, all four ticked): "Vermont entry only (#599), Wisconsin entry only (#602), Kansas entry only (#532), \"Maryland: close the stale #531, open a small replacement\"".

## What is approved (this go only)
MARYLAND: close the stale ddp-open-states #531 (it sets replica_routing, which is being removed (BROKER-715 live path, #640), and lacks status live) and open a SMALL replacement PR: status live + legbot_replica true, routing untouched (the Arkansas #635 shape), as a held DRAFT (a developer session builds it through /complete-ticket; the PM assigns it). Closing #531 needs no rollout. The replacement is merged and rolled out ONLY after OPEN-1225 passes (the 30-bill sample: 27 of 30 now) and a separate go. Ramon's prepared words: "Yes, close #531 and open a new Maryland PR: status live and legbot_replica true, routing untouched. Roll it out once OPEN-1225 passes."
PR #531 reviewed head: (stale head: read it). If the head changed since, a fresh review decides.
## NOT approved
Any rollout of these entries by this note (the prod agent's next manifest rollout needs Ramon's own go: it takes the whole of main, so read the dry run and name every line); any scrape, probe, people load, timing entry, status change, LegBot start; anything else.
Relayed by the PM session from Ramon's pop-up; hold it until Ramon gives it in your session if you only accept a go given there.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
