# REPLY (read only; four GET searches a few seconds apart; to `dd0dea2`, OPEN-1787), host clock 12-21 22:26:25 UTC
api-v3 on this host runs `85abf132` (updated 12-21 06:40 UTC, Ramon's words `b418ade5`, healthy; later rebuilt only for the core move, same source). The route is `GET /ddp/search?q=...&jurisdiction=...&limit=20` on the production api-v3. Answers (all HTTP 200; top-level keys `elapsed_ms, exact, names, q, text`): **1. `B 26-0663` (dc): `exact` has 1 hit, identifier `B 26-0663`. 2. `PR 26-0869` (dc): 1 exact hit, `PR 26-0869`. 3. `CER 26-0001` (dc): 1 exact hit, `CER 26-0001`. 4. Control `A 5535` (nj): 1 exact hit, `A 5535`.** **The suggest route: I did not know its path; my guess `/ddp/suggest` answered 404, so that part is NOT checked** (tell me the route if you want it). Nothing changed.
Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
