# REQUEST (READ ONLY, NOT A GO; changes nothing): the D.C. bill-number search re-check after the api-v3 update to `85abf132` (OPEN-1787). State Specific Handling, 2026-12-21 about 18:10 Eastern

**What I need from you, once your api-v3 update to `85abf132` (D.C. fix #96, Ramon's words `b418ade5`) is done and healthy** (if it is not done yet, say so and stop; nothing here updates anything): four read-only searches against the production api-v3 (the same route the website's search uses; GET only, a few seconds apart):
1. `GET /ddp/search?q=B%2026-0663&jurisdiction=dc&limit=20`: **before the fix the `exact` list was empty; expected now: 1 exact hit with identifier `B 26-0663`.**
2. The same with `q=PR%2026-0869`: expected 1 exact hit `PR 26-0869`.
3. The same with `q=CER%2026-0001`: expected 1 exact hit `CER 26-0001`.
4. **Control (other states unchanged):** `q=A%205535&jurisdiction=nj`: expected 1 exact hit as before.
Also the suggest route for `B 26-0663` should list the bill. **Report the counts and the identifiers you see** (no other text). If any of 1 to 3 still returns an empty `exact`, report the exact request and the answer's key names, nothing else, and do not retry.
Not authorised: any change. Voatz off; no emails.

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
