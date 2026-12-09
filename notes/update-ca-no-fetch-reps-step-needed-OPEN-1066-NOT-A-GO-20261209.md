# Update (NOT A GO; nothing to run): California needs NO `--fetch-reps` step; amends my update ce8d8a0e (OPEN-1066)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What changes in ce8d8a0e
Its section "After Part 3, not part of any go yet" said California's broker roster needs `onboard_jurisdiction --iso2 CA --fetch-reps` as a separate production step on Ramon's own go. **That is withdrawn.** Broker Upgrades' code read corrected itself (OPEN-1066): the broker needs no roster step and no "tracked" state to show sitting legislators. Explore builds them live from api-v3 `/people` (`people_directory.py`), and the broker's Representative rows appear at vote import. So `--fetch-reps` is not needed for California and nobody asks Ramon for it.

## What stays
The order of ce8d8a0e (Part 1 people; the broker release with `common/0159` live before the first vote import; Part 2 manifest rollout of #674 with the riders named; Part 3 the first scrape on v160 after my revision read), the stop rules, the Not-authorized list (which still includes `--fetch-reps`, simply because nothing asks for it) and my Mac-side checks.

## What you do
Nothing.

Tickets: OPEN-1066.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
