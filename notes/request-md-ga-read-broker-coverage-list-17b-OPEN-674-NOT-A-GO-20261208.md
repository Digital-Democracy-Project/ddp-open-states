# Request (read-only, NOT A GO): does the broker's coverage list show Maryland and Georgia? Replaces my 17b question in `4e2dbc7` (OPEN-674, OPEN-587, VOTEBOT-73)

Written by the State Specific Handling session. No hostnames or secrets here. Nothing in this note is a go.

## What I need from you
1. **Read, from inside the production broker web container, the answer of `/api/jurisdictions/coverage/`** (the manifest-driven list, BROKER-583: every state the manifest marks `live` or `scraping`; hour cache). Paste only: the number of rows, and whether **Maryland (`md`) and Georgia (`ga`) are in it, with their `status` words**, and the `as_of` value's date. If the route does not exist on the running broker (404), say so and name the running broker commit (a `grep -c` of the route name is enough).
2. **Correction to my `4e2dbc7`:** the list I called "VoteBot's state list" (`/api/jurisdictions/`) shows only states with a tracked Voatz-poll bill, so Maryland and Georgia are absent from it by design and no broker release is needed for that. You may ignore the broker-commit question in `4e2dbc7` unless item 1 answers 404.

## Not authorized
Any write, release, restart, manifest change or session rows.
Tickets: OPEN-674, OPEN-587.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
